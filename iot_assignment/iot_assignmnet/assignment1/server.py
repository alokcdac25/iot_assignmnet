from flask import Flask,request
from DB_CRUD_OPS.db_connection import getDBConnection

server = Flask(__name__)

@server.get('/')
def homepage():
    return "this is homepage"

@server.route('/employee',methods=['GET','POST','PUT','DELETE'])
def employee_ops():
    if request.method == 'GET':
        query = "select *from emp_info;"
        return getDBConnection(query,request.method)
    
    elif request.method == 'POST':
        empid = request.get_json().get('empid')
        name = request.get_json().get('name')
        department = request.get_json().get('department')
        email = request.get_json().get('email')
        salary = request.get_json().get('salary')
        DOJ = request.get_json().get('DOJ')
        query = f"insert into emp_info values({empid},'{name}','{department}','{email}',{salary},'{DOJ}')"
        return getDBConnection(query,request.method)
    
    elif request.method == 'PUT':
        empid = request.get_json().get('empid')
        email = request.get_json().get('email')
        query = f"update emp_info set email='{email}' where empid = {empid}"
        return getDBConnection(query,request.method)
    
    elif request.method == 'DELETE':
        empid = request.get_json().get('empid')
        query = f"delete from emp_info where empid = {empid}"
        return getDBConnection(query,request.method)
    
@server.get('/employee/<string:department>')
def emp_dept(department):
    query = f"select *from emp_info where department = '{department}'"
    return getDBConnection(query,request.method)

@server.get('/employee/salary')
def emp_salary():
    query = "select *from emp_info where salary in (SELECT MIN(SALARY) from emp_info UNION ALL SELECT MAX(SALARY) from emp_info);"
    return getDBConnection(query,request.method)

if __name__ == "__main__":
    server.run(debug=True)