import os
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS
try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing import image
    HAS_TF = True
except ImportError:
    HAS_TF = False
    print("TensorFlow not found. Running in MOCK mode.")

from utils.disease_info import CLASS_NAMES, get_disease_info

app = Flask(__name__)
CORS(app)

# Configuration
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model', 'model.h5')
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Load model once when app starts
model = None
if HAS_TF and os.path.exists(MODEL_PATH):
    print(f"Loading model from {MODEL_PATH}...")
    try:
        model = load_model(MODEL_PATH)
    except Exception as e:
        print(f"Error loading model: {e}")
        model = None

def preprocess_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  # Normalize to [0, 1]
    return img_array

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)
        
        try:
            if model is not None:
                # Real Prediction
                processed_img = preprocess_image(file_path)
                predictions = model.predict(processed_img)
                class_idx = np.argmax(predictions[0])
                confidence = float(predictions[0][class_idx])
                class_name = CLASS_NAMES[class_idx]
            else:
                # Mock Prediction for demonstration
                import random
                class_name = random.choice(CLASS_NAMES)
                confidence = random.uniform(0.85, 0.99)
                print(f"MOCK Prediction: {class_name}")
            
            info = get_disease_info(class_name)
            
            # Clean up upload
            os.remove(file_path)
            
            return jsonify({
                "disease": info['name'],
                "confidence": f"{confidence * 100:.2f}%",
                "treatment": info['treatment']
            })
            
        except Exception as e:
            if os.path.exists(file_path):
                os.remove(file_path)
            return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "model_loaded": model is not None})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
