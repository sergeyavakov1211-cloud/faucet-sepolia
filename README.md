# Standalone Sepolia pk910 faucet

This folder is independent from the original project. Copy it into another project or send it as-is.

## Setup

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Install Node.js too. This is required because `sepolia_pk910_captcha.js` is executed by node to parse the pk910 captcha challenge.

## Configure

Fill `.env`:

```env
FAUCET_ADDRESS=0xYourWallet
PK910_CAPTCHA_PROVIDER=2captcha
TWOCAPTCHA_API_KEY=your_key
CAPSOLVER_API_KEY=
PROXY_URL=
```

For CapSolver as primary with 2Captcha fallback:

```env
PK910_CAPTCHA_PROVIDER=capsolver
CAPSOLVER_API_KEY=your_capsolver_key
TWOCAPTCHA_API_KEY=your_2captcha_key
```

Use a sticky proxy if you use a proxy. pk910 checks that captcha solving and submit come from the same egress.

Optional amount range:

```env
SEPOLIA_PK910_CLAIM_MIN_MULTIPLIER=1.00
SEPOLIA_PK910_CLAIM_MAX_MULTIPLIER=1.35
# or exact ETH target range:
# SEPOLIA_PK910_CLAIM_MIN_ETH=0.02
# SEPOLIA_PK910_CLAIM_MAX_ETH=0.035
```

## Run

```powershell
python run_faucet.py
```

Or without `.env` address:

```powershell
python run_faucet.py --address 0xYourWallet --proxy http://user:pass@host:port
```
