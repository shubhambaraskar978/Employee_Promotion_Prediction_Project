import joblib

model = joblib.load("model/model.pkl")


def test_employee_promotion():

    prediction = model.predict([[7]])

    assert prediction[0] == 1