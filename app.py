from flask import Flask, render_template
import mysql.connector
app = Flask(__name__)
# Correct DB config
DB_config = {
    'host': 'localhost',
    'user': 'root',       # your MySQL username
    'password': 'root',   # your MySQL password
    'database': 'TRAININNG'
}

def get_db_connection():
    return mysql.connector.connect(**DB_config)



@app.route('/user/add')
def add_user():
    conn = get_db_connection()
    cursor = conn.cursor()  # must call it
    sql = "INSERT INTO users(name, email) VALUES (%s, %s);"
    values = ('zamin', 'zamin@example.com')
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    return "User added successfully"

@app.route("/")
def home():
    return "This is the first page"

@app.route("/user/<username>")
def user(username):
    return f"Hello, {username}"

@app.route("/html")
def html():
    return render_template('new.html')


if __name__ == "__main__":
    app.run(debug=True)