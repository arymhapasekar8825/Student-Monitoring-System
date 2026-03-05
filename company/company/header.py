#!C:\Python310\python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n") 
print('''
<!doctype html>
<html lang="en">

 <head>
        
        <meta charset="utf-8" />
        <title>Basic Elements | Minible - Admin & Dashboard Template</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <meta content="Premium Multipurpose Admin & Dashboard Template" name="description" />
        <meta content="Themesbrand" name="author" />
        <!-- App favicon -->
        <link rel="shortcut icon" href="assets/images/favicon.ico">

        <!-- Bootstrap Css -->
        <link href="assets/css/bootstrap.min.css" id="bootstrap-style" rel="stylesheet" type="text/css" />
        <!-- Icons Css -->
        <link href="assets/css/icons.min.css" rel="stylesheet" type="text/css" />
        <!-- App Css-->
        <link href="assets/css/app.min.css" id="app-style" rel="stylesheet" type="text/css" />
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.css" integrity="sha512-5A8nwdMOWrSz20fDsjczgUidUBR8liPYU+WymTZP1lmY9G6Oc7HlZv156XqnsgNUzTyMefFTcsFH/tnJE/+xBg==" crossorigin="anonymous" referrerpolicy="no-referrer" />
    </head>

    
    <body>

    <!-- <body data-layout="horizontal" data-topbar="colored"> -->

        <!-- Begin page -->
        <div id="layout-wrapper">

            
            <header id="page-topbar">
                <div class="navbar-header" style="background-color: #ffa802;">
                    <div class="d-flex">
                        <!-- LOGO -->
                        <div class="navbar-brand-box">
                            <a href="dashboard.py" class="logo logo-dark">
                                <span class="logo-sm">
                                    <img src="assets/images/logo-sm.png" alt="" height="22">
                                </span>
                                <span class="logo-lg">
                                    <img src="assets/images/logo-dark.png" alt="" height="20">
                                </span>
                            </a>

                            <a href="dashboard.py" class="logo logo-light">
                                <span class="logo-sm">
                                    <img src="assets/images/logo-sm.png" alt="" height="22">
                                </span>
                                <span class="logo-lg">
                                    <img src="assets/images/logo-light.png" alt="" height="20">
                                </span>
                            </a>
                        </div>

                        <button type="button" class="btn btn-sm px-3 font-size-16 header-item waves-effect vertical-menu-btn">
                            <i class="fa fa-fw fa-bars"></i>
                        </button>

                       
                    </div>

                    <div class="d-flex">

                        <div class="dropdown d-inline-block d-lg-none ms-2">
                            <button type="button" class="btn header-item noti-icon waves-effect" id="page-header-search-dropdown"
                                data-bs-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                                <i class="uil-search"></i>
                            </button>
                            <div class="dropdown-menu dropdown-menu-lg dropdown-menu-end p-0"
                                aria-labelledby="page-header-search-dropdown">
                    
                                <form class="p-3">
                                    <div class="m-0">
                                        <div class="input-group">
                                            <input type="text" class="form-control" placeholder="Search ..." aria-label="Recipient's username">
                                            <div class="input-group-append">
                                                <button class="btn btn-primary" type="submit"><i class="mdi mdi-magnify"></i></button>
                                            </div>
                                        </div>
                                    </div>
                                </form>
                            </div>
                        </div>
 
 

                        

                        <div class="dropdown d-inline-block">
                            <button type="button" class="btn header-item waves-effect" id="page-header-user-dropdown"
                                data-bs-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                                <img class="rounded-circle header-profile-user" src="assets/images/users/avatar-4.jpg"
                                    alt="Header Avatar">
                                <span class="d-none d-xl-inline-block ms-1 fw-medium font-size-15">Marcus</span>
                                <i class="uil-angle-down d-none d-xl-inline-block font-size-15"></i>
                            </button>
                            <div class="dropdown-menu dropdown-menu-end">
                                <a class="dropdown-item" href="#"><i class="uil uil-sign-out-alt font-size-18 align-middle me-1 text-muted"></i> <span class="align-middle">Sign out</span></a>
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
                    <a href="dashboard.py" class="logo logo-dark">
                         <span class="logo-sm">
                            <img src="assets/images/logo1.png"  style="width:45px;">
                        </span>
                        <span class="logo-lg">
                            <img src="assets/images/logo1.png" style="width:55%;" >
                        </span>
                    </a>

                    <a href="dashboard.py" class="logo logo-light">
                        <span class="logo-sm">
                            <img src="assets/images/logo1.png" style="width:55%;" >
                        </span>
                        <span class="logo-lg">
                            <img src="assets/images/logo1.png" style="width:55%;" >
                        </span>
                    </a>
                </div>

                <button type="button" class="btn btn-sm px-3 font-size-16 header-item waves-effect vertical-menu-btn">
                    <i class="fa fa-fw fa-bars"></i>
                </button>

                <div data-simplebar class="sidebar-menu-scroll" style="background-color:#ffa802;">

                    <!--- Sidemenu -->
                    <div id="sidebar-menu" style="margin-top:30px;">
                        <!-- Left Menu Start -->
                        <ul class="metismenu list-unstyled" id="side-menu">
                            <li class="menu-title">Welcome To Admin Template</li>

                            <li>
                                <a href="dashboard.py">
                                    <i class="fa fa-cog" aria-hidden="true"></i><span>Dashboard</span>
                                </a>
                            </li>
                            
                             <li>
                                <a href="javascript: void(0);" class="has-arrow waves-effect">
                                   <i class="fa fa-product-hunt" aria-hidden="true"></i>
                                    <span>Alumni Master</span>
                                </a>
                                <ul class="sub-menu" aria-expanded="true">
                                    <li>
                                        <a href="alumni.py" class="has-arrow"><i class="fa fa-plus" aria-hidden="true"></i>Alumni Add</a>
                                        <a href="alumnilist.py" class="has-arrow"><i class="fa fa-list" aria-hidden="true"></i>Alumni List</a>
                                         
                                    </li>
                                  
                                </ul>
                            </li>
                            
                           <li>
                                <a href="javascript: void(0);" class="has-arrow waves-effect">
                                   <i class="fa fa-product-hunt" aria-hidden="true"></i>
                                    <span>Company Master</span>
                                </a>
                                <ul class="sub-menu" aria-expanded="true">
                                    <li>
                                        <a href="company.py" class="has-arrow"><i class="fa fa-plus" aria-hidden="true"></i>Company Add</a>
                                        <a href="companylist.py" class="has-arrow"><i class="fa fa-list" aria-hidden="true"></i>Company List</a>
                                         
                                    </li>
                                  
                                </ul>
                            </li>
                             
                            <li>
                                <a href="javascript: void(0);" class="has-arrow waves-effect">
                                   <i class="fa fa-product-hunt" aria-hidden="true"></i>
                                    <span>Drives Master</span>
                                </a>
                                <ul class="sub-menu" aria-expanded="true">
                                    <li>
                                        <a href="drives.py" class="has-arrow"><i class="fa fa-plus" aria-hidden="true"></i>Drives Add</a>
                                        <a href="driveslist.py" class="has-arrow"><i class="fa fa-list" aria-hidden="true"></i>Drives List</a>
                                         
                                    </li>
                                  
                                </ul>
                            </li>
                            
                             <li>
                                <a href="javascript: void(0);" class="has-arrow waves-effect">
                                   <i class="fa fa-product-hunt" aria-hidden="true"></i>
                                    <span> Testimonial Master</span>
                                </a>
                                <ul class="sub-menu" aria-expanded="true">
                                    <li>
                                        <a href="testimonial.py" class="has-arrow"><i class="fa fa-plus" aria-hidden="true"></i>Testimonial Add</a>
                                        <a href="testimoniallist.py" class="has-arrow"><i class="fa fa-list" aria-hidden="true"></i>Testimonial List</a>
                                         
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
