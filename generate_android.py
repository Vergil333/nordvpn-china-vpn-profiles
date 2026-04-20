# /// script
# requires-python = ">=3.8"
# dependencies = ["python-dotenv"]
# ///

import json
import uuid
import os

from servers import SERVERS, USERNAME, PASSWORD

output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "android")
os.makedirs(output_dir, exist_ok=True)

for ip, hostname, name in SERVERS:
    profile = {
        "uuid": str(uuid.uuid4()),
        "name": name,
        "type": "ikev2-eap",
        "mtu": 1280,
        "remote": {
            "addr": ip,
            "id": hostname,
            "certreq": True,
        },
        "local": {
            "eap_id": USERNAME,
            "shared_secret": PASSWORD,
        },
        "split-tunneling": {
            "block-ipv6": True,
        },
    }

    filename = f"{name.replace(' ', '_').replace('#', '')}.sswan"
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "w") as f:
        json.dump(profile, f, indent=2)
    print(f"Created: android/{filename}")
