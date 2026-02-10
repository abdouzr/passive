# Passive — Passive Reconnaissance Tool

**passive** is a Python command-line OSINT tool that performs passive information gathering. It supports three lookup modes:

| Flag | Purpose | Example |
|------|---------|---------|
| `-fn` | Look up a person by full name (phone & address) | `passive -fn "Jean Dupont"` |
| `-ip` | Geolocate an IP address (ISP, city, coords) | `passive -ip 8.8.8.8` |
| `-u`  | Check if a username exists on social networks | `passive -u "@user01"` |

Results are automatically saved to `result.txt` (or `result2.txt`, `result3.txt`, … if the file already exists).

---

## Installation

```bash
# Clone the repository
git clone <repo-url> && cd passiv

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Show help
python3 passive.py --help

# Full-name lookup (searches French directories)
python3 passive.py -fn "Jean Dupont"

# IP geolocation
python3 passive.py -ip 8.8.8.8

# Username check across social networks
python3 passive.py -u "@user01"
```

### Example outputs

```
$ python3 passive.py -ip 8.8.8.8
ISP: Google LLC
City Lat/Lon:   (37.751) / (-97.822)
City: N/A
Region: N/A
Country: United States
Timezone: America/Chicago
Organization: Google Public DNS
AS: AS15169 Google LLC
Saved in result.txt
```

```
$ python3 passive.py -u "torvalds"
Facebook : no
Twitter : yes
Instagram : no
LinkedIn : no
GitHub : yes
Pinterest : no
TikTok : no
Reddit : yes
Saved in result2.txt
```

## Features

- **Full-name search** — Scrapes pagesjaunes.fr with a fallback to 118712.fr to find phone numbers and addresses.
- **IP geolocation** — Uses the free ip-api.com service (no API key required) to retrieve ISP, city, coordinates, country, region, timezone, and AS info.
- **Username OSINT** — Checks username existence on 8 platforms: Facebook, Twitter/X, Instagram, LinkedIn, GitHub, Pinterest, TikTok, and Reddit.
- **Auto-incrementing output** — Results saved to `result.txt`, `result2.txt`, `result3.txt`, etc.

## Project Structure

```
passiv/
├── passive.py              # CLI entry point
├── modules/
│   ├── __init__.py
│   ├── fullname.py         # Full-name directory lookup
│   ├── ip_lookup.py        # IP geolocation via ip-api.com
│   └── username.py         # Username social network checker
├── requirements.txt
└── README.md
```

## License

This project is for educational purposes.
