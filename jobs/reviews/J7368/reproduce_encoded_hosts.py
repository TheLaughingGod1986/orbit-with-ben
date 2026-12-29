"""Offline reproduction of J7368's finding; pass the reviewed scripts directory.

All HTTP transports are fake and socket connections are forbidden.
This records a failing guard, not a passing exclusion regression test.
"""
import email.message
import io
import json
import sys
import urllib.request
import urllib.response
from unittest.mock import patch

sys.path.insert(0, sys.argv[1])
import youtube_hosts as guard


def probe(target, redirect):
    seen = []
    start = "https://source.example/start"

    def respond(req):
        seen.append(req.host)
        headers = email.message.Message()
        code = 302 if redirect and req.full_url == start else 200
        if code == 302:
            headers["Location"] = target
        result = urllib.response.addinfourl(io.BytesIO(b""), headers, req.full_url, code)
        result.msg = "Found" if code == 302 else "OK"
        return result

    class HTTP(urllib.request.HTTPHandler):
        def http_open(self, req):
            return respond(req)

    class HTTPS(urllib.request.HTTPSHandler):
        def https_open(self, req):
            return respond(req)

    opener = guard.build_opener(urllib.request.ProxyHandler({}), HTTP, HTTPS)
    with patch("socket.create_connection", side_effect=AssertionError("Network forbidden")):
        status = guard.http_status(start if redirect else target, opener=opener)
    assert status == 200 and guard.is_excluded_host(seen[-1]), seen
    return {"input": target, "redirect": redirect, "synthetic_status": status,
            "fake_transport_hosts": seen, "excluded_host_admitted": True}


targets = ["https://%79outube.com/watch?v=x", "https://www%2eyoutube.com/watch?v=x",
           "https://youtu%2ebe/x"]
print(json.dumps([probe(t, r) for t in targets for r in (False, True)], indent=2))
