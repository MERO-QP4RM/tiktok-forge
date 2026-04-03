from tiktokforge import TikTokSigner, encode, decode

print("=== TTEncrypt (Device Registration Payload) ===")
device_info = {
    "magic_tag": "ss_app_log",
    "header": {
        "aid": 1233,
        "os": "Android",
        "os_version": "9",
        "device_model": "2203121C",
        "version_name": "37.0.4",
    },
}

import json
payload_str = json.dumps(device_info, separators=(",", ":"))
print(f"Original JSON ({len(payload_str)} chars)")

encrypted = TikTokSigner.encrypt(payload_str)
print(f"Encrypted:  {encrypted.hex()[:60]}... ({len(encrypted)} bytes)")
print(f"Header:     {encrypted[:6].hex()} (TTEncrypt magic bytes)")
print()
print("NOTE: TTEncrypt is a one-way payload format for TikTok API.")
print("      Use this encrypted payload in device_register requests.")

print()
print("=== Protobuf Encode/Decode ===")
data = {1: "hello_world", 2: 42, 3: 1706789012}
print(f"Input:     {data}")

encoded = encode(data)
print(f"Encoded:   {encoded.hex()}")

decoded = decode(encoded)
print(f"Decoded:   {decoded}")
assert decoded[1] == "hello_world"
assert decoded[2] == 42
print("Protobuf roundtrip: OK")
