from __future__ import annotations

import argparse
import asyncio
from dataclasses import dataclass, field
import os
from typing import Any

from eth_utils import to_checksum_address
from loguru import logger

import config  # loads .env from this folder
from sepolia_pk910_http import sepolia_pk910_prefund_http


DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)


@dataclass
class FaucetAccount:
    address: str
    fingerprint: dict[str, Any] = field(default_factory=lambda: {"user_agent": DEFAULT_UA})


@dataclass
class FaucetContext:
    account: FaucetAccount
    proxy: str | None = None


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Standalone Sepolia pk910 faucet runner")
    parser.add_argument("--address", default=os.getenv("FAUCET_ADDRESS", ""), help="Wallet address to fund")
    parser.add_argument("--proxy", default=os.getenv("PROXY_URL", ""), help="Optional sticky proxy URL")
    parser.add_argument("--user-agent", default=os.getenv("USER_AGENT", DEFAULT_UA), help="User-Agent for curl_cffi")
    return parser


async def _amain() -> int:
    args = _build_parser().parse_args()
    if not args.address.strip():
        raise SystemExit("Set --address or FAUCET_ADDRESS in .env")

    address = to_checksum_address(args.address.strip())
    proxy = args.proxy.strip() or None
    ctx = FaucetContext(
        account=FaucetAccount(
            address=address,
            fingerprint={"user_agent": args.user_agent.strip() or DEFAULT_UA},
        ),
        proxy=proxy,
    )
    logger.info(f"[{address}] starting Sepolia pk910 faucet")
    await sepolia_pk910_prefund_http(ctx)
    logger.success(f"[{address}] done")
    return 0


def main() -> None:
    raise SystemExit(asyncio.run(_amain()))


if __name__ == "__main__":
    main()
