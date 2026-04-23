DISEASE_DATA = {
    "Apple___Apple_scab": {
        "name": "Apple Scab",
        "treatment": "Apply fungicides like captan or sulfur. Remove and destroy fallen leaves in autumn."
    },
    "Apple___Black_rot": {
        "name": "Apple Black Rot",
        "treatment": "Prune out dead or diseased branches. Apply fungicides such as copper-based sprays."
    },
    "Apple___Cedar_apple_rust": {
        "name": "Cedar Apple Rust",
        "treatment": "Remove nearby cedar trees if possible. Apply fungicides during the spring when spores are released."
    },
    "Apple___healthy": {
        "name": "Healthy Apple Leaf",
        "treatment": "No treatment needed. Continue regular monitoring and care."
    },
    "Corn___Common_rust": {
        "name": "Corn Common Rust",
        "treatment": "Use resistant varieties. Apply fungicides if infection is severe early in the season."
    },
    "Corn___healthy": {
        "name": "Healthy Corn Leaf",
        "treatment": "No treatment needed. Ensure proper spacing and irrigation."
    },
    "Potato___Early_blight": {
        "name": "Potato Early Blight",
        "treatment": "Use fungicides containing chlorothalonil or mancozeb. Rotate crops annually."
    },
    "Potato___Late_blight": {
        "name": "Potato Late Blight",
        "treatment": "Apply fungicides immediately. Remove and destroy infected plants to prevent spread."
    },
    "Potato___healthy": {
        "name": "Healthy Potato Leaf",
        "treatment": "No treatment needed. Maintain good garden hygiene."
    },
    "Tomato___Bacterial_spot": {
        "name": "Tomato Bacterial Spot",
        "treatment": "Use copper-based bactericides. Avoid overhead watering and rotate crops."
    },
    "Tomato___Early_blight": {
        "name": "Tomato Early Blight",
        "treatment": "Remove lower leaves. Apply fungicides like copper or chlorothalonil."
    },
    "Tomato___Late_blight": {
        "name": "Tomato Late Blight",
        "treatment": "Ensure good air circulation. Apply fungicides and remove infected debris."
    },
    "Tomato___Leaf_Mold": {
        "name": "Tomato Leaf Mold",
        "treatment": "Increase ventilation. Reduce humidity and use resistant varieties."
    },
    "Tomato___Septoria_leaf_spot": {
        "name": "Tomato Septoria Leaf Spot",
        "treatment": "Remove infected leaves. Apply fungicides and avoid working with wet plants."
    },
    "Tomato___Spider_mites_Two-spotted_spider_mite": {
        "name": "Tomato Spider Mites",
        "treatment": "Use insecticidal soap or neem oil. Increase humidity around plants."
    },
    "Tomato___Target_Spot": {
        "name": "Tomato Target Spot",
        "treatment": "Apply fungicides and ensure proper spacing for airflow."
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "name": "Tomato Yellow Leaf Curl Virus",
        "treatment": "Control whitefly populations using yellow sticky traps or insecticides."
    },
    "Tomato___Tomato_mosaic_virus": {
        "name": "Tomato Mosaic Virus",
        "treatment": "Remove and destroy infected plants. Wash hands and tools frequently."
    },
    "Tomato___healthy": {
        "name": "Healthy Tomato Leaf",
        "treatment": "No treatment needed. Keep the plant well-fed and watered."
    }
}

CLASS_NAMES = list(DISEASE_DATA.keys())

def get_disease_info(class_name):
    return DISEASE_DATA.get(class_name, {
        "name": "Unknown Disease",
        "treatment": "Consult an agricultural expert for accurate diagnosis."
    })
