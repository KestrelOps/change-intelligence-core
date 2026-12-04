from flask import Flask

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


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )