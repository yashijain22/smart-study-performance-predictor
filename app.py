from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load models
reg_model = pickle.load(open("regression_model.pkl", "rb"))
clf_model = pickle.load(open("classification_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    study_hours = float(request.form["study_hours"])
    sleep_hours = float(request.form["sleep_hours"])
    attendance = float(request.form["attendance"])
    previous_score = float(request.form["previous_score"])

    features = np.array([[study_hours, sleep_hours, attendance, previous_score]])

    predicted_score = reg_model.predict(features)[0]
    result = clf_model.predict(features)[0]

    status = "Pass ✅" if result == 1 else "Fail ❌"

    return render_template(
        "index.html",
        prediction_text=f"Predicted Score: {predicted_score:.2f}",
        result_text=f"Status: {status}"
    )

if __name__ == "__main__":
    app.run(debug=True)