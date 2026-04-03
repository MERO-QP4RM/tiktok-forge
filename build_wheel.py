import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
result = subprocess.run(
    [sys.executable, "-m", "build", "--wheel"],
    capture_output=False
)
sys.exit(result.returncode)
