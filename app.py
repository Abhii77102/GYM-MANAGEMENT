from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="gym_management"
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_member():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        phone = request.form["phone"]
        membership = request.form["membership"]
        date = request.form["date"]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO members (name, age, phone, membership, join_date) VALUES (%s,%s,%s,%s,%s)",
            (name, age, phone, membership, date)
        )
        db.commit()
        return redirect("/members")

    return render_template("add_member.html")

@app.route("/members")
def members():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM members")
    data = cur.fetchall()
    return render_template("members.html", members=data)

@app.route("/edit/<int:member_id>", methods=["GET", "POST"])
def edit_member(member_id):
    db = get_db()
    cur = db.cursor()
    
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        phone = request.form["phone"]
        membership = request.form["membership"]
        date = request.form["date"]
        
        cur.execute(
            "UPDATE members SET name=%s, age=%s, phone=%s, membership=%s, join_date=%s WHERE id=%s",
            (name, age, phone, membership, date, member_id)
        )
        db.commit()
        return redirect("/members")
    
    cur.execute("SELECT * FROM members WHERE id=%s", (member_id,))
    member = cur.fetchone()
    return render_template("edit_member.html", member=member)

@app.route("/delete/<int:member_id>")
def delete_member(member_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM members WHERE id=%s", (member_id,))
    db.commit()
    return redirect("/members")

if __name__ == "__main__":
    app.run(debug=True)
