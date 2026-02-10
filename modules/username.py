"""Username availability checker across social networks."""

import requests


# Map of platform name → profile URL template.
# {username} will be replaced with the actual username.
PLATFORMS = {
    "Facebook":  "https://www.facebook.com/{username}",
    "Twitter":   "https://x.com/{username}",
    "Instagram": "https://www.instagram.com/{username}/",
    "LinkedIn":  "https://www.linkedin.com/in/{username}",
    "GitHub":    "https://github.com/{username}",
    "Pinterest": "https://www.pinterest.com/{username}/",
    "TikTok":    "https://www.tiktok.com/@{username}",
    "Reddit":    "https://www.reddit.com/user/{username}",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}


def _check_platform(platform: str, url: str) -> bool:
    """Return True if the profile appears to exist on the platform."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10, allow_redirects=True)

        # Most platforms return 404 when a profile doesn't exist
        if resp.status_code == 404:
            return False

        # Some platforms redirect to a login / home page when profile is missing
        if resp.status_code == 200:
            # Platform-specific heuristics
            if platform == "GitHub":
                return resp.status_code == 200 and "This is not the web page" not in resp.text
            if platform == "Reddit":
                return "page not found" not in resp.text.lower()
            return True

        return False
    except requests.RequestException:
        return False


def check_username(username: str) -> str:
    """Check if a username exists on known social networks.

    Args:
        username: The username to check (with or without leading @).

    Returns:
        Formatted string listing each platform and yes/no result.
    """
    # Strip leading @ if present
    clean = username.lstrip("@")

    lines = []
    for platform, url_tpl in PLATFORMS.items():
        url = url_tpl.format(username=clean)
        found = _check_platform(platform, url)
        lines.append(f"{platform} : {'yes' if found else 'no'}")

    return "\n".join(lines)
