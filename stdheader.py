#!C:\Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n") 

import http.cookies
import os
from dbconnect import get_db_connection

# -------------------------
# Check Login
# -------------------------
cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
user = cookie.get("user_id")

if not user:
    print("<script>window.location='login.py'</script>")
    exit()

user_id = user.value

# -------------------------
# Fetch Existing Data
# -------------------------
db = get_db_connection()
cursor = db.cursor(dictionary=True)

cursor.execute("SELECT * FROM student_profile WHERE user_id=%s", (user_id,))
student = cursor.fetchone()

if not student:
    student = {}

print(f'''
<!doctype html>
<html lang="en">

<head>

    <meta charset="utf-8" />
    <title>HTML</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta content="Premium Multipurpose Admin & Dashboard Template" name="description" />
    <meta content="Themesbrand" name="author" />
    <!-- App favicon -->
    <link rel="shortcut icon" href="assets/images/favicon.jpg">

    <!-- Bootstrap Css -->
    <link href="assets/css/bootstrap.min.css" id="bootstrap-style" rel="stylesheet" type="text/css" />
    <!-- Icons Css -->
    <link href="assets/css/icons.min.css" rel="stylesheet" type="text/css" />
    <!-- App Css-->
    <link href="assets/css/app.min.css" id="app-style" rel="stylesheet" type="text/css" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.0/css/all.min.css"
        integrity="sha512-DxV+EoADOkOygM4IR9yXP8Sb2qwgidEmeqAEmDKIOfPRQZOWbXCzLC6vjbZyy0vPisbH2SyW27+ddLVCN+OMzQ=="
        crossorigin="anonymous" referrerpolicy="no-referrer" />
</head>


<body>

    <!-- <body data-layout="horizontal" data-topbar="colored"> -->

    <!-- Begin page -->
    <div id="layout-wrapper">


        <header id="page-topbar">
            <div class="navbar-header" style="background-color: whitesmoke;">
                <div class="d-flex">
                    <!-- LOGO -->
                    <div class="navbar-brand-box">
                        <a href="std_dashboard.py" class="logo logo-dark">
                            <span class="logo-sm">
                                <img src="assets/images/favicon.jpg" alt="" height="22">
                            </span>
                            <span class="logo-lg">
                                <img src="assets/images/favicon.jpg" alt="" height="20">
                            </span>
                        </a>

                        <a href="std_dashboard.py" class="logo logo-light">
                            <span class="logo-sm">
                                <img src="assets/images/favicon.jpg" alt="" height="22">
                            </span>
                            <span class="logo-lg">
                                <img src="assets/images/favicon.jpg" alt="" height="20">
                            </span>
                        </a>
                    </div>

                    <button type="button"
                        class="btn btn-sm px-3 font-size-16 header-item waves-effect vertical-menu-btn">
                        <i class="fa fa-fw fa-bars"></i>
                    </button>


                </div>

                <div class="d-flex">

                    <div class="dropdown d-inline-block d-lg-none ms-2">
                        <button type="button" class="btn header-item noti-icon waves-effect"
                            id="page-header-search-dropdown" data-bs-toggle="dropdown" aria-haspopup="true"
                            aria-expanded="false">
                            <i class="uil-search"></i>
                        </button>
                        <div class="dropdown-menu dropdown-menu-lg dropdown-menu-end p-0"
                            aria-labelledby="page-header-search-dropdown">

                            <form class="p-3">
                                <div class="m-0">
                                    <div class="input-group">
                                        <input type="text" class="form-control" placeholder="Search ..."
                                            aria-label="Recipient's username">
                                        <div class="input-group-append">
                                            <button class="btn btn-primary" type="submit"><i
                                                    class="mdi mdi-magnify"></i></button>
                                        </div>
                                    </div>
                                </div>
                            </form>
                        </div>
                    </div>





                    <div class="dropdown d-inline-block">
                        <button type="button" class="btn header-item waves-effect" id="page-header-user-dropdown"
                            data-bs-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                            <img class="rounded-circle header-profile-user" src="assets/images/users/user.png"
                                alt="Header Avatar">
                            <span class="d-none d-xl-inline-block ms-1 fw-medium font-size-15">{student.get('first_name','')}</span>
                            <i class="uil-angle-down d-none d-xl-inline-block font-size-15"></i>

                        </button>
                        <div class="dropdown-menu dropdown-menu-end">
                            <a class="dropdown-item" href="#"><i
                                    class="uil uil-sign-out-alt font-size-18 align-middle me-1 text-muted"></i> <span
                                    class="align-middle">Sign out</span></a>
                        </div>
                    </div>

                    <div class="dropdown d-inline-block">
                        <button type="button" class="btn header-item noti-icon right-bar-toggle waves-effect">
                            <i class="uil-cog"></i>
                        </button>
                    </div>

                </div>
            </div>
        </header>
        <!-- ========== Left Sidebar Start ========== -->
        <div class="vertical-menu">

            <!-- LOGO -->
            <div class="navbar-brand-box">
                <a href="std_dashboard.py" class="logo logo-dark">
                    <span class="logo-sm">
                        <img src="assets/images/favicon.jpg" style="width:45px;">
                    </span>
                    <span class="logo-lg">
                        <img src="assets/images/favicon.jpg" style="width:55%;">
                    </span>
                </a>

                <a href="std_dashboard.py" class="logo logo-light">
                    <span class="logo-sm">
                        <img src="assets/images/favicon.jpg" style="width:55%;">
                    </span>
                    <span class="logo-lg">
                        <img src="assets/images/favicon.jpg" style="width:55%;">
                    </span>
                </a>
            </div>

            <button type="button" class="btn btn-sm px-3 font-size-16 header-item waves-effect vertical-menu-btn">
                <i class="fa fa-fw fa-bars"></i>
            </button>

            <div data-simplebar class="sidebar-menu-scroll" style="background-color:whitesmoke;">

                <!--- Sidemenu -->
                <div id="sidebar-menu" style="margin-top:30px;">
                    <!-- Left Menu Start -->
                    <ul class="metismenu list-unstyled" id="side-menu">
                        <li class="menu-title">Welcome To Student Profile</li>
      
                                                <li>
                            <a href="std_dashboard.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Dashboard</span>
                            </a>
                        </li>

                        <li>
                            <a href="personal_info.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Personal Info</span>
                            </a>
                        </li>
      
                        <li>
                            <a href="educational_info.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Accademics & Family </span>
                            </a>
                        </li>

                        <li>
                            <a href="personal_insights.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Personal Insights</span>
                            </a>

                        </li>
                        
                    <li>
                            <a href="javascript: void(0);" class="has-arrow waves-effect">
                                <i class="fa-solid fa-box" aria-hidden="true"></i>
                                <span>Student Counseling</span>
                            </a>
                            <ul class="sub-menu">
                                <li>
                            <a href="sem1.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 1 Marks</span>
                            </a>

                        </li>
                        <li>
                            <a href="sem2.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 2 Marks</span>
                            </a>

                        </li>
                        <li>
                            <a href="sem3.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 3 Marks</span>
                            </a>

                        </li>
                        <li>
                            <a href="sem4.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 4 Marks</span>
                            </a>

                        </li>
                        <li>
                            <a href="sem5.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 5 Marks</span>
                            </a>

                        </li>
                        <li>
                            <a href="sem6.py">
                                <i class="fa-solid fa-gear" aria-hidden="true"></i><span>Semester 6 Marks</span>
                            </a>

                        </li>

                            </ul>
                        </li>



                    </ul>
                </div>
                <!-- Sidebar -->
            </div>
        </div>
        <!-- Left Sidebar End -->



        <!-- ============================================================== -->
        <!-- Start right Content here -->
          
''')
