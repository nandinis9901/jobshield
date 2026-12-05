
import pickle

# Load the trained model
with open("model.pkl", "rb") as f:
    vectorizer, model = pickle.load(f)

def ai_predict(title, company, description):
    text = title + " " + company + " " + description
    vec = vectorizer.transform([text])
    chance = model.predict_proba(vec)[0][1]   # chance of fake, 0 to 1
    percent = round(chance * 100, 1)

    if percent >= 70:
        level = "High Risk"
    elif percent >= 40:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    return percent, level