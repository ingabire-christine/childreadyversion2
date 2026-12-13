

from flask import Flask, render_template
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    # Connect to the database
    connection = sqlite3.connect("app.db")
    cursor = connection.cursor()

    # Creating the table if it does not exist yet
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, content TEXT)"
    )

    # Adding the record if the table is empty
    cursor.execute("SELECT COUNT(*) FROM messages")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.execute("INSERT INTO messages (content) VALUES ('hello world')")
        connection.commit()

    # Getting the record from the database
    cursor.execute("SELECT content FROM messages")
    message = cursor.fetchone()[0]

    connection.close()

    # Show the record on the web page
    return render_template("index.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
