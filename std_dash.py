#!C:\Python310\python.exe
import cgi
import cgitb
import http.cookies
import os

cgitb.enable()
print("Content-Type: text/html\n")

import stdheader
# -------------------------
# Check Login Cookie
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")

if not user:
    print("<script>window.location='login.py'</script>")
    exit()

# -------------------------
# HTML Page
# -------------------------

print("""
<!DOCTYPE html>
<html>
<head>
    <title>Student Portal</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <!-- Bootstrap -->
    <link href="assets/css/bootstrap.min.css" rel="stylesheet">

    <!-- Icons -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">

    <style>
        body {
            background-color: #f5f7fb;
        }
        .card-block {
            transition: 0.3s;
            cursor: pointer;
        }
        .card-block:hover {
            transform: translateY(-5px);
            box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
        }
        .icon-style {
            font-size: 40px;
            margin-bottom: 15px;
            color: #556ee6;
        }
    </style>
</head>

<body>

<div class="container mt-5">
    <h3 class="text-center mb-4">Student Profile Portal</h3>

    <div class="row g-4">

        <!-- Personal Info -->
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='personal_info.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-user"></i>
                </div>
                <h5>Personal Information</h5>
                <p class="text-muted">Basic personal details</p>
            </div>
        </div>

        <!-- Educational Info -->
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='educational_info.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-graduation-cap"></i>
                </div>
                <h5>Academic & Family Info</h5>
                <p class="text-muted">Education and family details</p>
            </div>
        </div>

        <!-- Personal Insights -->
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='personal_insights.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-lightbulb"></i>
                </div>
                <h5>Personal Insights</h5>
                <p class="text-muted">Goals and activities</p>
            </div>
        </div>

    </div>

    <!-- Logout Button -->
    <div class="text-center mt-5">
        <a href="logout.py" class="btn btn-danger">Logout</a>
    </div>

</div>

<script src="assets/libs/bootstrap/js/bootstrap.bundle.min.js"></script>

</body>
</html>
""")