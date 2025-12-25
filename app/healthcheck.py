import urllib.request
import sys

URL = "http://127.0.0.1:8080/health"

try:
    with urllib.request.urlopen(URL, timeout=3) as response:
        if response.status == 200:
            sys.exit(0)
        else:
            sys.exit(1)
except Exception as e:
    sys.exit(1)

