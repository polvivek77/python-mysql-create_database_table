import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = "password@123",
    database = "firstdb"
)

mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM residents")

columns = [col[0] for col in mycursor.description]
print("Columns:", columns)

for row in mycursor:
    print(row)