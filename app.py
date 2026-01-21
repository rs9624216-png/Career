from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import io                        # For in-memory image buffer
import base64       
import joblib

knn_model = joblib.load("model/knn_model.pkl")
label_encoder = joblib.load("model/label_encoder.pkl")
import warnings
warnings.filterwarnings("ignore")


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")   # opens first by link

# ---------------- LOGIN / REGISTER ----------------
@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/about")
def aboutr():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/instructions", methods=["POST"])
def instructions():
    return render_template("instructions.html")

@app.route("/test")
def test():
    return render_template("questionnaire.html")


@app.route("/result", methods=["GET", "POST"])
def result():
    career = "Data Scientist"
    options = ["Data Analyst", "ML Engineer", "AI Researcher"]
    scores = [90, 75, 60]
    explanation = "Based on your skills and interests, these careers are suitable for you."

    plt.figure(figsize=(5,4))
    plt.bar(options, scores)
    plt.ylim(0, 100)
    plt.title("Career Fit Scores")
    plt.ylabel("Match %")

    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight")
    buf.seek(0)
    graph_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    plt.close()

    return render_template(
        "result.html",
        career=career,
        options=options,
        explanation=explanation,
        graph_base64=graph_base64
    )


if __name__ == "__main__":
    
     app.run(host="127.0.0.1", port=7777, debug=False)
