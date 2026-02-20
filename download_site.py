#!/usr/bin/env python3
import os
import re
import sys
from collections import deque
from html import unescape
from urllib.parse import urljoin, urlparse, urldefrag

import requests


START_URL = "https://www.cbrinton.net/"
OUTPUT_DIR = os.path.abspath("original-site")


def normalize_url(url: str) -> str:
    clean, _ = urldefrag(url)
    parsed = urlparse(clean)
    scheme = parsed.scheme or "https"
    netloc = parsed.netloc
    path = parsed.path or "/"
    return f"{scheme}://{netloc}{path}" + (f"?{parsed.query}" if parsed.query else "")


def is_same_site(url: str, base_host: str) -> bool:
    host = urlparse(url).netloc.lower()
    return (
        host == base_host
        or host == f"www.{base_host}"
        or host.removeprefix("www.") == base_host.removeprefix("www.")
    )


def local_path_for_url(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path
    if not path or path.endswith("/"):
        path = (path or "/") + "index.html"
    filename = path.lstrip("/")

    if parsed.query:
        safe_q = re.sub(r"[^a-zA-Z0-9_-]", "_", parsed.query)
        root, ext = os.path.splitext(filename)
        ext = ext or ".html"
        filename = f"{root}__q_{safe_q}{ext}"

    return os.path.join(OUTPUT_DIR, filename)


def extract_links(base_url: str, content_type: str, text: str):
    links = set()
    if "text/html" not in content_type and "text/css" not in content_type:
        return links

    if "text/html" in content_type:
        for m in re.finditer(
            r"(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", text, flags=re.IGNORECASE
        ):
            links.add(unescape(m.group(1).strip()))
    if "text/css" in content_type:
        for m in re.finditer(r"url\(([^)]+)\)", text, flags=re.IGNORECASE):
            value = m.group(1).strip().strip("\"'")
            links.add(unescape(value))

    resolved = set()
    for link in links:
        if (
            not link
            or link.startswith("mailto:")
            or link.startswith("javascript:")
            or link.startswith("tel:")
        ):
            continue
        resolved.add(normalize_url(urljoin(base_url, link)))
    return resolved


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    start = normalize_url(START_URL)
    base_host = urlparse(start).netloc.lower()

    queue = deque([start])
    visited = set()

    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0 (compatible; SiteArchiver/1.0; +https://example.com/bot)"
        }
    )

    while queue:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)

        try:
            resp = session.get(url, timeout=20)
        except Exception as exc:
            print(f"[warn] fetch failed: {url} ({exc})")
            continue

        if resp.status_code >= 400:
            print(f"[warn] bad status {resp.status_code}: {url}")
            continue

        content_type = (
            resp.headers.get("Content-Type", "").split(";")[0].strip().lower()
        )
        data = resp.content
        local_path = local_path_for_url(url)
        os.makedirs(os.path.dirname(local_path), exist_ok=True)

        mode = "wb"
        payload = data
        if content_type.startswith("text/") or content_type in {
            "application/javascript",
            "application/json",
            "application/xml",
        }:
            text = resp.text
            payload = text.encode(resp.encoding or "utf-8", errors="ignore")
        with open(local_path, mode) as f:
            f.write(payload)

        print(f"[ok] {url} -> {os.path.relpath(local_path, OUTPUT_DIR)}")

        if content_type.startswith("text/"):
            text = resp.text
            for target in extract_links(url, content_type, text):
                if is_same_site(target, base_host) and target not in visited:
                    queue.append(target)

    print(f"Done. Downloaded {len(visited)} URLs into {OUTPUT_DIR}")


if __name__ == "__main__":
    try:
        import requests  # noqa: F401
    except Exception:
        sys.stderr.write(
            "This script requires requests. Install with: python3 -m pip install requests\n"
        )
        raise
    main()
