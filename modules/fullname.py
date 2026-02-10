"""Full-name lookup — searches French directories for phone & address."""

import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}


def _search_pagesjaunes(first_name: str, last_name: str) -> str | None:
    """Search pagesjaunes.fr (French white pages) for a person.

    Returns formatted result string or None if nothing found.
    """
    query = f"{first_name} {last_name}"
    url = "https://www.pagesjaunes.fr/pagesblanches/recherche"
    params = {"quoiqui": query, "ou": ""}

    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return None
    except requests.RequestException:
        return None

    soup = BeautifulSoup(resp.text, "html.parser")

    # Try to find the first result block
    result_block = soup.find("div", class_="bi-content")
    if not result_block:
        return None

    # Extract address
    address_tag = result_block.find("a", class_="bi-address-street") or \
                  result_block.find("span", class_="bi-address-street")
    locality_tag = result_block.find("span", class_="bi-address-locality") or \
                   result_block.find("a", class_="bi-address-locality")

    address_parts = []
    if address_tag:
        address_parts.append(address_tag.get_text(strip=True))
    if locality_tag:
        address_parts.append(locality_tag.get_text(strip=True))
    address = "\n".join(address_parts) if address_parts else "N/A"

    # Extract phone number
    phone_tag = result_block.find("span", class_="coord-numero")
    phone = phone_tag.get_text(strip=True) if phone_tag else "N/A"

    return f"Address: {address}\nNumber: {phone}"


def _search_118712(first_name: str, last_name: str) -> str | None:
    """Fallback: search 118712.fr directory.

    Returns formatted result string or None if nothing found.
    """
    url = "https://www.118712.fr/recherche"
    params = {"quoiqui": f"{first_name} {last_name}", "ou": ""}

    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=15)
        if resp.status_code != 200:
            return None
    except requests.RequestException:
        return None

    soup = BeautifulSoup(resp.text, "html.parser")

    result_block = soup.find("div", class_="result-item") or \
                   soup.find("li", class_="pj-item")
    if not result_block:
        return None

    address_tag = result_block.find("span", class_="address") or \
                  result_block.find("p", class_="address")
    address = address_tag.get_text(strip=True) if address_tag else "N/A"

    phone_tag = result_block.find("span", class_="phone") or \
                result_block.find("a", class_="phone")
    phone = phone_tag.get_text(strip=True) if phone_tag else "N/A"

    return f"Address: {address}\nNumber: {phone}"


def lookup_fullname(full_name: str) -> str:
    """Look up phone number and address by full name.

    Args:
        full_name: Full name in the form "FirstName LastName".

    Returns:
        Formatted string with name, address, and phone number.
    """
    parts = full_name.strip().split(None, 1)
    if len(parts) < 2:
        return "Error: Please provide both first name and last name (e.g. \"Jean Dupont\")"

    first_name, last_name = parts[0], parts[1]

    lines = [
        f"First name: {first_name}",
        f"Last name: {last_name}",
    ]

    # Try directories in order
    result = _search_pagesjaunes(first_name, last_name)
    if not result:
        result = _search_118712(first_name, last_name)
    if not result:
        result = "Address: N/A\nNumber: N/A\n(No results found in directories)"

    lines.append(result)
    return "\n".join(lines)
