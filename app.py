from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# ---------- إنشاء قاعدة البيانات ----------
def init_db():
    conn = sqlite3.connect("projects.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT NOT NULL,
            type TEXT NOT NULL,
            year INTEGER NOT NULL,
            image TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()


# ---------- الصفحة الرئيسية ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- صفحة المشاريع ----------
@app.route("/projects")
def projects():
    conn = sqlite3.connect("projects.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()
    conn.close()
    return render_template("projects.html", projects=projects)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/services")
def services():
    return render_template("services.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)