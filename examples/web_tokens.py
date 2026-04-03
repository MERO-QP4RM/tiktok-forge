from tiktokforge import (
    generate_ms_token,
    generate_verify_fp,
    generate_web_id,
    generate_device_id,
    generate_x_bogus,
    generate_x_gnarly,
    generate_web_headers,
)

url_params = "aid=1988&app_name=tiktok_web&device_platform=web&channel=tiktok_web&version_code=270000"
user_agent = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

print("=== Web Tokens ===")
print(f"msToken:   {generate_ms_token()}")
print(f"verifyFp:  {generate_verify_fp()}")
print(f"webId:     {generate_web_id()}")
print(f"deviceId:  {generate_device_id()}")
print(f"X-Bogus:   {generate_x_bogus(url_params, user_agent)}")
print(f"X-Gnarly:  {generate_x_gnarly(url_params)}")

print()
print("=== Full Web Headers ===")
headers = generate_web_headers(url_params=url_params, user_agent=user_agent)
for k, v in headers.items():
    display = v[:60] + "..." if len(v) > 60 else v
    print(f"  {k}: {display}")
