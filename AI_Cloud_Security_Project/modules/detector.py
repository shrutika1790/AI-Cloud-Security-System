def detect_threat(requests):
    if requests < 100:
        return "Normal"
    elif requests < 300:
        return "Suspicious"
    else:
        return "High Risk Attack"