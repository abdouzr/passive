"""IP address geolocation lookup using ip-api.com (free, no key required)."""

import requests


def lookup_ip(ip_address: str) -> str:
    """Look up geolocation and ISP info for an IP address.

    Args:
        ip_address: The IP address to look up.

    Returns:
        Formatted string with ISP, city, coordinates, and extra info.
    """
    url = f"http://ip-api.com/json/{ip_address}"
    params = {
        "fields": "status,message,country,regionName,city,lat,lon,isp,org,as,timezone"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
    except requests.RequestException as e:
        return f"Error: Could not reach ip-api.com — {e}"

    if data.get("status") == "fail":
        return f"Error: {data.get('message', 'Unknown error')} for IP {ip_address}"

    lines = []
    lines.append(f"ISP: {data.get('isp', 'N/A')}")
    lines.append(f"City Lat/Lon:\t({data.get('lat', 'N/A')}) / ({data.get('lon', 'N/A')})")
    lines.append(f"City: {data.get('city', 'N/A')}")
    lines.append(f"Region: {data.get('regionName', 'N/A')}")
    lines.append(f"Country: {data.get('country', 'N/A')}")
    lines.append(f"Timezone: {data.get('timezone', 'N/A')}")
    lines.append(f"Organization: {data.get('org', 'N/A')}")
    lines.append(f"AS: {data.get('as', 'N/A')}")

    return "\n".join(lines)
