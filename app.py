from flask import Flask, render_template, jsonify, request
import os

app = Flask(__name__)

# Live status (Cloud par yeh memory mein rahega)
appliances = {
    "light": 0,
    "fan": 0
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/status', methods=['GET', 'POST'])
def handle_status():
    if request.method == 'POST':
        data = request.get_json()
        if "light" in data: appliances["light"] = data["light"]
        if "fan" in data: appliances["fan"] = data["fan"]
        return jsonify({"status": "success", "appliances": appliances})
    return jsonify(appliances)

@app.route('/api/esp32', methods=['GET'])
def esp32_status():
    return jsonify(appliances)

if __name__ == '__main__':
    # Cloud hosting ports ke liye config
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
