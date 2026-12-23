"""Tests long documents and chats at the same time, on any OpenAI-style AI server.

Each question hides three random codes (start, middle, end) in filler text and asks
for them back. Python 3 standard library only. Examples:

    python context_probe.py --model local-main --context 131072 --chats 3 --short
    python context_probe.py --model local-main --context 131072 --chats 1

This is a tidied version of the script behind our "three chats" and "biggest
documents" charts. A long test can keep your graphics card busy for many minutes.
"""
import argparse
import concurrent.futures
import json
import secrets
import threading
import time
import urllib.request


def ask(args, barrier, share):
    codes = [secrets.token_hex(3) for _ in range(3)]
    size = 64 if args.short else share - 512          # leave room for the question and answer
    filler = ' red blue green gold' * (size // 8)     # about 4 tokens each, used twice
    prompt = (f'A={codes[0]}{filler} B={codes[1]}{filler} C={codes[2]}. Return the values of A B C in order '
              'separated by spaces, then repeat those values 10 times. No explanations.')
    body = {'model': args.model, 'messages': [{'role': 'user', 'content': prompt}], 'stream': True,
            'stream_options': {'include_usage': True}, 'temperature': 0, 'max_tokens': 192,
            'chat_template_kwargs': {'enable_thinking': False}}
    request = urllib.request.Request(args.url.rstrip('/') + '/v1/chat/completions', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json'})
    barrier.wait(15)
    start, first, last, answer, tokens, done = time.monotonic(), None, None, '', None, False
    try:
        with urllib.request.urlopen(request, timeout=args.timeout) as reply:
            for line in reply:
                if not line.startswith(b'data:'):
                    continue
                data = line[5:].strip()
                if data == b'[DONE]':
                    done = True
                    break
                event = json.loads(data)
                tokens = (event.get('usage') or {}).get('prompt_tokens', tokens)
                for choice in event.get('choices', []):
                    piece = choice.get('delta', {}).get('content') or ''
                    if piece:
                        last = time.monotonic()
                        first = first or last
                        answer += piece
    except Exception as error:  # a failed request is a result too
        return {'error': f'{type(error).__name__}: {error}'[:200], 'correct': False, 'first': None, 'last': None}
    return {'prompt_tokens': tokens, 'correct': done and all(c in answer for c in codes), 'first': first, 'last': last,
            'first_word_s': round(first - start, 2) if first else None, 'finished_s': round(time.monotonic() - start, 2)}


def main():
    parser = argparse.ArgumentParser(description='Hide three codes in long text and ask for them back.')
    parser.add_argument('--url', default='http://127.0.0.1:18103')
    parser.add_argument('--model', required=True)
    parser.add_argument('--context', type=int, default=32768, help='total tokens, shared between the chats')
    parser.add_argument('--chats', type=int, default=1)
    parser.add_argument('--short', action='store_true', help='short questions instead of long documents')
    parser.add_argument('--timeout', type=int, default=1600, help='seconds')
    args = parser.parse_args()
    if args.chats < 1 or args.context // args.chats < 2048:
        parser.error('use at least 1 chat and 2048 tokens per chat')
    barrier = threading.Barrier(args.chats)
    with concurrent.futures.ThreadPoolExecutor(args.chats) as pool:
        rows = list(pool.map(lambda _: ask(args, barrier, args.context // args.chats), range(args.chats)))
    together = args.chats > 1 and all(r['first'] for r in rows) and max(r['first'] for r in rows) < min(r['last'] for r in rows)
    for row in rows:
        row.pop('first')
        row.pop('last')
        print(json.dumps(row))
    print(json.dumps({'all_correct': all(r['correct'] for r in rows), 'all_wrote_together': together}))
    raise SystemExit(0 if all(r['correct'] for r in rows) else 1)


if __name__ == '__main__':
    main()
