#!/usr/bin/env python3
"""Tells Bing, Yandex and other IndexNow search engines that the site's pages changed.

Run it after a push, once Cloudflare has finished deploying:
  python3 indexnow.py
"""
import json, re, subprocess

SITE = "https://www.mitivox.com"
KEY = "ac6a342f622645b47ffe033a18ca4d99"

urls = re.findall(r"<loc>(https://www\.mitivox\.com[^<]*)</loc>", open("sitemap.xml").read())
urls = [u for u in urls if "/images/" not in u]
body = json.dumps({"host": "www.mitivox.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
# curl uses the system certificates (python.org Python on macOS often has none)
out = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-H", "Content-Type: application/json; charset=utf-8",
                      "--data-binary", body.decode(), "https://api.indexnow.org/indexnow"], capture_output=True, text=True)
print(out.stdout, "sent", len(urls), "pages to IndexNow (200 or 202 means accepted)")
