def explain_threat(row):
    reasons = []

    if row["failed_logins"] >= 4:
        reasons.append("multiple failed login attempts")

    if row["login_hour"] <= 3 or row["login_hour"] >= 22:
        reasons.append("login activity outside normal working hours")

    if row["src_bytes"] >= 5000:
        reasons.append("unusually high outgoing data volume")

    if row["dst_bytes"] <= 100:
        reasons.append("unusually low response size from destination")

    if row["protocol"] == "ssh":
        reasons.append("use of SSH protocol, which may indicate remote access activity")

    if len(reasons) == 0:
        return "No major behavioural anomaly was detected."

    explanation = "This activity is suspicious because it shows " + ", ".join(reasons) + "."
    return explanation
