import sys
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")

print("Running examples/android_sign.py")
exec(open("examples/android_sign.py").read())

print()
print("Running examples/web_tokens.py")
exec(open("examples/web_tokens.py").read())

print()
print("Running examples/encrypt_payload.py")
print()
exec(open("examples/encrypt_payload.py").read())
