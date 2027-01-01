import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

from flask import Flask, render_template_string, request
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
from pathlib import Path

# Initialize Flask app
app = Flask(__name__)
UPLOAD_FOLDER = Path('uploads')
UPLOAD_FOLDER.mkdir(exist_ok=True)

# Load your trained model (Update this path if necessary)
MODEL_PATH = Path("new_plant_model.keras") 
model = load_model(MODEL_PATH)

# HTML template as a string
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Plant Health Predictor</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; padding: 50px; }
        h1 { color: #2E8B57; }
        input[type=file] { margin: 20px; }
        button { padding: 10px 20px; font-size: 16px; cursor: pointer; }
        .result { margin-top: 30px; font-size: 20px; color: #333; }
        .healthy { color: green; }
        .diseased { color: red; }
    </style>
</head>
<body>
    <h1>🌿 Plant Health Predictor</h1>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="image" accept="image/*" required>
        <br>
        <button type="submit">Predict</button>
    </form>
    {% if prediction %}
        <div class="result">
            Prediction: <strong class="{{ prediction|lower }}">{{ prediction }}</strong>
        </div>
    {% endif %}
</body>
</html>
'''

def preprocess_image(image_path: Path) -> np.ndarray:
    """Loads and prepares the image for the model."""
    # Note: Rescaling is now handled inside the model layers, 
    # so we only need to resize and expand dimensions here.
    img = Image.open(image_path).resize((224, 224))
    img_array = np.array(img)
    return np.expand_dims(img_array, axis=0)

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        file = request.files.get('image')
        if file and file.filename:
            filepath = UPLOAD_FOLDER / file.filename
            file.save(filepath)
            
            img = preprocess_image(filepath)
            result = model.predict(img)
            
            # Assuming output is softmax [Prob_Diseased, Prob_Healthy]
            # Adjust index based on how your classes sorted alphabetically during training
            prediction = 'Healthy' if result[0][1] > result[0][0] else 'Diseased'
            
    return render_template_string(HTML_TEMPLATE, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)