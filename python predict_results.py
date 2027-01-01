import tkinter as tk
from tkinter import filedialog, Label, Button
from PIL import Image, ImageTk
import tensorflow as tf
import numpy as np
from pathlib import Path

# Load the model
MODEL_PATH = Path('new_plant_model.keras')
model = tf.keras.models.load_model(MODEL_PATH)

# Note: Adjust these based on your training folder names (usually alphabetical)
class_names = ['Diseased', 'Healthy'] 

def predict_image(img_path: str) -> tuple[str, float]:
    """Prepares image and returns prediction and confidence score."""
    img = Image.open(img_path).resize((224, 224))
    img_array = np.array(img)
    img_array = np.expand_dims(img_array, axis=0)
    
    prediction = model.predict(img_array, verbose=0)
    idx = np.argmax(prediction)
    confidence = float(np.max(prediction) * 100)
    
    return class_names[idx], confidence

def upload_image():
    """Handles file selection and UI updates."""
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )
    
    if file_path:
        # Display the photo in the app
        img = Image.open(file_path)
        img.thumbnail((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        
        panel.config(image=img_tk, text="")
        panel.image = img_tk  # Keep a reference to prevent garbage collection
        
        # Get and show prediction
        result, score = predict_image(file_path)
        
        # Using Python 3.10 match-case for styling
        match result:
            case "Diseased":
                text_color = "red"
            case "Healthy":
                text_color = "green"
            case _:
                text_color = "black"

        result_label.config(
            text=f"AI Result: {result} ({score:.2f}%)", 
            fg=text_color
        )

# --- UI SETUP ---
root = tk.Tk()
root.title("Plant Disease Detector - Harshad Prasad")
root.geometry("500x600")

Label(root, text="Plant Disease Detection System", font=("Arial", 18, "bold")).pack(pady=10)

# Image Display Area
panel = Label(root, text="Upload a leaf photo to start", bg="lightgray", width=40, height=15)
panel.pack(pady=20)

# Results Display
result_label = Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=10)

# Upload Button
Button(root, text="Select Leaf Photo", command=upload_image, 
       font=("Arial", 12), bg="#007bff", fg="white", padx=10).pack(pady=20)

if __name__ == "__main__":
    root.mainloop()