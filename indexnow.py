#!/usr/bin/env python3
"""Tells Bing, Yandex and other IndexNow search engines that the site's pages changed.

Run it after a push, once Cloudflare has finished deploying:
  python3 indexnow.py
"""
import json, re, urllib.request

SITE = "https://www.mitivox.com"
KEY = "ac6a342f622645b47ffe033a18ca4d99"

urls = re.findall(r"<loc>(https://www\.mitivox\.com[^<]*)</loc>", open("sitemap.xml").read())
urls = [u for u in urls if "/images/" not in u]
body = json.dumps({"host": "www.mitivox.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.status, "sent", len(urls), "pages to IndexNow")
