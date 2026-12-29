#!/usr/bin/env python3
"""Keep YouTube video pages out of generic HTTP link checks (J7368).

Listing audits check description source links with plain HTTP requests. A request to a YouTube watch page is
not a permitted check: YouTube targets are read only through the authenticated Data API or Studio. J7366's
extractor skipped strings containing "youtube.com" and so sent requests to 13 youtu.be links.

This module decides by the parsed hostname, never by substring, and refuses redirects that land on an
excluded host before they are followed.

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


def is_excluded_host(host):
    host = (host or "").strip().rstrip(".").lower()
    return any(host == d or host.endswith("." + d) for d in EXCLUDED_DOMAINS)


def is_excluded_url(url):
    """True if the URL's parsed hostname is YouTube. Scheme-less strings are parsed as if they had https://."""
    url = (url or "").strip()
    if "//" not in url.split("?", 1)[0].split("#", 1)[0]:
        url = "https://" + url
    try:
        host = urllib.parse.urlsplit(url).hostname
    except ValueError:
        return True  # unparseable: never send it anywhere
    return is_excluded_host(host)


class _GuardedRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl)
        if is_excluded_url(target):
            raise ExcludedTarget(f"redirect from {req.full_url} to excluded host: {target}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def build_opener(*handlers):
    return urllib.request.build_opener(_GuardedRedirects, *handlers)


def guarded_open(url, opener=None, timeout=20, headers=None):
    """Open url unless it, or any redirect destination, is an excluded YouTube host."""
    if is_excluded_url(url):
        raise ExcludedTarget(f"excluded host: {url}")
    req = urllib.request.Request(url, headers=headers or {})
    return (opener or build_opener()).open(req, timeout=timeout)


def http_status(url, opener=None, timeout=20, headers=None):
    """HTTP status after guarded redirects. Raises ExcludedTarget for YouTube targets; never requests them."""
    try:
        with guarded_open(url, opener=opener, timeout=timeout, headers=headers) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
