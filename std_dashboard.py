#!C:\Python310\python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n")



import stdheader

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

            <!-- end page title -->

            <!-- Start Form Sizing -->
            
            <!-- End Form Sizing -->

        </div> <!-- container-fluid -->
    </div>
    <!-- End Page-content -->
</div>
''')


import footer