import sys, json, time, random, datetime
sys.path.insert(0, sys.argv[1] + '/scripts')
import capability_probe as cp
out = []
for i in range(1, int(sys.argv[2]) + 1):
    t = time.time()
    av, ev = cp.probe('codex', rng=random.Random())
    row = {'round': i, 'at': datetime.datetime.utcnow().strftime('%FT%TZ'), 'secs': round(time.time() - t, 1), 'available': av, 'evidence': ev}
    print(json.dumps(row), flush=True)
    out.append(row)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
