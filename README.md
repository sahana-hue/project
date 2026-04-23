# Leaf Disease Detection App

A full-stack AI application to detect plant leaf diseases from images using TensorFlow and React.

## 🚀 Quick Start (Docker)

The easiest way to run the entire application is using Docker Compose:

```bash
docker-compose up --build
```

- **Frontend**: http://localhost
- **Backend**: http://localhost:5000

## 🛠️ Local Setup

### Backend (Flask)
1. Navigate to `backend/`
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Generate the model (placeholder or train):
   ```bash
   python train_model.py
   ```
5. Run the API:
   ```bash
   python app.py
   ```

### Frontend (React)
1. Navigate to `frontend/`
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

## 🧠 Model Information
The app uses **MobileNetV2** for transfer learning. The `train_model.py` script includes the architecture and logic to train on the PlantVillage dataset. For demonstration, it generates a saved model with ImageNet weights.

## 📁 Project Structure
- `backend/`: Flask API, ML model, and utils.
- `frontend/`: React components and premium styling.
- `docker-compose.yml`: Multi-container orchestration.