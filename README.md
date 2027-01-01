🌿 Plant Health Predictor (Plant Disease Detection System)

A deep learning-based application that detects whether a plant leaf is Healthy or Diseased using a trained TensorFlow/Keras model (new_plant_model.keras). This project includes both a Flask Web Application and a Tkinter Desktop GUI.

📂 Dataset

The dataset used to train and evaluate this model is hosted separately on Google Drive.

Google Drive Dataset Link: Download Dataset Here (Replace this with your actual Google Drive share link)

✨ Features

Web Interface (Flask): Upload leaf images through a clean browser interface and get instant predictions.

Desktop Application (Tkinter): A standalone GUI app with image preview, color-coded results, and confidence scores.

Deep Learning Powered: Uses a custom Keras model (new_plant_model.keras) for fast image classification.

🛠️ Prerequisites

Python 3.10 or higher (Required for the match-case syntax used in the Tkinter app).

A trained model file named new_plant_model.keras placed in the project root (or update MODEL_PATH in the scripts).

💻 How to Run Locally

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME


2. Install Dependencies

Install all required packages using the requirements.txt file:

pip install -r requirements.txt


(Note for Linux users: If Tkinter is not installed, run sudo apt-get install python3-tk)

3. Run the Flask Web App

python app.py


Open your browser and go to: http://127.0.0.1:5000

4. Run the Desktop GUI App (Tkinter)

python gui.py


(Replace gui.py with the actual filename of your Tkinter script.)

☁️ How to Run on Google Colab

Since Google Colab runs in the cloud, you can easily run the Flask Web App using a tunnel (like ngrok or localtunnel) to view it in your browser. (Note: The Tkinter desktop GUI is only for local machines and cannot run in Colab).

Step 1: Open a New Colab Notebook & Mount Google Drive

Mount your Google Drive to access your dataset and your saved new_plant_model.keras file:

from google.colab import drive
drive.mount('/content/drive')


Step 2: Clone Your Repository & Install Requirements

Run these commands in a Colab code cell:

!git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
%cd YOUR_REPO_NAME
!pip install -r requirements.txt


Step 3: Copy Your Model from Google Drive

Copy your model into the project folder (adjust the Drive path to where you saved it):

!cp "/content/drive/MyDrive/path/to/new_plant_model.keras" .


Step 4: Run the Flask App with a Public URL

Install pyngrok (or use localtunnel) to expose the Flask server to the web:

!pip install pyngrok


Then run your Flask app in the background and open a tunnel:

from pyngrok import ngrok

# Set your ngrok authtoken (get a free one at https://dashboard.ngrok.com/)
ngrok.set_auth_token("YOUR_NGROK_AUTH_TOKEN")

# Open a tunnel to port 5000
public_url = ngrok.connect(5000)
print("🌿 Your Plant Health Predictor is live at:", public_url)

# Start the Flask app
!python app.py


Click the generated public URL to open and test your web app!

📁 Project Structure

├── app.py                  # Flask web application
├── gui.py                  # Tkinter desktop application
├── new_plant_model.keras   # Trained TensorFlow/Keras model
├── requirements.txt        # Python dependencies
├── uploads/                # Folder for uploaded leaf images
└── README.md               # Project documentation


👨‍💻 Author

Harshad Prasad
