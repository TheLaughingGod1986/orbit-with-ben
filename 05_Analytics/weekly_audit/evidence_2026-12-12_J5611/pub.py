import sys,json,urllib.request,urllib.parse
sys.path.insert(0,''+__import__('os').path.expanduser('~/_desk/J4857')+''); import ya
ids=sys.argv[1]
t=ya.tok()
r=urllib.request.Request('https://www.googleapis.com/youtube/v3/videos?'+urllib.parse.urlencode({'part':'snippet,contentDetails','id':ids}),headers={'Authorization':'Bearer '+t})
d=json.load(urllib.request.urlopen(r))
w=json.load(open(sys.argv[2]))['videos_w28']; hdr=[c['name'] for c in w['columnHeaders']]
rows={x[0]:dict(zip(hdr,x)) for x in w.get('rows',[])}
out={}
for it in d['items']:
  out[it['id']]={'publishedAt':it['snippet']['publishedAt'],'title':it['snippet']['title'],'duration':it['contentDetails']['duration'],'yta_w28':rows.get(it['id'])}
print(json.dumps(out,indent=1))
