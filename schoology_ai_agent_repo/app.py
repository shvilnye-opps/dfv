from flask import Flask, render_template, request, redirect, url_for
import json, os, datetime

app = Flask(__name__)

DATA_FILE = "schoology_assignments.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    else:
        return {"last_fetched": str(datetime.datetime.now()), "assignments": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/")
def index():
    data = load_data()
    assignments = data.get("assignments", [])
    return render_template("index.html", assignments=assignments, last_fetched=data.get("last_fetched"))

@app.route("/submit/<int:aid>")
def submit(aid):
    data = load_data()
    for a in data["assignments"]:
        if a["id"] == aid:
            a["status"] = "Submitted"
            a["submitted_time"] = datetime.datetime.now().isoformat()
    save_data(data)
    return redirect(url_for("index"))

@app.route("/undo/<int:aid>")
def undo(aid):
    data = load_data()
    for a in data["assignments"]:
        if a["id"] == aid:
            a["status"] = "Draft Ready"
            if "submitted_time" in a:
                del a["submitted_time"]
    save_data(data)
    return redirect(url_for("index"))

@app.route("/save", methods=["POST"])
def save():
    data = load_data()
    for a in data["assignments"]:
        new_text = request.form.get(f"draft_{a['id']}")
        if new_text is not None:
            a["draft"] = new_text
    save_data(data)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
