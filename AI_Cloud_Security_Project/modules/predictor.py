def predict_escalation(threat):
    if threat == "Suspicious":
        return "Medium escalation probability"
    elif threat == "High Risk Attack":
        return "Immediate escalation expected"
    else:
        return "Low risk"