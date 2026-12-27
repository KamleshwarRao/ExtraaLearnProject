import os
import joblib
import pandas as pd
from flask import Flask, request, jsonify

app = Flask(__name__)
MODEL_PATH = 'final_rf_model.pkl'

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None

@app.route('/health', methods=['GET'])
def health_check():
    if model is None:
        return jsonify({'status': 'unhealthy', 'message': 'Model file not found.'}), 500
    return jsonify({'status': 'healthy', 'message': 'API is running and model is loaded.'}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded.'}), 500
    try:
        json_data = request.get_json(force=True)
        if isinstance(json_data, dict):
            df_input = pd.DataFrame([json_data])
        elif isinstance(json_data, list):
            df_input = pd.DataFrame(json_data)
        else:
            return jsonify({'error': 'Invalid format.'}), 400
        predictions = model.predict(df_input)
        probabilities = model.predict_proba(df_input)[:, 1]
        results = []
        for pred, prob in zip(predictions, probabilities):
            results.append({
                'prediction': int(pred),
                'probability': float(prob),
                'status_label': 'Converted' if pred == 1 else 'Not Converted'
            })
        return jsonify({'results': results}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
