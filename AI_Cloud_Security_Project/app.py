from flask import Flask
import pandas as pd

from modules.detector import detect_threat
from modules.predictor import predict_escalation
from modules.response import apply_response

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>AI Cloud Security Dashboard</title>
<style>
body { background:#0f172a; color:white; font-family:Arial; text-align:center; }
button { padding:12px 25px; font-size:18px; background:#22c55e; border:none; cursor:pointer; }
table { margin:auto; margin-top:20px; border-collapse: collapse; }
td, th { border:1px solid white; padding:8px; }
th { background:#1e293b; }
</style>
</head>
<body>

<h1>AI-Driven Self-Healing Cloud Security System</h1>

<form method="get">
<button>Run Live Detection</button>
</form>

<table>
<tr>
<th>IP</th>
<th>Requests</th>
<th>Threat</th>
<th>Prediction</th>
<th>Response</th>
</tr>
{rows}
</table>

</body>
</html>
"""

@app.route("/")
def dashboard():
    data = pd.read_csv("data/activity_log.csv")

    rows_html = ""

    for index, row in data.iterrows():
        ip = row["ip"]
        requests = row["requests"]

        threat = detect_threat(requests)
        prediction = predict_escalation(threat)
        response = apply_response(threat, ip)

        rows_html += f"""
        <tr>
        <td>{ip}</td>
        <td>{requests}</td>
        <td>{threat}</td>
        <td>{prediction}</td>
        <td>{response}</td>
        </tr>
        """

    return HTML_PAGE.replace("{rows}", rows_html)

if __name__ == "__main__":
    app.run(debug=True)