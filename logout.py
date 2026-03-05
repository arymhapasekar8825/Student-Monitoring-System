#!C:\Python310\python.exe

import http.cookies

print("Content-Type: text/html")

# Create cookie object
cookie = http.cookies.SimpleCookie()

# Expire user_id cookie
cookie["user_id"] = ""
cookie["user_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
cookie["user_id"]["path"] = "/"

# Expire role cookie
cookie["role"] = ""
cookie["role"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
cookie["role"]["path"] = "/"

# Output cookie headers
print(cookie.output())
print()

# Redirect to login page
print("""
<html>
<head>
<script>
    alert("Logged out successfully!");
    window.location.href = "login.py";
</script>
</head>
<body></body>
</html>
""")