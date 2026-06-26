import joblib

model = joblib.load("model/model.pkl")

def predict_promotion(experience):
    prediction = model.predict([[experience]])

    if prediction[0] == 1:
        return "Promoted"
    return "Not Promoted"

if __name__ == "__main__":
    experience = 7
    result = predict_promotion(experience)
    print(f"Experience: {experience} years")
    print(f"Prediction: {result}")