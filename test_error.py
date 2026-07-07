import urllib.request, urllib.parse, urllib.error
data = urllib.parse.urlencode({'username': 'alice', 'password': 'password123'}).encode()
req = urllib.request.Request('http://localhost:8080/api/auth/signup', data=data)
try:
    urllib.request.urlopen(req)
    print("Success")
except urllib.error.HTTPError as e:
    print("HTTP Error:", e.code)
    print(e.read().decode())
except Exception as e:
    print(str(e))
