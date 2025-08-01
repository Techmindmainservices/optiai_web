from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

latest_status = {
    "CPU": "-",
    "RAM": "-",
    "Disk": "-",
    "Temperature": "-",
    "AI Diagnosis": "-"
}

@app.route("/")
def index():
    return render_template("index.html", status=latest_status)

@app.route("/api/report", methods=["POST"])
def api_report():
    data = request.json
    if not data:
        return jsonify({"error": "No data received"}), 400

    latest_status["CPU"] = f"{data.get('CPU Usage (%)', '-')}%"
    latest_status["RAM"] = f"{data.get('RAM Usage (%)', '-')}%"
    latest_status["Disk"] = f"{data.get('Disk Usage (%)', '-')}%"
    latest_status["Temperature"] = data.get("CPU Temperature (°C)", "-")
    latest_status["AI Diagnosis"] = data.get("AI Diagnosis", "-")

    return jsonify({"message": "Data received successfully"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0")
