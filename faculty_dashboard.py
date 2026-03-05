#!C:\Python310\python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n")



import tpo_header

print('''
<div class="main-content">
    <div class="page-content">
        <div class="container-fluid">

            <!-- start page title -->
            <div class="row">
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

    
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='student_list.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-user"></i>
                </div>
                <h5>Student Master</h5>
                <p class="text-muted">Basic personal details</p>
            </div>
        </div>

      
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='create_meeting.py '">
                <div class="icon-style">
                    <i class="fa-solid fa-people-group"></i>
                </div>
                <h5>Meeting Master</h5>
                <p class="text-muted">Create and manage meetings</p>
            </div>
        </div>

 
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='create_counseling.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-circle-exclamation"></i>
                </div>
                <h5>Counseling Records</h5>
                <p class="text-muted">Track and manage counseling sessions</p>
            </div>
        </div>
      


 
        <div class="col-md-4">
            <div class="card text-center p-4 card-block"
                 onclick="location.href='progresslist.py'">
                <div class="icon-style">
                    <i class="fa-solid fa-circle-exclamation"></i>
                </div>
                <h5>Progress Records</h5>
                <p class="text-muted">Track and manage progress</p>
            </div>
        </div>

    </div>

    <!-- Logout Button -->
    <div class="text-center mt-5">
        <a href="logout.py" class="btn btn-danger">Logout</a>
    </div>

</div>

<script src="assets/libs/bootstrap/js/bootstrap.bundle.min.js"></script>

            <!-- end page title -->

            <!-- Start Form Sizing -->
            
            <!-- End Form Sizing -->

        </div> <!-- container-fluid -->
    </div>
    <!-- End Page-content -->
</div>
''')


import footer;