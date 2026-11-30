from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "sism-demo-key"
DB = os.path.join(os.path.dirname(__file__), "sism.db")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    con = db()
    con.executescript("""
    CREATE TABLE IF NOT EXISTS internships(
      id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, company TEXT NOT NULL,
      location TEXT NOT NULL, mode TEXT NOT NULL, stipend TEXT NOT NULL,
      duration TEXT NOT NULL, description TEXT NOT NULL, deadline TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS applications(
      id INTEGER PRIMARY KEY AUTOINCREMENT, student TEXT NOT NULL, email TEXT NOT NULL,
      internship_id INTEGER NOT NULL, applied_on TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pending',
      FOREIGN KEY(internship_id) REFERENCES internships(id)
    );
    """)
    if con.execute("SELECT COUNT(*) FROM internships").fetchone()[0] == 0:
        samples = [
            ("Python Developer Intern","TechNova Solutions","Kolkata","Hybrid","₹8,000/month","3 months","Work on Python and Flask applications. Basic Python and database knowledge preferred.","2027-01-15"),
            ("Web Development Intern","BrightByte","Remote","Remote","₹6,000/month","2 months","Assist with responsive websites using HTML, CSS and JavaScript.","2027-01-20"),
            ("Data Analyst Intern","InsightWorks","Howrah","On-site","₹7,500/month","3 months","Prepare reports and analyze datasets using spreadsheets and Python.","2027-01-25")
        ]

        con.executemany(
            "INSERT INTO internships(title,company,location,mode,stipend,duration,description,deadline) VALUES(?,?,?,?,?,?,?,?)",
            samples
        )

    # এগুলো if ব্লকের বাইরে থাকবে
    con.commit()
    con.close()


# Initialize database
init_db()

@app.route("/")
def home():
    con=db()
    internships=con.execute("SELECT * FROM internships ORDER BY id DESC").fetchall()
    apps=con.execute("""SELECT a.*, i.title, i.company FROM applications a
                       JOIN internships i ON i.id=a.internship_id ORDER BY a.id DESC""").fetchall()
    counts={
      "internships":con.execute("SELECT COUNT(*) FROM internships").fetchone()[0],
      "applications":con.execute("SELECT COUNT(*) FROM applications").fetchone()[0],
      "pending":con.execute("SELECT COUNT(*) FROM applications WHERE status='Pending'").fetchone()[0],
      "selected":con.execute("SELECT COUNT(*) FROM applications WHERE status='Accepted'").fetchone()[0]
    }
    con.close()
    return render_template("index.html", internships=internships, applications=apps, counts=counts)

@app.route("/apply/<int:internship_id>", methods=["POST"])
def apply(internship_id):
    student=request.form.get("student","").strip()
    email=request.form.get("email","").strip()
    if not student or not email:
        flash("Please enter your name and email before applying.","error")
    else:
        con=db()
        exists=con.execute("SELECT id FROM applications WHERE internship_id=? AND lower(email)=lower(?)",(internship_id,email)).fetchone()
        valid=con.execute("SELECT id FROM internships WHERE id=?",(internship_id,)).fetchone()
        if not valid: flash("Internship not found.","error")
        elif exists: flash("You have already applied for this internship using this email.","error")
        else:
            con.execute("INSERT INTO applications(student,email,internship_id,applied_on,status) VALUES(?,?,?,?,?)",
                        (student,email,internship_id,datetime.now().strftime("%Y-%m-%d"),"Pending"))
            con.commit(); flash("Application submitted successfully!","success")
        con.close()
    return redirect(url_for("home")+"#internships")

@app.route("/internship/add", methods=["POST"])
def add_internship():
    fields=[request.form.get(k,"").strip() for k in ["title","company","location","mode","stipend","duration","description","deadline"]]
    if not all(fields):
        flash("Please complete every internship field.","error")
    else:
        con=db()
        con.execute("INSERT INTO internships(title,company,location,mode,stipend,duration,description,deadline) VALUES(?,?,?,?,?,?,?,?)",fields)
        con.commit(); con.close(); flash("Internship posting added.","success")
    return redirect(url_for("home")+"#employer")

@app.route("/internship/delete/<int:item_id>", methods=["POST"])
def delete_internship(item_id):
    con=db()
    con.execute("DELETE FROM applications WHERE internship_id=?",(item_id,))
    con.execute("DELETE FROM internships WHERE id=?",(item_id,))
    con.commit(); con.close()
    flash("Internship posting deleted.","success")
    return redirect(url_for("home")+"#employer")

@app.route("/application/status/<int:app_id>", methods=["POST"])
def update_status(app_id):
    status=request.form.get("status")
    if status not in ["Pending","Accepted","Rejected"]:
        flash("Invalid application status.","error")
    else:
        con=db(); con.execute("UPDATE applications SET status=? WHERE id=?",(status,app_id)); con.commit(); con.close()
        flash("Application status updated.","success")
    return redirect(url_for("home")+"#employer")

@app.route("/reset-demo", methods=["POST"])
def reset_demo():
    con=db()
    con.execute("DELETE FROM applications")
    con.execute("DELETE FROM internships")
    con.commit(); con.close()
    init_db()
    flash("Demo data reset successfully.","success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    
    app.run(debug=True)
