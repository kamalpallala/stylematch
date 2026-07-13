from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

from color_detector import detect_color
from recommendation import get_recommendation

app = Flask(__name__)

# -------------------------------
# Configuration
# -------------------------------

UPLOAD_FOLDER = "static/uploads"

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -------------------------------
# Check Image Extension
# -------------------------------

def allowed_file(filename):

    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# -------------------------------
# Home Page
# -------------------------------

@app.route("/")
def home():

    return render_template("index.html")


# -------------------------------
# Upload Shirt
# -------------------------------

@app.route("/upload", methods=["POST"])
def upload():

    if "shirt" not in request.files:

        return "Please upload a shirt image."

    file = request.files["shirt"]

    if file.filename == "":

        return "Please choose a shirt image."

    if not allowed_file(file.filename):

        return "Only JPG, JPEG and PNG files are allowed."

    filename = secure_filename(file.filename)

    filepath = os.path.join(

        app.config["UPLOAD_FOLDER"],

        filename

    )

    file.save(filepath)

    # Detect Shirt Color

    shirt_color = detect_color(filepath)

    # Get Matching Products

    recommendations = get_recommendation(shirt_color)

    return render_template(

        "result.html",

        image=filename,

        color=shirt_color,

        recommendations=recommendations

    )


# -------------------------------
# Run Application
# -------------------------------

if __name__ == "__main__":

    app.run(debug=True)