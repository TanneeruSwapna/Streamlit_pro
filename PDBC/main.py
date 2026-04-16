import mysql.connector

dbConnection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Dream@0502",
    database="sms"
)

print(dbConnection)
print("db Connected successfully")


curObj=dbConnection.cursor() # cursor object is to enabling to performing crud operations

curObj.execute( 

"""
CREATE TABLE IF NOT EXISTS students (
    name varchar(50) not null, 
    age int, 
    email varchar (30) unique not null
)
""")
 
curObj.execute("SELECT * FROM  students") 
allStuData = curObj.fetchall()


def login():
    curObj.execute("Select * from students")
    allStuData = curObj.fetchall()
    print(allStuData,"allData at login func in 32 th line")
    nLogin= input("Enter user name:")
    eLogin=input("Enter user email: ")
    found=False
    for i in allStuData:
        if i[0] == nLogin and i[2] == eLogin:
             print("Login Sucessfully")
             found =True
        #else:
          #  continue 
    if not found:
        print("Login Failed ! User not dound.")
#login()


 

def register():
    n= input("Enter Your Name:---")
    e=input ("Enter Your Email:---")
    a=int(input("Enter Your age :---"))
    p=input("Enter Your Password:---")
    cp=input("Enter confirm Password:---")

    totalStuCount = len(allStuData)  #[(),(),()]

    if p == cp:
        query = "INSERT INTO students ( name, age, email) values (%s,%s,%s)"
        data = (n,a,e) 
        curObj.execute(query,data)
        dbConnection.commit()
        print("student registed sucessfully")
        login()
    else :
        print("p and cp are not matching")

register()