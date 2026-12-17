from __future__ import annotations

import os
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse, urlunparse

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
load_dotenv()


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in ("1", "true", "yes", "on")


def _env_int(name: str, default: int, *, min_value: int | None = None) -> int:
    try:
        value = int((os.getenv(name) or str(default)).strip())
    except ValueError:
        value = default
    if min_value is not None:
        value = max(min_value, value)
    return value


def _env_float(name: str, default: float, *, min_value: float | None = None) -> float:
    try:
        value = float((os.getenv(name) or str(default)).strip())
    except ValueError:
        value = default
    if min_value is not None:
        value = max(min_value, value)
    return value


def _env_eth_to_wei(name: str, default_wei: int = 0) -> int:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default_wei
    try:
        wei = int(Decimal(raw.strip()) * Decimal(10) ** 18)
    except (InvalidOperation, ValueError):
        return default_wei
    return max(0, wei)


def normalize_rpc_sepolia_org_url(url: str) -> str:
    raw = (url or "").strip()
    if not raw:
        return raw
    if "://" not in raw:
        raw = f"https://{raw}"
    parsed = urlparse(raw)
    host = (parsed.hostname or "").lower()
    scheme = (parsed.scheme or "").lower()
    if host in ("rpc.sepolia.org", "www.rpc.sepolia.org") and scheme == "http":
        return urlunparse(parsed._replace(scheme="https"))
    return raw


def caldera_sepolia_rpc_cycle_urls() -> list[str]:
    primary = normalize_rpc_sepolia_org_url(
        os.getenv("SEPOLIA_RPC_URL") or os.getenv("CALDERA_SEPOLIA_RPC_URL") or "https://rpc.sepolia.org"
    ).rstrip("/")
    raw_fallbacks = (os.getenv("SEPOLIA_RPC_FALLBACKS") or "").strip()
    fallbacks = [
        x.strip()
        for x in raw_fallbacks.split(",")
        if x.strip()
    ] or [
        "https://ethereum-sepolia-rpc.publicnode.com",
        "https://1rpc.io/sepolia",
        "https://sepolia.drpc.org",
    ]
    seen = {primary.lower()}
    out = [primary]
    for item in fallbacks:
        url = normalize_rpc_sepolia_org_url(item).rstrip("/")
        key = url.lower()
        if key not in seen:
            seen.add(key)
            out.append(url)
    return out


VERIFY_SSL = _env_bool("VERIFY_SSL", True)

TWOCAPTCHA_API_KEY = (os.getenv("TWOCAPTCHA_API_KEY") or os.getenv("CAPTCHA_API_KEY") or "").strip()
CAPTCHA_API_KEY = (os.getenv("CAPTCHA_API_KEY") or TWOCAPTCHA_API_KEY).strip()
CAPTCHA_PROVIDER_URL = (os.getenv("CAPTCHA_PROVIDER_URL") or "https://2captcha.com").rstrip("/")
CAPTCHA_POLL_INTERVAL = _env_float("CAPTCHA_POLL_INTERVAL", 5.0, min_value=1.0)
CAPTCHA_TIMEOUT = _env_float("CAPTCHA_TIMEOUT", 180.0, min_value=30.0)

CAPSOLVER_API_KEY = (os.getenv("CAPSOLVER_API_KEY") or "").strip()
CAPSOLVER_BASE_URL = (os.getenv("CAPSOLVER_BASE_URL") or "https://api.capsolver.com").rstrip("/")
CAPSOLVER_POLL_INTERVAL = _env_float("CAPSOLVER_POLL_INTERVAL", 5.0, min_value=1.0)
CAPSOLVER_TIMEOUT = _env_float("CAPSOLVER_TIMEOUT", 180.0, min_value=30.0)
CAPSOLVER_HTTP_RETRIES = _env_int("CAPSOLVER_HTTP_RETRIES", 3, min_value=1)

SEPOLIA_PK910_ORIGIN = (os.getenv("SEPOLIA_PK910_ORIGIN") or "https://sepolia-faucet.pk910.de").rstrip("/")
SEPOLIA_PK910_CLIVER = (os.getenv("SEPOLIA_PK910_CLIVER") or "2.4.3").strip()
SEPOLIA_PK910_RECAPTCHA_SITEKEY = (
    os.getenv("SEPOLIA_PK910_RECAPTCHA_SITEKEY")
    or "6Leg_psiAAAAAHlE_PSnJuYLQDXbrnBw6G2l_vvu"
).strip()
SEPOLIA_PK910_HCAPTCHA_SITEKEY = (os.getenv("SEPOLIA_PK910_HCAPTCHA_SITEKEY") or "").strip()
SEPOLIA_PK910_RECAPTCHA_ENTERPRISE = _env_bool("SEPOLIA_PK910_RECAPTCHA_ENTERPRISE", False)
SEPOLIA_PK910_RECAPTCHA_PAGEURL = (os.getenv("SEPOLIA_PK910_RECAPTCHA_PAGEURL") or "").strip()
SEPOLIA_PK910_SKIP_NATIVE_WEI = _env_int("SEPOLIA_PK910_SKIP_NATIVE_WEI", 0, min_value=0)
SEPOLIA_PK910_CLAIM_MIN_WEI = _env_int(
    "SEPOLIA_PK910_CLAIM_MIN_WEI",
    _env_eth_to_wei("SEPOLIA_PK910_CLAIM_MIN_ETH", 0),
    min_value=0,
)
SEPOLIA_PK910_CLAIM_MAX_WEI = _env_int(
    "SEPOLIA_PK910_CLAIM_MAX_WEI",
    _env_eth_to_wei("SEPOLIA_PK910_CLAIM_MAX_ETH", 0),
    min_value=0,
)
SEPOLIA_PK910_CLAIM_MIN_MULTIPLIER = _env_float(
    "SEPOLIA_PK910_CLAIM_MIN_MULTIPLIER", 1.0, min_value=1.0
)
SEPOLIA_PK910_CLAIM_MAX_MULTIPLIER = max(
    SEPOLIA_PK910_CLAIM_MIN_MULTIPLIER,
    _env_float("SEPOLIA_PK910_CLAIM_MAX_MULTIPLIER", 1.35, min_value=1.0),
)
SEPOLIA_PK910_MINING_MAX_SEC = _env_int("SEPOLIA_PK910_MINING_MAX_SEC", 900, min_value=60)
SEPOLIA_PK910_START_CAPTCHA_RETRIES = _env_int("SEPOLIA_PK910_START_CAPTCHA_RETRIES", 3, min_value=1)
SEPOLIA_PK910_WS_MAX_RECONNECTS = _env_int("SEPOLIA_PK910_WS_MAX_RECONNECTS", 5, min_value=0)
SEPOLIA_PK910_WS_SEND_TIMEOUT = _env_float("SEPOLIA_PK910_WS_SEND_TIMEOUT", 30.0, min_value=5.0)
SEPOLIA_PK910_WS_RECONNECT_BACKOFF = _env_float("SEPOLIA_PK910_WS_RECONNECT_BACKOFF", 2.0, min_value=0.5)

PK910_CAPTCHA_PROVIDER = (os.getenv("PK910_CAPTCHA_PROVIDER") or "2captcha").strip().lower()
