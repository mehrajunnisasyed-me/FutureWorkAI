from flask import Flask, render_template, request
import sqlite3

from model import predict_automation_risk, get_risk_level

app = Flask(__name__)


# ---------------- DATABASE ----------------

def init_db():
    connection = sqlite3.connect("database.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job TEXT NOT NULL,
            risk REAL NOT NULL,
            risk_level TEXT NOT NULL,
            repetitive_tasks INTEGER,
            digital_tasks INTEGER,
            creativity_required INTEGER,
            human_interaction INTEGER,
            decision_making INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(
    job,
    risk,
    risk_level,
    repetitive_tasks,
    digital_tasks,
    creativity_required,
    human_interaction,
    decision_making
):
    connection = sqlite3.connect("database.db")

    connection.execute("""
        INSERT INTO analyses (
            job,
            risk,
            risk_level,
            repetitive_tasks,
            digital_tasks,
            creativity_required,
            human_interaction,
            decision_making
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        job,
        risk,
        risk_level,
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    ))

    connection.commit()
    connection.close()


def get_saved_analyses():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row

    analyses = connection.execute("""
        SELECT * FROM analyses
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return analyses


# ---------------- SKILL RECOMMENDATION ----------------

def recommend_skills(
    repetitive_tasks,
    digital_tasks,
    creativity_required,
    human_interaction,
    decision_making
):
    skills = []

    if digital_tasks >= 60:
        skills.append("AI Tools")
        skills.append("Digital Skills")

    if repetitive_tasks >= 60:
        skills.append("Data Analysis")

    if creativity_required >= 50:
        skills.append("Creative Problem Solving")

    if human_interaction >= 50:
        skills.append("Communication")

    if decision_making >= 50:
        skills.append("Critical Thinking")

    if not skills:
        skills = [
            "AI Tools",
            "Data Analysis",
            "Communication",
            "Problem Solving"
        ]

    return skills


# ---------------- TASK ANALYSIS ----------------

def analyze_tasks(
    repetitive_tasks,
    digital_tasks,
    creativity_required,
    human_interaction,
    decision_making
):
    ai_tasks = []
    human_tasks = []

    if repetitive_tasks >= 60:
        ai_tasks.append("Repetitive and routine work")

    if digital_tasks >= 60:
        ai_tasks.append("Digital data processing")

    if creativity_required >= 50:
        human_tasks.append("Creative problem solving")

    if human_interaction >= 50:
        human_tasks.append("Human communication and support")

    if decision_making >= 50:
        human_tasks.append("Complex decision making")

    if not ai_tasks:
        ai_tasks.append("Basic digital and routine tasks")

    if not human_tasks:
        human_tasks.append("Tasks requiring human judgment")

    return ai_tasks, human_tasks


# ---------------- CAREER RECOMMENDATION ----------------

def recommend_careers(
    repetitive_tasks,
    digital_tasks,
    creativity_required,
    human_interaction,
    decision_making
):
    careers = []

    if digital_tasks >= 70 and decision_making >= 50:
        careers.append("Data Analyst")
        careers.append("AI / ML Specialist")

    if digital_tasks >= 60 and creativity_required >= 50:
        careers.append("UI/UX Designer")
        careers.append("Web Developer")

    if human_interaction >= 60 and creativity_required >= 50:
        careers.append("Teacher / Trainer")
        careers.append("Product Manager")

    if decision_making >= 60 and human_interaction >= 50:
        careers.append("Project Manager")
        careers.append("Business Analyst")

    if repetitive_tasks >= 70 and digital_tasks >= 70:
        careers.append("AI Automation Specialist")

    if not careers:
        careers = [
            "Data Analyst",
            "Web Developer",
            "AI Tools Specialist"
        ]

    return careers[:5]
# ---------------- CAREER ROADMAP ----------------

def generate_roadmap(job):

    job_lower = job.lower()

    if "data analyst" in job_lower:
        return [
            "Step 1: Learn Excel and Data Basics",
            "Step 2: Learn SQL",
            "Step 3: Learn Python",
            "Step 4: Learn Pandas and NumPy",
            "Step 5: Learn Data Visualization",
            "Step 6: Learn Power BI or Tableau",
            "Step 7: Build Real-World Projects",
            "Step 8: Prepare for Internships and Jobs"
        ]

    elif "software developer" in job_lower:
        return [
            "Step 1: Learn Programming Basics",
            "Step 2: Learn Python or Java",
            "Step 3: Learn HTML, CSS and JavaScript",
            "Step 4: Learn Git and GitHub",
            "Step 5: Learn Databases and SQL",
            "Step 6: Learn Backend Development",
            "Step 7: Build Full-Stack Projects",
            "Step 8: Prepare for Internships and Jobs"
        ]

    elif "web developer" in job_lower:
        return [
            "Step 1: Learn HTML",
            "Step 2: Learn CSS",
            "Step 3: Learn JavaScript",
            "Step 4: Learn Git and GitHub",
            "Step 5: Learn Frontend Development",
            "Step 6: Learn Backend Development",
            "Step 7: Build Web Projects",
            "Step 8: Prepare for Internships and Jobs"
        ]

    elif "teacher" in job_lower:
        return [
            "Step 1: Strengthen Subject Knowledge",
            "Step 2: Learn Digital Teaching Tools",
            "Step 3: Learn AI Tools for Education",
            "Step 4: Improve Communication Skills",
            "Step 5: Create Digital Learning Materials",
            "Step 6: Practice Modern Teaching Methods",
            "Step 7: Build a Teaching Portfolio",
            "Step 8: Explore Career Opportunities"
        ]

    else:
        return [
            "Step 1: Understand the Job Fundamentals",
            "Step 2: Identify Important Skills",
            "Step 3: Learn Relevant Digital and AI Tools",
            "Step 4: Improve Communication and Problem Solving",
            "Step 5: Practice Through Projects",
            "Step 6: Build a Professional Portfolio",
            "Step 7: Gain Practical Experience",
            "Step 8: Prepare for Future Career Opportunities"
        ]


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ANALYZE ----------------

@app.route("/analyze", methods=["POST"])
def analyze():

    job = request.form.get("job", "").strip()

    if not job:
        return """
        <h2>Invalid Input</h2>
        <p>Please enter a job title.</p>
        <a href="/">Go Back</a>
        """

    try:
        repetitive_tasks = int(request.form.get("repetitive_tasks"))
        digital_tasks = int(request.form.get("digital_tasks"))
        creativity_required = int(request.form.get("creativity_required"))
        human_interaction = int(request.form.get("human_interaction"))
        decision_making = int(request.form.get("decision_making"))

    except (TypeError, ValueError):

        return """
        <h2>Invalid Input</h2>
        <p>Please enter valid numbers between 0 and 100.</p>
        <a href="/">Go Back</a>
        """

    values = [
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    ]

    if any(value < 0 or value > 100 for value in values):

        return """
        <h2>Invalid Input</h2>
        <p>All task values must be between 0 and 100.</p>
        <a href="/">Go Back</a>
        """

    # ML prediction

    risk = predict_automation_risk(
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    )

    risk_level = get_risk_level(risk)

    # Save analysis

    save_analysis(
        job,
        risk,
        risk_level,
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    )

    # Recommendations

    skills = recommend_skills(
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    )

    ai_tasks, human_tasks = analyze_tasks(
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    )

    careers = recommend_careers(
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    )
    roadmap = generate_roadmap(job)
    return render_template(
        "analysis.html",
        job=job,
        risk=risk,
        risk_level=risk_level,
        repetitive_tasks=repetitive_tasks,
        digital_tasks=digital_tasks,
        creativity_required=creativity_required,
        human_interaction=human_interaction,
        decision_making=decision_making,
        skills=skills,
        ai_tasks=ai_tasks,
        human_tasks=human_tasks,
        careers=careers,
        roadmap=roadmap
    )


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    analyses = get_saved_analyses()

    total_jobs = len(analyses)

    if total_jobs > 0:
        average_risk = round(
            sum(analysis["risk"] for analysis in analyses) / total_jobs,
            1
        )
    else:
        average_risk = 0

    high_risk_jobs = sum(
        1 for analysis in analyses
        if analysis["risk"] >= 70
    )

    return render_template(
        "dashboard.html",
        analyses=analyses,
        total_jobs=total_jobs,
        average_risk=average_risk,
        high_risk_jobs=high_risk_jobs
    )


# ---------------- START APPLICATION ----------------

init_db()


if __name__ == "__main__":
    app.run(debug=True)