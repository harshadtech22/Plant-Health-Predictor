from flask import Flask, render_template_string, request 
from tensorflow.keras.models import load_model 
from PIL import Image
import numpy as np
import os

# Disable TF logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
MODEL_PATH = 'model/new_plant_model.keras'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load model safely
model = load_model(MODEL_PATH)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Plant Health Predictor</title>
</head>
<body style="text-align:center; font-family:Arial;">
    <h1>🌿 Plant Health Predictor</h1>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="image" required>
        <br><br>
        <button type="submit">Predict</button>
    </form>

    {% if prediction %}
        <h2>Result: {{ prediction }}</h2>
    {% endif %}
</body>
</html>
'''

def preprocess_image(path):
    img = Image.open(path).resize((224, 224))
    img = np.array(img) / 255.0
    return np.expand_dims(img, axis=0)

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None

    if request.method == 'POST':
        file = request.files['image']
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        img = preprocess_image(filepath)
        result = model.predict(img)

        prediction = "Healthy" if result[0][0] > 0.5 else "Diseased"

    return render_template_string(HTML_TEMPLATE, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)