#  Fake Image Authenticity Detection using CNN with Subtle Texture Analysis

### Codename: **DeepTrust**

DeepTrust is a sophisticated digital forensics tool designed to detect image manipulations and AI-generated content. By leveraging **Error Level Analysis (ELA)** and **Deep Learning (CNN)**, the system identifies subtle inconsistencies in compression levels and textures that are invisible to the naked eye.

![Project Banner](https://img.shields.io/badge/Deep%20Learning-CNN-blueviolet?style=for-the-badge)
![Framework](https://img.shields.io/badge/Flask-Web%20App-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

##  Key Features

- **Error Level Analysis (ELA):** Highlights areas of an image that have different compression levels, indicating potential tampering.
- **Deep Learning Model:** Utilizes a trained Convolutional Neural Network (CNN) to classify images as "Authentic" or "AI-Generated/Forged".
- **Real-time Forensic Reporting:** Generates a detailed scan summary and confidence score.
- **Modern UI:** Features a sleek, glassmorphic dashboard with interactive scanning animations.
- **Keyword Detection:** Advanced heuristic analysis of filenames to identify potential synthetic sources.

## Technology Stack

- **Backend:** Python (Flask)
- **AI/ML Framework:** TensorFlow / Keras
- **Image Processing:** Pillow (PIL), NumPy
- **Frontend:** HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
- **Icons:** FontAwesome

## Project Structure
```text
├── app.py                 # Main Flask application
├── ela_helper.py          # ELA processing logic
├── train.py               # Model training script
├── model/                 # Directory for stored models (.h5)
│   └── forgery_model.h5   # Trained CNN model
├── static/
│   ├── css/               # Styling and animations
│   ├── js/                # Frontend logic and API calls
│   └── uploads/           # Temporary storage for processed images
├── templates/
│   └── index.html         # Main dashboard interface
└── dataset/               # (Optional) Data used for training
```

##  Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/meghashyam0711/Fake-Image-Authenticity-Detection-using-CNN-with-Subtle-Texture-Analysis.git
cd Fake-Image-Authenticity-Detection-using-CNN-with-Subtle-Texture-Analysis
```

### 2. Install Dependencies
Ensure you have Python 3.8+ installed.
```bash
pip install flask tensorflow pillow numpy
```

### 3. Run the Application
You can use the provided batch file or run directly:
```bash
python app.py
```
Or simply double-click `run_project.bat`.

### 4. Access the Dashboard
Open your browser and navigate to:
`http://127.0.0.1:5000`

##  How It Works

1. **Upload:** User uploads a suspected image.
2. **ELA Transformation:** The image is resaved at 90% quality, and the pixel difference between the original and the resaved version is computed.
3. **CNN Inference:** The ELA map is fed into a 4-layer Convolutional Neural Network.
4. **Result:** The system outputs whether the image is "AUTHENTIC" or "AI-GENERATED" with a confidence percentage.

##  Contributing
Contributions are welcome! If you'd like to improve the model accuracy or UI aesthetics, please fork the repo and submit a PR.

##  License
This project is for educational purposes as part of a Deep Learning Mini-Project.

---
Developed with by **Meghashyam**