# /// script
# requires-python = ">=3.8"
# dependencies = ["python-dotenv"]
# ///

import plistlib
import uuid
import os

from servers import SERVERS, USERNAME, PASSWORD

_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(_dir, "nordvpn_root_ca.der"), "rb") as f:
    _cert_data = f.read()

# Fixed UUID shared across profiles so macOS deduplicates the cert on reinstall
_CERT_UUID = "8F5CE61E-1C3F-45AE-9A93-A38C05C566EA"

output_dir = os.path.join(_dir, "macos")
os.makedirs(output_dir, exist_ok=True)

for ip, hostname, name in SERVERS:
    vpn_uuid = str(uuid.uuid4()).upper()
    profile_uuid = str(uuid.uuid4()).upper()

    profile = {
        "PayloadDisplayName": name,
        "PayloadDescription": name,
        "PayloadIdentifier": f"com.nordvpn.profile.{profile_uuid}",
        "PayloadType": "Configuration",
        "PayloadUUID": profile_uuid,
        "PayloadVersion": 1,
        "PayloadRemovalDisallowed": False,
        "PayloadContent": [
            {
                "PayloadDisplayName": "VPN",
                "PayloadDescription": "Configures VPN settings",
                "PayloadIdentifier": f"com.apple.vpn.managed.{vpn_uuid}",
                "PayloadType": "com.apple.vpn.managed",
                "PayloadUUID": vpn_uuid,
                "PayloadVersion": 1,
                "UserDefinedName": name,
                "VPNType": "IKEv2",
                "IKEv2": {
                    "RemoteAddress": ip,
                    "RemoteIdentifier": hostname,
                    "LocalIdentifier": "",
                    "AuthenticationMethod": "None",
                    "ExtendedAuthEnabled": True,
                    "AuthName": USERNAME,
                    "AuthPassword": PASSWORD,
                    "EnablePFS": True,
                    "DisableMOBIKE": 0,
                    "DisableRedirect": 0,
                    "EnableCertificateRevocationCheck": 0,
                    "UseConfigurationAttributeInternalIPSubnet": 0,
                    "DeadPeerDetectionRate": "Medium",
                    "IKESecurityAssociationParameters": {
                        "DiffieHellmanGroup": 20,
                        "EncryptionAlgorithm": "AES-256-GCM",
                        "IntegrityAlgorithm": "SHA2-384",
                        "LifeTimeInMinutes": 1440,
                    },
                    "ChildSecurityAssociationParameters": {
                        "DiffieHellmanGroup": 20,
                        "EncryptionAlgorithm": "AES-256",
                        "IntegrityAlgorithm": "SHA2-384",
                        "LifeTimeInMinutes": 1440,
                    },
                    "Proxies": {
                        "HTTPEnable": 0,
                        "HTTPSEnable": 0,
                    },
                },
            },
            {
                "PayloadDisplayName": "NordVPN Root CA",
                "PayloadDescription": "Adds NordVPN Root CA certificate",
                "PayloadCertificateFileName": "root.der",
                "PayloadContent": _cert_data,
                "PayloadIdentifier": f"com.apple.security.root.{_CERT_UUID}",
                "PayloadType": "com.apple.security.root",
                "PayloadUUID": _CERT_UUID,
                "PayloadVersion": 1,
            },
        ],
    }

    filename = f"{name.replace(' ', '_').replace('#', '')}.mobileconfig"
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "wb") as f:
        plistlib.dump(profile, f, fmt=plistlib.FMT_XML)
    print(f"Created: macos/{filename}")
