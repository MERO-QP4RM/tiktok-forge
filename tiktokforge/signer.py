from typing import Dict, Optional, Union
from urllib.parse import urlencode
from random import choice
from time import time
import json

from tiktokforge.algorithms.argus import Argus
from tiktokforge.algorithms.ladon import Ladon
from tiktokforge.algorithms.gorgon import Gorgon
from tiktokforge.algorithms.stub import generate_stub
from tiktokforge.algorithms.ttencrypt import TTEncrypt
from tiktokforge.algorithms.protobuf import ProtoBuf, protobuf_encode, protobuf_decode


class TikTokSigner:
    DEFAULT_AID: int = 1233
    DEFAULT_LC_ID: int = 2142840551
    DEFAULT_SDK_VER: str = "v05.01.02-alpha.7-ov-android"
    DEFAULT_SDK_VER_CODE: int = 83952160
    DEFAULT_VERSION_NAME: str = "37.0.4"
    DEFAULT_VERSION_CODE: int = 2023700040

    _encryptor: Optional[TTEncrypt] = None

    @classmethod
    def _get_encryptor(cls) -> TTEncrypt:
        if cls._encryptor is None:
            cls._encryptor = TTEncrypt()
        return cls._encryptor

    @staticmethod
    def generate_headers(
        params: Union[str, Dict],
        data: Optional[Union[str, Dict, bytes]] = None,
        device_id: Optional[str] = None,
        aid: Union[str, int] = 1233,
        lc_id: Union[str, int] = 2142840551,
        sdk_ver: str = "v05.01.02-alpha.7-ov-android",
        sdk_ver_code: Union[str, int] = 83952160,
        version_name: str = "37.0.4",
        version_code: Union[str, int] = 2023700040,
        cookie: Optional[str] = None,
        unix: Optional[int] = None,
    ) -> Dict[str, str]:
        aid = int(aid) if isinstance(aid, str) else aid
        lc_id = int(lc_id) if isinstance(lc_id, str) else lc_id
        sdk_ver_code = int(sdk_ver_code) if isinstance(sdk_ver_code, str) else sdk_ver_code
        version_code = int(version_code) if isinstance(version_code, str) else version_code

        if unix is None:
            ticket = time()
            unix = int(ticket)
        else:
            ticket = float(unix)

        if device_id:
            try:
                device_hex = hex(int(device_id))[2:]
            except ValueError:
                device_hex = device_id.lower()
            trace = (
                device_hex
                + "".join(choice("0123456789abcdef") for _ in range(2))
                + "0"
                + hex(aid)[2:]
            )
        else:
            trace = (
                str("%x" % (round(ticket * 1000) & 0xFFFFFFFF))
                + "10"
                + "".join(choice("0123456789abcdef") for _ in range(16))
            )

        headers: Dict[str, str] = {
            "x-ss-req-ticket": str(int(time() * 1000)),
            "x-tt-trace-id": f"00-{trace}-{trace[:16]}-01",
        }

        if data is not None:
            headers["x-ss-stub"] = generate_stub(data=data)

        headers.update(Ladon.encrypt(aid=aid, lc_id=lc_id, unix=unix))
        headers.update(Gorgon.encrypt(params=params, headers=headers, cookie=cookie, unix=unix))
        headers.update(
            Argus.encrypt(
                params=params,
                data=data,
                unix=unix,
                aid=aid,
                lc_id=lc_id,
                device_id=device_id,
                sdk_ver=sdk_ver,
                sdk_ver_code=sdk_ver_code,
                version_name=version_name,
                version_code=version_code,
            )
        )

        if cookie is not None:
            headers["cookie"] = cookie

        return headers

    @classmethod
    def encrypt(cls, data: Union[str, bytes, Dict]) -> bytes:
        if isinstance(data, dict):
            data = json.dumps(data, separators=(",", ":")).encode()
        elif isinstance(data, str):
            data = data.encode()
        return cls._get_encryptor().encrypt(data)

    @classmethod
    def decrypt(cls, data: bytes) -> str:
        return cls._get_encryptor().decrypt(data)

    @classmethod
    def encode(cls, data: Dict) -> bytes:
        return protobuf_encode(data=data)

    @classmethod
    def decode(cls, data: Union[bytes, ProtoBuf]) -> Dict:
        return protobuf_decode(data=data)


def generate_headers(
    params: Union[str, Dict],
    data: Optional[Union[str, bytes, Dict]] = None,
    device_id: str = "",
    aid: Union[int, str] = 1233,
    lc_id: Union[int, str] = 2142840551,
    sdk_ver: str = "v05.01.02-alpha.7-ov-android",
    sdk_ver_code: Union[int, str] = 83952160,
    version_name: str = "37.0.4",
    version_code: Union[int, str] = 2023700040,
    cookie: Optional[str] = None,
    unix: Optional[int] = None,
) -> Dict[str, str]:
    return TikTokSigner.generate_headers(
        params=params,
        data=data,
        device_id=device_id or None,
        aid=aid,
        lc_id=lc_id,
        sdk_ver=sdk_ver,
        sdk_ver_code=sdk_ver_code,
        version_name=version_name,
        version_code=version_code,
        cookie=cookie,
        unix=unix,
    )


def encrypt(data: Union[str, bytes, Dict]) -> bytes:
    return TikTokSigner.encrypt(data)


def decrypt(data: bytes) -> str:
    return TikTokSigner.decrypt(data)


def encode(data: Dict) -> bytes:
    return TikTokSigner.encode(data=data)


def decode(data: Union[bytes, ProtoBuf]) -> Dict:
    return TikTokSigner.decode(data=data)
