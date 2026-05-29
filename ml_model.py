def predict_health(glucose, haemoglobin, cholesterol):
    if glucose > 140:
        return "Risk of Diabetes"
    elif cholesterol > 200:
        return "High Cholesterol Risk"
    elif haemoglobin < 12:
        return "Possible Anaemia"
    else:
        return "Healthy"
