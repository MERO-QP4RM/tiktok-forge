from tiktokforge import TikTokSigner, generate_headers
from tiktokforge.algorithms import Argus, Gorgon, Ladon

params = "aid=1233&app_name=musical_ly&device_platform=android&os_version=9&device_type=2203121C"

print("=== TikTokSigner.generate_headers() ===")
headers = TikTokSigner.generate_headers(params=params)
for k, v in headers.items():
    print(f"  {k}: {v[:60]}..." if len(v) > 60 else f"  {k}: {v}")

print()
print("=== Individual Algorithms ===")

ladon = Ladon.encrypt(aid=1233, lc_id=2142840551)
print(f"  x-ladon:   {ladon['x-ladon'][:40]}...")

gorgon = Gorgon.encrypt(params=params)
print(f"  x-gorgon:  {gorgon['x-gorgon']}")
print(f"  x-khronos: {gorgon['x-khronos']}")

argus = Argus.encrypt(params=params)
print(f"  x-argus:   {argus['x-argus'][:40]}...")

print()
print("=== shortcut generate_headers() ===")
h2 = generate_headers(
    params=params,
    cookie="sessionid=example123",
)
print(f"  x-gorgon: {h2['x-gorgon']}")
print(f"  cookie:   {h2.get('cookie', 'N/A')}")
