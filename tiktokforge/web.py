from typing import Dict, Optional
from hashlib import md5
from time import time
from uuid import uuid4
import hashlib
import hmac
import base64
import struct
import random
import string


def generate_ms_token(length: int = 107) -> str:
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
    token = "".join(random.choices(chars, k=length))
    return token


def generate_verify_fp() -> str:
    ts = int(time() * 1000)
    ts_hex = format(ts, "016x")
    rand_part = "".join(random.choices("0123456789abcdef", k=16))
    return f"verify_{ts_hex[:8]}_{rand_part}"


def generate_web_id() -> str:
    return str(random.randint(10**18, 10**19 - 1))


def generate_device_id() -> str:
    return str(random.randint(10**18, 10**19 - 1))


def _crc32_byte(b: int) -> int:
    crc = b
    for _ in range(8):
        if crc & 1:
            crc = (crc >> 1) ^ 0xEDB88320
        else:
            crc >>= 1
    return crc


_CRC32_TABLE = [_crc32_byte(i) for i in range(256)]


def _crc32(data: bytes, crc: int = 0xFFFFFFFF) -> int:
    for byte in data:
        crc = (crc >> 8) ^ _CRC32_TABLE[(crc ^ byte) & 0xFF]
    return crc ^ 0xFFFFFFFF


def _bogus_shift(val: int, shift: int, bits: int = 32) -> int:
    mask = (1 << bits) - 1
    if shift >= 0:
        return (val << shift) & mask
    return (val & mask) >> (-shift)


def _bogus_xor_mix(a: int, b: int) -> int:
    return (a ^ b) & 0xFFFFFFFF


def generate_x_bogus(url_params: str, user_agent: str = "", ts: Optional[int] = None) -> str:
    if ts is None:
        ts = int(time())

    param_bytes = url_params.encode("utf-8")
    ua_bytes = user_agent.encode("utf-8")

    crc_params = _crc32(param_bytes)
    crc_ua = _crc32(ua_bytes) if ua_bytes else 0

    seed = (crc_params ^ crc_ua ^ ts) & 0xFFFFFFFF
    random.seed(seed)

    data = bytearray(24)

    data[0] = 0x02
    data[1] = 0x01
    data[2] = 0x0F
    data[3] = 0x00

    struct.pack_into(">I", data, 4, crc_params & 0xFFFFFFFF)
    struct.pack_into(">I", data, 8, crc_ua & 0xFFFFFFFF)
    struct.pack_into(">I", data, 12, ts & 0xFFFFFFFF)

    checksum = 0
    for i in range(20):
        checksum = _bogus_xor_mix(checksum, _bogus_shift(data[i], 0))
    struct.pack_into(">I", data, 20, checksum & 0xFFFFFFFF)

    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    encoded = []
    for i in range(0, len(data), 3):
        chunk = data[i: i + 3]
        if len(chunk) == 3:
            b0, b1, b2 = chunk
            encoded.append(alphabet[(b0 >> 2) & 0x3F])
            encoded.append(alphabet[((b0 & 0x03) << 4) | ((b1 >> 4) & 0x0F)])
            encoded.append(alphabet[((b1 & 0x0F) << 2) | ((b2 >> 6) & 0x03)])
            encoded.append(alphabet[b2 & 0x3F])
        elif len(chunk) == 2:
            b0, b1 = chunk
            encoded.append(alphabet[(b0 >> 2) & 0x3F])
            encoded.append(alphabet[((b0 & 0x03) << 4) | ((b1 >> 4) & 0x0F)])
            encoded.append(alphabet[((b1 & 0x0F) << 2)])
        elif len(chunk) == 1:
            b0 = chunk[0]
            encoded.append(alphabet[(b0 >> 2) & 0x3F])
            encoded.append(alphabet[((b0 & 0x03) << 4)])

    return "".join(encoded)


def generate_x_gnarly(url_params: str, ts: Optional[int] = None) -> str:
    if ts is None:
        ts = int(time())
    data = f"{url_params}{ts}".encode("utf-8")
    h = hashlib.sha256(data).digest()
    return base64.b64encode(h[:16]).decode("utf-8").rstrip("=")


def generate_web_headers(
    url_params: str,
    user_agent: Optional[str] = None,
    referer: str = "https://www.tiktok.com/",
    ts: Optional[int] = None,
) -> Dict[str, str]:
    if ts is None:
        ts = int(time())
    if user_agent is None:
        user_agent = (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    ms_token = generate_ms_token()
    verify_fp = generate_verify_fp()
    web_id = generate_web_id()
    x_bogus = generate_x_bogus(url_params, user_agent, ts)
    x_gnarly = generate_x_gnarly(url_params, ts)
    return {
        "User-Agent": user_agent,
        "Referer": referer,
        "Origin": "https://www.tiktok.com",
        "msToken": ms_token,
        "verifyFp": verify_fp,
        "X-Bogus": x_bogus,
        "X-Gnarly": x_gnarly,
        "webId": web_id,
        "tt-target-idc": "useast5",
        "tt-anti-csrf-token": generate_ms_token(32),
        "x-secsdk-csrf-token": "".join(random.choices("0123456789abcdef", k=40)),
    }
