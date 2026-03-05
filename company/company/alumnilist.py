#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type: text/html\n")

mytr_html=""
mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor(dictionary=True)
query="select * from alumni"
mycursor.execute(query)
myresult=mycursor.fetchall()

for x in myresult:
    mytr_html+=f'''
    <tr>
    <td> <a href="alumnidelete.py?alumni_id={x['alumni_id']}"><button>Delete</button></a></td>
    <td> <a href="alumniedit.py?alumni_id={x['alumni_id']}"><button>Edit</button></a></td>
        <th>{x['alumni_id']}</th>
        <th>{x['user_id']}</th>
        <th>{x['full_name']}</th>
        <th>{x['email ']}</th>
        <th>{x['mobile_no']}</th>
        <th>{x['graduation_year']}</th>
        <th>{x['branch']}</th>
        <th>{x['current_company']}</th>
        <th>{x['current_designation']}</th>
        <th>{x['linkedin_profile']}</th>
        <th>{x['created_at']}</th>
      </tr>
    '''
import header

print(f'''
<div class="main-content">

                <div class="page-content">
                    <div class="container-fluid">

                        <!-- start page title -->
                        <div class="row">
                            <div class="col-12">
                                <div class="page-title-box d-flex align-items-center justify-content-between">
                                    <h4 class="mb-0">Comapany Table</h4>

                                    <div class="page-title-right">
                                         
                                    </div>

                                </div>
                            </div>
                        </div>
                        <!-- end page title -->
                        
                        <div class="row">
                            <div class="col-12">
                                <div class="card">
                                    <div class="card-body">
        
                                        <h4 class="card-title">Alumni List</h4>
                                         
        
                                        <table id="datatable" class="table table-bordered dt-responsive nowrap" style="border-collapse: collapse; border-spacing: 0; width: 100%;">
                                            <thead>
                                            <tr>
                                                <th>Delete</th>
                                                <th>Edit</th>
                                                <th>Alumni ID</th>
                                                <th>User ID</th>
                                                <th>Full Name</th>
                                                <th>Email </th>
                                                <th>Mobile No </th>
                                                <th>Graduation Year</th>
                                                <th>Branch</th>
                                                <th>Current Company</th>
                                                <th>Current Designation</th>
                                                <th>Linkedin Profile</th>
                                                <th>Created At</th>
                                            </tr>
                                            </thead>
                                               
        
                                            <tbody>
                                                {
                                                     mytr_html
                                                 }
                                            </tbody>
                                        </table>
        
                                    </div>
                                </div>
                            </div> <!-- end col -->
                        </div> <!-- end row -->
         

                    </div> <!-- container-fluid -->
                </div>
                <!-- End Page-content -->
''')
import footer