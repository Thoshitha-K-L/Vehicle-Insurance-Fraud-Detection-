"""
Simplified Vehicle Insurance Fraud Detection System
"""
from flask import Flask, jsonify, request, send_from_directory
import random
from datetime import datetime
import os

app = Flask(__name__)

# Enable CORS for all routes
@app.after_request
def add_cors_headers(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/')
def index():
    """Serve the main frontend page"""
    return send_from_directory('frontend', 'index.html')

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JavaScript files"""
    return send_from_directory('frontend/js', filename)

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Serve CSS files"""
    return send_from_directory('frontend/css', filename)

@app.route('/api/v1/check-vehicle', methods=['POST', 'OPTIONS'])
def check_vehicle():
    """Simple endpoint to check a vehicle for fraud"""
    if request.method == 'OPTIONS':
        return jsonify({'status': 'success'}), 200
        
    data = request.get_json()
    
    if not data or 'registration_number' not in data:
        return jsonify({
            'status': 'error',
            'message': 'Registration number is required'
        }), 400

    # Validate Indian registration format and extract state code
    reg = str(data.get('registration_number', '')).upper().replace(' ', '').replace('-', '')
    import re
    india_regex = re.compile(r'^([A-Z]{2})(\d{1,2})([A-Z]{1,3})(\d{1,4})$')
    m = india_regex.match(reg)
    if not m:
        return jsonify({'status': 'error', 'message': 'Invalid Indian registration format. Expected e.g., MH12AB1234'}), 400
    state_code = m.group(1)
    valid_states = {
        'AN','AP','AR','AS','BR','CH','CG','DD','DL','DN','GA','GJ','HP','HR','JH','JK','KA','KL','LA','LD','MH','ML','MN','MP','MZ','NL','OD','PB','PY','RJ','SK','TN','TR','TS','UK','UP','WB'
    }
    if state_code not in valid_states:
        return jsonify({'status': 'error', 'message': f'Unknown state code: {state_code}'}), 400
    
    # Mock vehicle data
    vehicle_data = {
        'registration_number': data['registration_number'],
        'state_code': state_code,
        'make': 'Toyota',
        'model': 'Corolla',
        'year': 2018,
        'color': 'Silver',
        'engine_size': 1.8,
        'fuel_type': 'Petrol',
        'owner_count': 2
    }
    
    # Generate random fraud probability and risk factors
    fraud_probability = random.uniform(0, 1)
    risk_factors = []
    
    if fraud_probability > 0.7:
        risk_factors = ["Multiple insurance claims in short period", "Vehicle previously reported stolen"]
    elif fraud_probability > 0.4:
        risk_factors = ["Recent ownership change", "High value vehicle"]
    
    return jsonify({
        'status': 'success',
        'result': {
            'vehicle': vehicle_data,
            'fraud_result': {
                'fraud_probability': fraud_probability,
                'risk_factors': risk_factors,
                'timestamp': datetime.now().isoformat()
            }
        },
        'scoring_id': f"score_{int(datetime.now().timestamp())}"
    })

@app.route('/api/v1/check-claim', methods=['POST', 'OPTIONS'])
def check_claim():
    """Simple endpoint to check a claim for fraud"""
    if request.method == 'OPTIONS':
        return jsonify({'status': 'success'}), 200
        
    data = request.get_json()
    
    if not data or 'registration_number' not in data:
        return jsonify({
            'status': 'error',
            'message': 'Registration number is required'
        }), 400
    
    # Mock vehicle data
    vehicle_data = {
        'registration_number': data['registration_number'],
        'make': 'Toyota',
        'model': 'Corolla',
        'year': 2018
    }
    
    # Generate random fraud probability and risk factors
    fraud_probability = random.uniform(0, 1)
    risk_factors = []
    
    if fraud_probability > 0.7:
        risk_factors = ["Claim reported unusually late", "Multiple claims on same vehicle", "High value claim amount"]
    elif fraud_probability > 0.4:
        risk_factors = ["Claim shortly after policy start", "Minimal documentation provided"]
    
    return jsonify({
        'status': 'success',
        'result': {
            'vehicle': vehicle_data,
            'claim': data.get('claim_data', {}),
            'fraud_result': {
                'fraud_probability': fraud_probability,
                'risk_factors': risk_factors,
                'timestamp': datetime.now().isoformat()
            }
        },
        'scoring_id': f"score_{int(datetime.now().timestamp())}"
    })

@app.route('/api/v1/recent-scores', methods=['GET'])
def recent_scores():
    """Return mock recent scores"""
    scores = []
    for i in range(5):
        prob = random.uniform(0, 1)
        reg = f"AB{random.randint(10, 99)} XYZ"
        scores.append({
            'id': f"score_{1000 + i}",
            'vehicle_registration': reg,
            'fraud_probability': prob,
            'timestamp': datetime.now().isoformat()
        })
    
    return jsonify({
        'status': 'success',
        'scores': scores
    })

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'vehicle-fraud-detection',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Starting simplified Vehicle Insurance Fraud Detection System")
    print("API server running at http://127.0.0.1:5000")
    print("Open frontend/index.html in your browser to access the UI")
    app.run(host='127.0.0.1', port=5000, debug=True)