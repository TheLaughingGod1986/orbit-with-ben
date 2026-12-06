import json, urllib.parse, urllib.request, sys
sys.path.insert(0, '/Users/benjaminoats/_desk/J4857')
src = open('/Users/benjaminoats/_desk/J4857/ya.py').read().split('def q(')[0]
exec(src)
t = tok()
r = urllib.request.Request('https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id=jaAIgi5WuSM', headers={'Authorization': 'Bearer ' + t})
d = json.load(urllib.request.urlopen(r))
for it in d.get('items', []):
    print(json.dumps({'id': it['id'], 'title': it['snippet']['title'], 'privacy': it['status']['privacyStatus'], 'publishAt': it['status'].get('publishAt')}))
print('items', len(d.get('items', [])))
