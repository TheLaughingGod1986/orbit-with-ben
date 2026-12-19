import sys,json,urllib.request,urllib.parse,re
import ya
t=ya.tok()
def g(path,**p):
    r=urllib.request.Request('https://www.googleapis.com/youtube/v3/'+path+'?'+urllib.parse.urlencode(p),headers={'Authorization':'Bearer '+t})
    return json.load(urllib.request.urlopen(r))
ch=g('channels',part='contentDetails',mine='true')['items'][0]['contentDetails']['relatedPlaylists']['uploads']
pl=g('playlistItems',part='contentDetails',playlistId=ch,maxResults=50)
ids=[i['contentDetails']['videoId'] for i in pl['items']]
v=g('videos',part='snippet,contentDetails,status,statistics',id=','.join(ids))
out=[]
for it in v['items']:
    d=it['contentDetails']['duration']; m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d); s=sum(int(x or 0)*k for x,k in zip(m.groups(),(3600,60,1)))
    out.append(dict(id=it['id'],title=it['snippet']['title'],published=it['snippet']['publishedAt'],publishAt=it['status'].get('publishAt'),privacy=it['status']['privacyStatus'],dur=s,views=it['statistics'].get('viewCount')))
out.sort(key=lambda x:x['published'],reverse=True)
json.dump(out,open('uploads.json','w'),indent=1)
for o in out: print(o['published'][:16],o['privacy'][:4],o['dur'],o['views'],o['id'],o['title'][:60])
