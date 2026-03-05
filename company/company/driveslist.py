#!C:\Python310\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

print("Content-Type: text/html\n")

mytr_html=""
mydb=mysql.connector.connect(host="localhost",user="root",password='',database="company_tpo")
mycursor=mydb.cursor(dictionary=True)
query="select * from drives"
mycursor.execute(query)
myresult=mycursor.fetchall()

for x in myresult:
    mytr_html+=f'''
    <tr>
    <td> <a href="drivesdelete.py?drives_id={x['drives_id']}"><button>Delete</button></a></td>
    <td> <a href="drivesedit.py?drives_id={x['drives_id']}"><button>Edit</button></a></td>
        <th>{x['drives_id']}</th>
        <th>{x['company_id']}</th>
        <th>{x['drive_date']}</th>
        <th>{x['venue']}</th>
        <th>{x['eligible_branches']}</th>
        <th>{x['job_profile']}</th>
        <th>{x['package_offered']}</th>
        <th>{x['selection_process']}</th>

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
                                    <h4 class="mb-0">Drives Table</h4>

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
        
                                        <h4 class="card-title">Drives List</h4>
                                         
        
                                        <table id="datatable" class="table table-bordered dt-responsive nowrap" style="border-collapse: collapse; border-spacing: 0; width: 100%;">
                                            <thead>
                                            <tr>
                                                <th>Delete</th>
                                                <th>Edit</th>
                                                <th>Sr.No</th>
                                                <th>Drives Id</th>
                                                <th>Company Id</th>
                                                <th>Drive Date</th>
                                                <th>Venue</th>
                                                <th>Eligible Branches</th>
                                                <th>Job Profile</th>
                                                <th>Package Offered</th>
                                                <th>Selection Process</th>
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