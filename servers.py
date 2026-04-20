import os
from dotenv import load_dotenv

load_dotenv()
USERNAME = os.environ.get("NORDVPN_USERNAME", "")
PASSWORD = os.environ.get("NORDVPN_PASSWORD", "")

if not USERNAME or not PASSWORD:
    raise SystemExit(
        "Error: NordVPN credentials not set.\n"
        "Copy .env.template to .env and fill in your service credentials:\n"
        "https://my.nordaccount.com/dashboard/nordvpn/manual-configuration/"
    )

# (ip, hostname, profile_name)
_SERVERS_RAW = [
    ("23.92.26.69",      "us5783.nordvpn.com", "NordVPN IKEv2 US5783 (23.92.26.69)"),
    ("66.175.219.21",    "us5783.nordvpn.com", "NordVPN IKEv2 US5783 (66.175.219.21)"),
    ("172.104.110.252",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP558 (172.104.110.252)"),
    ("139.162.99.117",   "jp560.nordvpn.com",  "NordVPN IKEv2 JP560 (139.162.99.117)"),
    ("50.116.9.72",      "us5783.nordvpn.com", "NordVPN IKEv2 US5783 (50.116.9.72)"),
    ("45.56.89.149",     "us5783.nordvpn.com", "NordVPN IKEv2 US5783 (45.56.89.149)"),
    ("139.162.197.19",   "uk2326.nordvpn.com", "NordVPN IKEv2 UK#55153"),
    ("139.162.197.135",  "uk2326.nordvpn.com", "NordVPN IKEv2 UK#55154"),
    ("139.162.197.157",  "uk2326.nordvpn.com", "NordVPN IKEv2 UK#55155"),
    ("139.162.197.202",  "uk2326.nordvpn.com", "NordVPN IKEv2 UK#55156"),
    ("139.162.198.51",   "uk2326.nordvpn.com", "NordVPN IKEv2 UK#55157"),
    ("45.33.55.43",      "us5784.nordvpn.com", "NordVPN IKEv2 US#220110"),
    ("74.207.245.108",   "us5784.nordvpn.com", "NordVPN IKEv2 US#220111"),
    ("50.116.14.93",     "us5784.nordvpn.com", "NordVPN IKEv2 US#220112"),
    ("50.116.14.104",    "us5784.nordvpn.com", "NordVPN IKEv2 US#220113"),
    ("66.175.216.87",    "us5784.nordvpn.com", "NordVPN IKEv2 US#220114"),
    ("172.105.217.121",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP#3384"),
    ("172.105.217.125",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP#3385"),
    ("172.105.217.202",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP#3386"),
    ("172.105.217.215",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP#3387"),
    ("172.105.217.223",  "jp558.nordvpn.com",  "NordVPN IKEv2 JP#3388"),
]

def _deduplicate(servers):
    seen = set()
    result = []
    for entry in servers:
        if entry[0] not in seen:
            seen.add(entry[0])
            result.append(entry)
    return result

SERVERS = _deduplicate(_SERVERS_RAW)
