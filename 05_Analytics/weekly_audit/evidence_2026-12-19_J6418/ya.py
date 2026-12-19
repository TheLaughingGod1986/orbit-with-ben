import json,sys,urllib.request,urllib.parse
env={}
for l in open('<OWB>/07_Content-Ops/.env'):
    l=l.strip()
    if '=' in l and not l.startswith('#'):
        k,v=l.split('=',1); env[k]=v.strip().strip('"').strip("'")
def tok():
    d=urllib.parse.urlencode({'client_id':env['GOOGLE_CLIENT_ID'],'client_secret':env['GOOGLE_CLIENT_SECRET'],'refresh_token':env['YT_ANALYTICS_REFRESH_TOKEN_OWB'],'grant_type':'refresh_token'}).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',d))['access_token']
T=tok()
def q(**p):
    p.setdefault('ids','channel==MINE')
    u='https://youtubeanalytics.googleapis.com/v2/reports?'+urllib.parse.urlencode(p)
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+T})))
    except urllib.error.HTTPError as e:
        return {'error':e.code,'body':e.read().decode()[:500]}
if __name__=='__main__':
    p=json.loads(sys.argv[1]); print(json.dumps(q(**p)))
