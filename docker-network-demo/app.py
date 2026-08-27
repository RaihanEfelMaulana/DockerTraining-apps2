from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def hello():
    return {
        "message": "Hello from Python!"
    }

@app.route("/users")
def users():

    db = mysql.connector.connect(
        host="mysql-demo",
        user="root",
        password="docker",
        database="training"
    )

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)