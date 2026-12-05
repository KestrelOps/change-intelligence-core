from flask import Flask
from flask import request
from scoring.risk_engine import RiskEngine
risk_engine = RiskEngine()
app = Flask(__name__)


@app.route("/")
def home():
    return {
        "service": "KestrelOps Change Intelligence Core",
        "version": "0.1.0",
        "status": "running"
    }


@app.route("/health")
def health():
    return {
        "status": "healthy"
    }

@app.route("/analyze-change", methods=["POST"])
def analyze_change():

    payload = request.get_json(silent=True)

    risk_score = risk_engine.calculate(payload)
    return {
        "status": "success",
        "change_id": payload.get("change_id"),
        "risk_score": risk_score,
        "change": payload
    }


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )