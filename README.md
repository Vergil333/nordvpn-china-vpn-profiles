# NordVPN IKEv2 Profile Generator

Scripts that automate the manual IKEv2 VPN profile setup described in NordVPN's official workarounds for users unable to connect from China:

- **Android** (strongSwan): https://support.nordvpn.com/hc/en-us/articles/38297934721809
- **macOS**: https://support.nordvpn.com/hc/en-us/articles/38298273904401

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Setup

Copy the env template and fill in your [NordVPN service credentials](https://my.nordaccount.com/dashboard/nordvpn/manual-configuration/):

```sh
cp .env.template .env
# edit .env with your credentials
```

## Usage

```sh
uv run generate_android.py   # → android/*.sswan
uv run generate_macos.py     # → macos/*.mobileconfig
```

## Importing profiles

**Android** — Open the [strongSwan VPN Client](https://play.google.com/store/apps/details?id=org.strongswan.android), tap the menu → *Import VPN profiles*, and select a `.sswan` file.

**macOS** — Double-click a `.mobileconfig` file, click **OK** on the "Profile Downloaded" prompt, then go to **System Settings → General → Device Management** (or Privacy & Security → Profiles on older macOS) to install it. The NordVPN Root CA certificate is bundled inside — no separate install needed.
