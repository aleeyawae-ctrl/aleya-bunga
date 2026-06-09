from flask import Flask, render_template, jsonify
import datetime

app = Flask(__name__)

profile = {
    "full_name": "Aleeya Wae",
    "nickname": ["Ale", "Wae"],
    "birthplace": "Dumai",
    "birthdate": "August 30, 2005",
    "current_city": "Rumbai, Pekanbaru",
    "alumni": "SMAS YKPP Dumai",
    "university": "Politeknik Caltex Riau",
    "study_program": "Electronic Systems Engineering Technology",
    "hobbies": [
        {"name": "Drawing", "icon": "✏️", "desc": "Sketching ideas and characters"},
        {"name": "Painting", "icon": "🎨", "desc": "Bringing colors to life on canvas"},
        {"name": "Badminton", "icon": "🏸", "desc": "Smashing it on the court"},
        {"name": "Gaming", "icon": "🎮", "desc": "Exploring virtual worlds"},
    ],
    "skills": [
        {"name": "Electronics", "level": 80},
        {"name": "Drawing & Art", "level": 90},
        {"name": "Badminton", "level": 75},
        {"name": "Problem Solving", "level": 85},
    ],
    "quote": "Engineering meets artistry — I build circuits and paint worlds.",
}

@app.route("/")
def index():
    return render_template("index.html", profile=profile)

@app.route("/api/profile")
def api_profile():
    return jsonify(profile)

@app.route("/api/age")
def api_age():
    birth = datetime.date(2005, 8, 30)
    today = datetime.date.today()
    age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    return jsonify({"age": age, "next_birthday": str(datetime.date(today.year if today < datetime.date(today.year, 8, 30) else today.year + 1, 8, 30))})

if __name__ == "__main__":
    app.run(debug=True)