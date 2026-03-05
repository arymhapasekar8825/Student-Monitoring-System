#!C:\Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n") 
print('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ICRE Registration</title>
       <!-- App favicon -->
        <link rel="shortcut icon" href="assets/images/favicon.jpg">
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background-color: #f4f6f9;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
       .header-img {
    width: 100%;         /* take full width on smaller screens */
    max-width: 800px;    /* optional: limit size on big screens */
    height: auto;        /* keeps aspect ratio */
    border-radius: 12px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
}
.container, .container-fluid {
    padding-left: 0 !important;
    padding-right: 0 !important;
    
}
.row {
    margin-left: 0 !important;
    margin-right: 0 !important;
}

/* Mobile optimization */
@media (max-width: 600px) {
    .header-img {
        width: 95%;      /* smaller margin on mobile */
        border-radius: 8px;
    }
}
        .college-name {
            text-align: center;
            margin: 25px 0;
            font-size: 2.2rem;
            font-weight: bold;
            color: #0d6efd;
        }
        .card {
            width:100px
            border-radius: 15px;
            transition: all 0.3s ease-in-out;
        }
        .card:hover {
            transform: translateY(-8px);
            box-shadow: 0px 6px 15px rgba(0,0,0,0.25);
        }
        .btn {
            margin: 5px;
            border-radius: 8px;
        }
      .header{
            display:flex;
          
            justify-content:center;
      }
     
    </style>
</head>
<body>

    <!-- College Header -->
<div class="container mt-3 header">
    <img src="assets/images/header/HeaderImg.jpg" class="header-img" alt="ICRE Header">
</div>
<div class="college-name">Student Mentoring System </div>
    <!-- Cards Section -->
    <div class="container mt-5">
        <div class="row justify-content-center g-5">

            <!-- Student Card -->
            <div class="col-md-5">
                <div class="card shadow-lg h-100">
                    <div class="card-body text-center">
                        <h5 class="card-title text-primary">Student</h5>
                        <p class="card-text">Register or login to access student services and academic resources.</p>
                        
                        <a href="login.py" class="btn btn-outline-primary">Login</a>
      <a href="registration.py" class="btn btn-primary">Register</a>
                    </div>
                </div>
            </div>



            <!-- TPO Card -->
            <div class="col-md-5">
                <div class="card shadow-lg h-100">
                    <div class="card-body text-center">
                        <h5 class="card-title text-danger">Faculty</h5>
                        <p class="card-text">Faculty registration for managing academic resources.</p>
                        <a href="login.py" class="btn btn-danger">Login</a>
        <a href="faculty_registration.py" class="btn btn-outline-danger">Register</a>
                    </div>
                </div>
            </div>

<br><br><br>
        </div>
    </div>
      
    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
''')
