__version__ = "0.0.1"
__author__ = "MERO"
__contact__ = "TG@QP4RM"
__license__ = "MIT"

from tiktokforge.signer import (
    TikTokSigner,
    generate_headers,
    encrypt,
    decrypt,
    encode,
    decode,
)
from tiktokforge.web import (
    generate_ms_token,
    generate_verify_fp,
    generate_web_id,
    generate_device_id,
    generate_x_bogus,
    generate_x_gnarly,
    generate_web_headers,
)
from tiktokforge.algorithms.protobuf import ProtoBuf, protobuf_encode, protobuf_decode
from tiktokforge.algorithms.argus import Argus
from tiktokforge.algorithms.gorgon import Gorgon
from tiktokforge.algorithms.ladon import Ladon
from tiktokforge.algorithms.stub import generate_stub
from tiktokforge.algorithms.ttencrypt import TTEncrypt

__all__ = [
    "TikTokSigner",
    "generate_headers",
    "encrypt",
    "decrypt",
    "encode",
    "decode",
    "generate_ms_token",
    "generate_verify_fp",
    "generate_web_id",
    "generate_device_id",
    "generate_x_bogus",
    "generate_x_gnarly",
    "generate_web_headers",
    "ProtoBuf",
    "protobuf_encode",
    "protobuf_decode",
    "Argus",
    "Gorgon",
    "Ladon",
    "generate_stub",
    "TTEncrypt",
]
