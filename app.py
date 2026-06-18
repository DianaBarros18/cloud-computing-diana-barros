import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    student_name = os.environ.get("STUDENT_NAME", "Diana Carolina Barros")
    course_name = os.environ.get("COURSE_NAME", "Cloud Computing")
    return render_template(
        "index.html",
        student_name=student_name,
        course_name=course_name
    )

@app.route("/health")
def health():
    return {"status": "ok", "message": "Application is running in the cloud"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
