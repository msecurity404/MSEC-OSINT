"""
MSEC.URITY - Username Intelligence module.
Checks presence of a username across public platforms via passive HTTP HEAD/GET.
Read-only, unauthenticated requests only — same as a browser visiting a profile URL.
"""
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

# name -> (url template, string that indicates "not found" page, or None to rely on status code)
SITES = {
    "GitHub": ("https://github.com/{u}", None),
    "GitLab": ("https://gitlab.com/{u}", None),
    "Twitter/X": ("https://x.com/{u}", None),
    "Instagram": ("https://www.instagram.com/{u}/", None),
    "Reddit": ("https://www.reddit.com/user/{u}/", None),
    "TikTok": ("https://www.tiktok.com/@{u}", None),
    "YouTube": ("https://www.youtube.com/@{u}", None),
    "Facebook": ("https://www.facebook.com/{u}", None),
    "Pinterest": ("https://www.pinterest.com/{u}/", None),
    "Telegram": ("https://t.me/{u}", None),
    "Medium": ("https://medium.com/@{u}", None),
    "DeviantArt": ("https://{u}.deviantart.com", None),
    "Steam": ("https://steamcommunity.com/id/{u}", None),
    "Twitch": ("https://www.twitch.tv/{u}", None),
    "HackerNews": ("https://news.ycombinator.com/user?id={u}", "No such user"),
    "Keybase": ("https://keybase.io/{u}", None),
    "Spotify": ("https://open.spotify.com/user/{u}", None),
    "SoundCloud": ("https://soundcloud.com/{u}", None),
    "Docker Hub": ("https://hub.docker.com/u/{u}", None),
    "npm": ("https://www.npmjs.com/~{u}", None),
    "PyPI": ("https://pypi.org/user/{u}/", None),
}


def _check(name, template, not_found_marker, username, timeout, ua):
    url = template.format(u=username)
    try:
        resp = requests.get(
            url,
            timeout=timeout,
            headers={"User-Agent": ua},
            allow_redirects=True,
        )
        exists = resp.status_code == 200
        if exists and not_found_marker and not_found_marker.lower() in resp.text.lower():
            exists = False
        return name, {"url": url, "exists": exists, "http_status": resp.status_code}
    except requests.RequestException as e:
        return name, {"url": url, "exists": None, "error": str(e)}


def run(username, config, ui):
    ui.info(f"Sweeping {len(SITES)} platforms for '{username}' ...")
    results = {}
    timeout = config.get("request_timeout", 8)
    ua = config.get("user_agent", "MSEC-OSINT/1.0")

    with ThreadPoolExecutor(max_workers=12) as pool:
        futures = [
            pool.submit(_check, name, tmpl, marker, username, timeout, ua)
            for name, (tmpl, marker) in SITES.items()
        ]
        for fut in as_completed(futures):
            name, data = fut.result()
            results[name] = data
            if data.get("exists") is True:
                ui.step_ok(f"{name:<14}", found=True, extra=data["url"])
            elif data.get("exists") is False:
                ui.step_ok(f"{name:<14}", found=False)
            else:
                ui.step_fail(f"{name:<14}", data.get("error", "unreachable"))

    found_count = sum(1 for v in results.values() if v.get("exists") is True)
    summary = f"{found_count}/{len(SITES)} platforms matched"
    return {
        "target": username,
        "summary": summary,
        "hits": {k: v for k, v in results.items() if v.get("exists")},
        "full_results": results,
    }
