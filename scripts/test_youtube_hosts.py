#!/usr/bin/env python3
"""Offline tests for youtube_hosts (J7368): YouTube targets never enter a generic HTTP request."""
import email.message
import io
import sys
import unittest
import urllib.request
import urllib.response
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_hosts as yh  # noqa: E402


class _Fake:
    """Stands in for the network. Records every request; serves scripted redirects, else 200."""

    def __init__(self, redirects=None):
        self.seen = []
        self.redirects = redirects or {}

    def respond(self, req):
        self.seen.append(req.full_url)
        hdrs = email.message.Message()
        code, msg = 200, "OK"
        if req.full_url in self.redirects:
            code, msg = 302, "Found"
            hdrs["Location"] = self.redirects[req.full_url]
        resp = urllib.response.addinfourl(io.BytesIO(b""), hdrs, req.full_url, code)
        resp.msg = msg
        return resp


def _opener(fake):
    class H(urllib.request.HTTPHandler):
        def http_open(self, req):
            return fake.respond(req)

    class S(urllib.request.HTTPSHandler):
        def https_open(self, req):
            return fake.respond(req)

    return yh.build_opener(H, S)


EXCLUDED = [
    "https://youtu.be/-jmMROGoZCM",
    "http://youtu.be/2fsQcea-voM",
    "https://YOUTU.BE/55AEQwvs36g",
    "https://www.youtube.com/watch?v=F-jImX5h7ws",
    "https://youtube.com/shorts/yDwDH-MV2wc",
    "https://m.youtube.com/watch?v=T3cBBss1F60",
    "https://music.youtube.com/watch?v=T3cBBss1F60",
    "https://www.youtube-nocookie.com/embed/T3cBBss1F60",
    "https://youtube-nocookie.com/embed/T3cBBss1F60",
    "https://www.youtube.com./watch?v=T3cBBss1F60",
    "https://user:pw@youtu.be:443/T3cBBss1F60",
    "youtu.be/T3cBBss1F60",
    "www.youtube.com/watch?v=T3cBBss1F60",
]
ALLOWED = [
    "https://doi.org/10.1126/science.1219631",
    "https://science.nasa.gov/saturn/moons/titan/facts/",
    "https://creativecommons.org/licenses/by/4.0/",
    "https://notyoutube.com/x",
    "https://youtube.com.example.org/x",
    "https://example.org/?next=https://youtu.be/T3cBBss1F60",
    "https://example.org/youtu.be/T3cBBss1F60",
]


class Hosts(unittest.TestCase):
    def test_excluded(self):
        for u in EXCLUDED:
            with self.subTest(u=u):
                self.assertTrue(yh.is_excluded_url(u))

    def test_allowed(self):
        for u in ALLOWED:
            with self.subTest(u=u):
                self.assertFalse(yh.is_excluded_url(u))

    def test_old_j7366_filter_let_youtu_be_through(self):
        old = [u for u in EXCLUDED if "youtube.com" not in u]
        self.assertIn("https://youtu.be/-jmMROGoZCM", old)
        self.assertTrue(all(yh.is_excluded_url(u) for u in old))


class NoRequest(unittest.TestCase):
    def test_excluded_url_never_requested(self):
        fake = _Fake()
        op = _opener(fake)
        for u in EXCLUDED:
            if "//" not in u:
                continue
            with self.subTest(u=u), self.assertRaises(yh.ExcludedTarget):
                yh.http_status(u, opener=op)
        self.assertEqual(fake.seen, [])

    def test_allowed_url_requested(self):
        fake = _Fake()
        self.assertEqual(yh.http_status("https://science.nasa.gov/x", opener=_opener(fake)), 200)
        self.assertEqual(fake.seen, ["https://science.nasa.gov/x"])

    def test_redirect_to_youtube_refused_before_following(self):
        for dest in ("https://youtu.be/T3cBBss1F60", "https://www.youtube.com/watch?v=T3cBBss1F60",
                     "https://www.youtube-nocookie.com/embed/T3cBBss1F60", "//m.youtube.com/watch?v=x"):
            fake = _Fake({"https://short.example/a": dest})
            with self.subTest(dest=dest), self.assertRaises(yh.ExcludedTarget):
                yh.http_status("https://short.example/a", opener=_opener(fake))
            self.assertEqual(fake.seen, ["https://short.example/a"])

    def test_redirect_chain_refused_at_second_hop(self):
        fake = _Fake({"https://a.example/1": "https://b.example/2", "https://b.example/2": "https://youtu.be/x"})
        with self.assertRaises(yh.ExcludedTarget):
            yh.http_status("https://a.example/1", opener=_opener(fake))
        self.assertEqual(fake.seen, ["https://a.example/1", "https://b.example/2"])

    def test_allowed_redirect_followed(self):
        fake = _Fake({"https://doi.org/10.1/x": "https://publisher.example/x"})
        self.assertEqual(yh.http_status("https://doi.org/10.1/x", opener=_opener(fake)), 200)
        self.assertEqual(fake.seen, ["https://doi.org/10.1/x", "https://publisher.example/x"])


if __name__ == "__main__":
    unittest.main()
