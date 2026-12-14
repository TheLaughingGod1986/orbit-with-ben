"""Read the installed CLI model list in a worker context; emit only public model metadata."""
import argparse
import json
import pathlib
import queue
import subprocess
import threading


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cwd', type=pathlib.Path, required=True)
    parser.add_argument('--slot', required=True)
    parser.add_argument('--out', type=pathlib.Path, required=True)
    args = parser.parse_args()
    version = subprocess.check_output(['codex', '--version'], text=True).strip()
    proc = subprocess.Popen(['codex', 'app-server', '--stdio'], cwd=args.cwd,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, bufsize=1)
    incoming = queue.Queue()

    def read():
        for line in proc.stdout:
            try:
                incoming.put(json.loads(line))
            except ValueError:
                continue
    threading.Thread(target=read, daemon=True).start()

    def send(value):
        proc.stdin.write(json.dumps(value) + '\n')
        proc.stdin.flush()

    def call(number, method, params):
        send({'id': number, 'method': method, 'params': params})
        while True:
            item = incoming.get(timeout=60)
            if item.get('id') == number:
                if 'error' in item:
                    raise RuntimeError(item['error'])
                return item['result']
    try:
        call(1, 'initialize', {'clientInfo': {'name': 'studio_j5801_inventory', 'version': '1.0'},
                               'capabilities': {'experimentalApi': True}})
        send({'method': 'initialized', 'params': {}})
        result = call(2, 'model/list', {'limit': 100, 'includeHidden': False})
        models = [{key: row.get(key) for key in ('id', 'model', 'displayName', 'inputModalities')}
                  for row in result.get('data', []) if '6.3' in row.get('model', '')]
        args.out.write_text(json.dumps({'slot': args.slot, 'cli_version': version,
                                       'models': models, 'next_cursor': result.get('nextCursor')}, indent=2) + '\n')
        if not models:
            raise RuntimeError('No GPT 6.3 entry in the returned model page; do not guess its id')
    finally:
        proc.terminate()
        proc.wait(timeout=10)


if __name__ == '__main__':
    main()
