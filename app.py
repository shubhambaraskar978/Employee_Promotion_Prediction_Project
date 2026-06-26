from flask import Flask, request
from src.predict import predict_promotion

app = Flask(__name__)


@app.route("/")
def home():
    return "Employee Promotion Prediction"


@app.route("/predict", methods=["POST"])
def predict():

    experience = int(request.form["experience"])

    result = predict_promotion(experience)

    return result


if __name__ == "__main__":
    app.run(debug=True)