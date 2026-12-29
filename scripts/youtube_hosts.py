#!/usr/bin/env python3
"""Keep YouTube video pages out of generic HTTP link checks (J7368).

Listing audits check description source links with plain HTTP requests. A request to a YouTube watch page is
not a permitted check: YouTube targets are read only through the authenticated Data API or Studio. J7366's
extractor skipped strings containing "youtube.com" and so sent requests to 13 youtu.be links.

This module decides by the parsed hostname, never by substring, and refuses redirects that land on an
excluded host before they are followed.

urlsplit leaves percent escapes in the hostname but urllib.request.Request decodes them for transport, so
https://%79outube.com/ would read as an ordinary host and still reach youtube.com (J7371). The guard therefore
(1) refuses any authority that is encoded or ambiguous (percent escapes, backslashes, whitespace or control
characters, non-ASCII) before dispatch, and (2) re-checks the host urllib will actually connect to, on the
initial request and on every redirect hop, in a pre-request handler.

    from youtube_hosts import is_excluded_url, http_status
    for url in urls:
        if is_excluded_url(url):
            continue            # check through the Data API / Studio instead
        status = http_status(url)
"""
import urllib.error
import urllib.parse
import urllib.request

# Exact hosts and every subdomain of each.
EXCLUDED_DOMAINS = ("youtube.com", "youtu.be", "youtube-nocookie.com")


class ExcludedTarget(Exception):
    """A generic HTTP request (or a redirect) would have reached an excluded YouTube host."""


class AmbiguousTarget(ExcludedTarget):
    """The URL's authority is encoded or ambiguous, so its transport host cannot be trusted; never requested."""


def _ambiguous_authority(netloc):
    """True if the authority could decode or normalise to a different host than the one urlsplit reports."""
    if any(c in netloc for c in "%\\"):
        return True
    return any(ord(c) < 0x21 or ord(c) > 0x7E for c in netloc)


def _bare_host(authority):
    """Host part of an authority as transport sees it: no userinfo, no port, no brackets."""
    host = authority.rpartition("@")[2]
    if host.startswith("["):
        return host[1:].split("]", 1)[0]
    return host.split(":", 1)[0]


def is_excluded_host(host):
    host = (host or "").strip().rstrip(".").lower()
    return any(host == d or host.endswith("." + d) for d in EXCLUDED_DOMAINS)


def is_ambiguous_url(url):
    """True if the URL's authority is encoded or ambiguous (see module notes); such URLs are never requested."""
    url = (url or "").strip()
    if "//" not in url.split("?", 1)[0].split("#", 1)[0]:
        url = "https://" + url
    try:
        netloc = urllib.parse.urlsplit(url).netloc
    except ValueError:
        return True
    return _ambiguous_authority(netloc)


def is_excluded_url(url):
    """True if the URL's host is YouTube, or its authority is encoded/ambiguous (never send those anywhere).
    Scheme-less strings are parsed as if they had https://. The host is checked both as urlsplit reads it
    and percent-decoded, as urllib.request transports it."""
    url = (url or "").strip()
    if "//" not in url.split("?", 1)[0].split("#", 1)[0]:
        url = "https://" + url
    try:
        parts = urllib.parse.urlsplit(url)
        host = parts.hostname
    except ValueError:
        return True  # unparseable: never send it anywhere
    if _ambiguous_authority(parts.netloc):
        return True
    return is_excluded_host(host) or is_excluded_host(_bare_host(urllib.parse.unquote(parts.netloc)))


def _check_request(req):
    """Raise unless both the URL and the host urllib will connect to are permitted."""
    url = req.full_url
    if is_ambiguous_url(url) or _ambiguous_authority(req.host or ""):
        raise AmbiguousTarget(f"encoded or ambiguous host: {url}")
    if is_excluded_url(url) or is_excluded_host(_bare_host(req.host or "")):
        raise ExcludedTarget(f"excluded host: {url}")


class _TransportGuard(urllib.request.BaseHandler):
    """Runs before every request the opener sends, including each redirect hop, on the decoded transport host."""
    handler_order = 1

    def _guard(self, req):
        _check_request(req)
        return req

    http_request = https_request = _guard


class _GuardedRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl)
        if is_ambiguous_url(target):
            raise AmbiguousTarget(f"redirect from {req.full_url} to encoded or ambiguous host: {target}")
        if is_excluded_url(target):
            raise ExcludedTarget(f"redirect from {req.full_url} to excluded host: {target}")
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            _check_request(new)
        return new


def build_opener(*handlers):
    return urllib.request.build_opener(_TransportGuard, _GuardedRedirects, *handlers)


def guarded_open(url, opener=None, timeout=20, headers=None):
    """Open url unless it, or any redirect destination, is an excluded YouTube host."""
    if is_ambiguous_url(url):
        raise AmbiguousTarget(f"encoded or ambiguous host: {url}")
    if is_excluded_url(url):
        raise ExcludedTarget(f"excluded host: {url}")
    req = urllib.request.Request(url, headers=headers or {})
    _check_request(req)
    return (opener or build_opener()).open(req, timeout=timeout)


def http_status(url, opener=None, timeout=20, headers=None):
    """HTTP status after guarded redirects. Raises ExcludedTarget for YouTube targets; never requests them."""
    try:
        with guarded_open(url, opener=opener, timeout=timeout, headers=headers) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
