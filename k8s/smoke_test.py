import os
import urllib.request
import urllib.error

url = os.environ.get('SMOKE_TEST_URL', 'http://localhost/health')

try:
    with urllib.request.urlopen(url, timeout=5) as response:
        body = response.read().decode('utf-8')
        print(f'OK: {response.status} - {body}')
except urllib.error.HTTPError as e:
    print(f'FAILED: HTTP {e.code} - {e.reason}')
    raise
except urllib.error.URLError as e:
    print(f'FAILED: {e.reason}')
    raise
