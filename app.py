from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Payment Service v1"

@app.route("/health")
def health():
    return "OK"

@app.route("/payment", methods=["POST"])
def payment():
    return jsonify({
        "status": "success",
        "message": "Payment request received",
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
