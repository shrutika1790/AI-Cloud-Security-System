def apply_response(threat, ip):

    if threat == "High Risk Attack":
        action = f"IP {ip} BLOCKED automatically"
    elif threat == "Suspicious":
        action = f"IP {ip} Under monitoring"
    else:
        action = f"IP {ip} Allowed"

    # Log action into file
    with open("logs/healing_log.txt", "a") as log:
        log.write(action + "\n")

    return action
