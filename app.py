from flask import Flask, render_template, request
from organizer import organize_files

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        folder_path = request.form["folder"]
        message = organize_files(folder_path)

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)