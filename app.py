from preprocessor import Preprocessor
import joblib
import pandas as pd
import gradio as gr

loaded_model = joblib.load('titanic_model.pkl')
loaded_preprocessor = joblib.load('preprocessor.pkl')

def predict_survival(pclass, sex, age, fare, sibsp, parch):

    passenger = pd.DataFrame([{
        'Pclass': pclass,
        'Sex': sex,
        'Age': age,
        'Fare': fare,
        'SibSp': sibsp,
        'Parch': parch
    }])

    passenger_preprocessed = loaded_preprocessor.transform(passenger)

    prediction = loaded_model.predict(passenger_preprocessed)

    if prediction[0] == 1:
        return "This passenger is predicted to survive!"
    else:
        return "This passenger is predicted not to survive."


result = predict_survival(
    pclass=3,
    sex='male',
    age=22,
    fare=7.25,
    sibsp=0,
    parch=0
)

print(result)