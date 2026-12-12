from flask import Flask, render_template, request
import mysql
app = Flask(__name__)
@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        mydb = mysql.connector.connect(
            host = "remotemysql.com",
            user = "Rz8hqnIdk4",
            password = "nd0wK03xe0",
            database = "Rz8hqnIdk4"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM LoginDetails WHERE Name = %s AND Password = %s", (username, password))
        account = mycursor.fetchone()
        if account:
            print("Login Success!")
            name = account[1]
            id = account[0]
            msg = "Logged in Successfully!"
            print('Login Successfully!')
            return render_template('welcome.html', msg=msg, name=name, id=id)
        else:
            msg = "Incorrect Credentials. Kindly Check"
            return render_template('login.html', msg=msg)
    else:
        return render_template('login.html')