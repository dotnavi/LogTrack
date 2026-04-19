from flask import Flask, request, jsonify

app = Flask(__name__)

# Basic endpoint to verify the API is running
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "up", "message": "LogTracker is running"}), 200

# The core logic: counting log levels
@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    
    # Check if 'logs' exists in the incoming data
    if not data or 'logs' not in data:
        return jsonify({"error": "Invalid input. Please provide a 'logs' list."}), 400
    
    logs = data['logs']
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    
    for log in logs:
        log_upper = log.upper()
        if "ERROR" in log_upper:
            counts["ERROR"] += 1
        elif "WARNING" in log_upper:
            counts["WARNING"] += 1
        elif "INFO" in log_upper:
            counts["INFO"] += 1
            
    return jsonify({
        "summary": counts,
        "total_processed": len(logs)
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)