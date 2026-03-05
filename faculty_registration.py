#!C:\Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n")
print('''<!doctype html>
<html lang="en">
 <head>
        
        <meta charset="utf-8" />
        <title>Register | Minible - Admin & Dashboard Template</title>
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
        
        <!-- Custom External CSS -->
        <link href="assets/css/register.css" rel="stylesheet" type="text/css" />

    </head>

    <body class="authentication-bg">
        <div class="account-pages my-5 pt-sm-5">
            <div class="container">
                
                <div class="row align-items-center justify-content-center">
                    <div class="col-md-8 col-lg-6 col-xl-5">
                        <div class="card">
                           
                            <div class="card-body p-4"> 
                            <div class="text-center">
                            <a href="index.html" class="mb-5 d-block auth-logo">
                                <img src="assets/images/favicon.jpg" alt="" style="width:35%;"  class="logo logo-dark">
                                <img src="assets/images/favicon.jpg" alt=""  style="width:35%;" class="logo logo-light">
                            </a>
                        </div>
                                <div class="text-center mt-2">
                                    <h5 class="text-primary">Register Account</h5>
                                     </div>
                                <div class="p-2 mt-4">
                                      <form action="faculty_reg.py" method="post">
                                        <div class="mb-3">
                                            <label class="form-label" for="user_name">Username</label>
                                            <input type="text" class="form-control" name="user_name" placeholder="Enter Username" required>
                                        </div>
      
                                        <div class="mb-3">
                                            <label class="form-label" for="email">Email</label>
                                            <input type="text" class="form-control" name="email" placeholder="Enter Email" required>
                                        </div>
                
                                    
                                        <div class="mb-3">
                                            <label class="form-label" for="userpassword">Password</label>
                                            <input type="password" class="form-control" name="password" placeholder="Enter Password" required>
                                        </div>

                                        <div class="mt-3 text-end">
                                            <button class="btn btn-primary w-sm waves-effect waves-light" type="submit">Register</button>
                                        </div>

                                        <div class="mt-4 text-center">
                                            <p class="mb-0">Already have an account ? <a href="login.py" class="fw-medium text-primary"> Login now </a> </p>
                                        </div>
 
                                    </form>
                                </div>
            
                            </div>
                        </div>
                        
                    </div>
                </div>
                <!-- end row -->
            </div>
            <!-- end container -->
        </div>

        <!-- JAVASCRIPT -->
        <script src="assets/libs/jquery/jquery.min.js"></script>
        <script src="assets/libs/bootstrap/js/bootstrap.bundle.min.js"></script>
        <script src="assets/libs/metismenu/metisMenu.min.js"></script>
        <script src="assets/libs/simplebar/simplebar.min.js"></script>
        <script src="assets/libs/node-waves/waves.min.js"></script>
        <script src="assets/libs/waypoints/lib/jquery.waypoints.min.js"></script>
        <script src="assets/libs/jquery.counterup/jquery.counterup.min.js"></script>

    </body>
</html>
''')
