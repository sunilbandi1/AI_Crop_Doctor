# 🌱 AI Crop Doctor

An AI-powered web application for **plant leaf detection, crop disease classification, and AI-generated agricultural guidance**.

AI Crop Doctor combines **YOLO-based leaf detection**, **EfficientNet-B0 disease classification**, and **OpenAI-powered agricultural advice** in a Flask web application.

> ⚠️ **Disclaimer:** AI Crop Doctor is intended as a decision-support and educational tool. It should not replace professional agricultural, agronomic, or plant-pathology advice.

---

## ✨ Features

* 🔍 **Leaf Detection** using a YOLO model
* 🧠 **Plant Disease Classification** using EfficientNet-B0
* 🌿 **38 Plant Disease Classes**
* 📊 **Confidence Scores and Top-3 Predictions**
* 🤖 **AI-Generated Agricultural Advice** using OpenAI GPT-4o-mini
* 🌐 **Multilingual Support**
* 🔐 **User Authentication** using SQLite and password hashing
* 📷 **Image Upload** with file validation
* 🛒 **Treatment/Product Search** based on predicted disease
* ⚡ **CPU/GPU Inference** using PyTorch
* 📱 **Responsive Web Interface**

---

# 🏗️ System Architecture

```text
                         ┌─────────────────────┐
                         │        User         │
                         │   Web Browser       │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │    Flask Web App    │
                         │ HTML/CSS/JavaScript │
                         └──────────┬──────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
                    ▼               ▼               ▼
             Authentication    Image Upload      UI Pages
                    │               │
                    ▼               ▼
                 SQLite       YOLO Leaf Detection
                                    │
                             Leaf Detected?
                               /        \
                             No          Yes
                             │             │
                             ▼             ▼
                          Reject      EfficientNet-B0
                                       Classifier
                                            │
                                            ▼
                                   Top Prediction
                                   + Top-3 Results
                                            │
                                            ▼
                                    OpenAI GPT-4o-mini
                                            │
                                            ▼
                               ┌────────────────────┐
                               │ Description        │
                               │ Precautions        │
                               │ Treatments         │
                               └─────────┬──────────┘
                                         │
                                         ▼
                                  Result to User
```

---

# 🔄 Prediction Workflow

```text
User uploads image
        ↓
File validation
        ↓
YOLO leaf detection
        ↓
Is a leaf detected?
    ┌───┴───┐
   NO      YES
    ↓        ↓
 Reject   Resize 224×224
             ↓
      ImageNet normalization
             ↓
       EfficientNet-B0
             ↓
       Disease prediction
             ↓
      Top-3 predictions
             ↓
     OpenAI GPT-4o-mini
             ↓
 Description + Precautions
       + Treatments
             ↓
       Display results
```

### Workflow explanation

1. User logs into the application.
2. User uploads a plant image.
3. The backend validates the image type and size.
4. YOLO checks whether the image contains a detectable leaf.
5. If no leaf is detected, the image is rejected.
6. If a leaf is detected, the image is processed for classification.
7. EfficientNet-B0 predicts one of the supported disease classes.
8. The application calculates the prediction confidence.
9. The Top-3 predictions are returned.
10. The predicted disease is sent to OpenAI.
11. OpenAI generates:

* Disease description
* Precautions
* Treatment suggestions

12. Advice can be generated in the selected language.
13. The result is displayed to the user.

---

# 🧠 Machine Learning Models

## 1. YOLO Leaf Detection

The application uses an Ultralytics YOLO model stored as:

```text
best.pt
```

Its purpose is to verify that the uploaded image contains a detectable plant leaf before running disease classification.

### Configuration

* Model: YOLO
* Model file: `best.pt`
* Confidence threshold: `0.5`
* Purpose: Leaf detection / input validation

---

## 2. EfficientNet-B0 Disease Classification

The disease classifier uses **EfficientNet-B0** through the `timm` library.

Model weights:

```text
best_model.pth
```

### Configuration

* Architecture: EfficientNet-B0
* Framework: PyTorch
* Library: timm
* Classes: 38
* Input size: `224 × 224`
* Normalization: ImageNet mean/std
* Output: Disease class + confidence
* Additional output: Top-3 predictions

The trained model file is already included in the repository.

---

# 🌾 Supported Crops & Diseases

The current classifier contains **38 classes**.

| Crop            | Diseases / Conditions                                                                                                                                            |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 🍎 Apple        | Apple Scab, Black Rot, Cedar Apple Rust, Healthy                                                                                                                 |
| 🫐 Blueberry    | Healthy                                                                                                                                                          |
| 🍒 Cherry       | Powdery Mildew, Healthy                                                                                                                                          |
| 🌽 Corn         | Cercospora Leaf Spot, Common Rust, Northern Leaf Blight, Healthy                                                                                                 |
| 🍇 Grape        | Black Rot, Esca, Leaf Blight, Healthy                                                                                                                            |
| 🍊 Orange       | Haunglongbing                                                                                                                                                    |
| 🍑 Peach        | Bacterial Spot, Healthy                                                                                                                                          |
| 🌶️ Pepper Bell | Bacterial Spot, Healthy                                                                                                                                          |
| 🥔 Potato       | Early Blight, Late Blight, Healthy                                                                                                                               |
| Raspberry       | Healthy                                                                                                                                                          |
| Soybean         | Healthy                                                                                                                                                          |
| Squash          | Powdery Mildew                                                                                                                                                   |
| 🍓 Strawberry   | Leaf Scorch, Healthy                                                                                                                                             |
| 🍅 Tomato       | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Tomato Yellow Leaf Curl Virus, Tomato Mosaic Virus, Healthy |

---

# 🤖 AI-Powered Disease Advice

After disease classification, the predicted disease is passed to **OpenAI GPT-4o-mini**.

The AI generates:

### Description

A short explanation of the detected disease.

### Precautions

Practical steps that can help prevent the disease from spreading.

### Treatments

Suggested treatment approaches.

The application is designed to provide concise, farmer-friendly guidance.

---

# 🌐 Multilingual Support

AI Crop Doctor supports agricultural advice in:

* 🇬🇧 English
* 🇮🇳 Hindi
* 🇮🇳 Kannada
* 🇮🇳 Tamil
* 🇮🇳 Telugu
* 🇮🇳 Malayalam

This allows users to receive disease information in multiple regional languages.

> AI-generated agricultural advice should be verified with local agricultural experts before applying pesticides or other treatments.

---

# 🔐 Authentication System

The application includes user authentication using **Flask sessions and SQLite**.

```text
Signup
   ↓
Password Hashing
   ↓
SQLite Database
   ↓
Login
   ↓
Flask Session
   ↓
Protected Application
   ↓
Disease Prediction
```

Passwords are hashed using Werkzeug instead of being stored as plaintext.

---

# 🛠️ Technology Stack

| Category             | Technology                |
| -------------------- | ------------------------- |
| Programming Language | Python                    |
| Backend              | Flask                     |
| Deep Learning        | PyTorch                   |
| Computer Vision      | Ultralytics YOLO          |
| Image Classification | EfficientNet-B0           |
| Model Library        | timm                      |
| Image Processing     | Pillow                    |
| Numerical Computing  | NumPy                     |
| Generative AI        | OpenAI API                |
| Database             | SQLite                    |
| Authentication       | Flask Sessions + Werkzeug |
| Frontend             | HTML5, CSS3, JavaScript   |
| Configuration        | python-dotenv             |

---

# 📁 Project Structure

```text
AI_Crop_Doctor/
│
├── app.py                  # Main Flask application
├── database.py             # Database-related functionality
│
├── best.pt                 # YOLO leaf detection model
├── best_model.pth          # EfficientNet-B0 classification model
│
├── requirements.txt        # Python dependencies
├── explanations.docx       # Project documentation
├── .gitignore
├── README.md
│
├── templates/
│   ├── landing.html        # Landing page
│   ├── login.html          # Login page
│   ├── signup.html         # Registration page
│   ├── index.html          # Main application
│   └── about.html          # About page
│
└── static/
    ├── css/                # Stylesheets
    └── js/                 # JavaScript
```

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone https://github.com/sunilbandi1/AI_Crop_Doctor.git
cd AI_Crop_Doctor
```

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

The application also imports the following packages:

```bash
pip install ultralytics openai python-dotenv
```

> **Note:** These packages should ideally be added to `requirements.txt` so that a fresh installation is fully reproducible.

---

# 🔑 Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

### Important

Never upload your API key to GitHub.

Make sure `.env` is included in `.gitignore`.

---

# ▶️ Running the Application

Run:

```bash
python app.py
```

The application will start on:

```text
http://127.0.0.1:5000
```

Open the URL in your browser.

---

# 📷 Image Guidelines

For better prediction results:

* Use a clear plant leaf image.
* Make sure the leaf is visible.
* Use good lighting.
* Avoid blurry images.
* Avoid heavily obstructed leaves.
* Keep the affected region visible.
* Use supported image formats.

### Supported formats

```text
PNG
JPG
JPEG
GIF
```

### Maximum upload size

```text
16 MB
```

---

# 🔌 API Routes

| Method   | Route      | Description                     |
| -------- | ---------- | ------------------------------- |
| GET      | `/`        | Landing page                    |
| GET/POST | `/login`   | User login                      |
| GET/POST | `/signup`  | User registration               |
| GET      | `/logout`  | Logout                          |
| GET      | `/app`     | Protected application interface |
| POST     | `/predict` | Image prediction and AI advice  |
| GET      | `/about`   | About page                      |

---

# 📊 Prediction Output

For a valid plant image, the application provides:

* 🌿 Predicted disease
* 📈 Confidence score
* 🥇 Top-3 predictions
* 📝 Disease description
* ⚠️ Precautions
* 💊 Treatment suggestions
* 🛒 Treatment/product search link

If the uploaded image does not contain a detectable leaf, the application rejects it before disease classification.

---

# ⚙️ Important Technical Details

### Image preprocessing

Images are:

```text
Resize → 224 × 224
       ↓
Convert to Tensor
       ↓
ImageNet Normalization
```

Normalization values:

```text
Mean = [0.485, 0.456, 0.406]
Std  = [0.229, 0.224, 0.225]
```

### Hardware

The application automatically uses:

```text
CUDA GPU → when available
CPU      → otherwise
```

### Temporary uploads

Uploaded images are processed temporarily and removed after prediction.

---

#  Security Recommendations

Before deploying publicly, the following improvements are recommended:

* Move Flask's secret key to an environment variable.
* Never expose the OpenAI API key.
* Add `.env` to `.gitignore`.
* Use HTTPS in production.
* Use a production WSGI server instead of Flask's development server.
* Add CSRF protection.
* Add rate limiting to prediction endpoints.
* Strengthen uploaded-file validation.
* Consider a production database for multi-user deployments.

Example production environment variables:

```env
SECRET_KEY=your_random_secret_key
OPENAI_API_KEY=your_openai_api_key
```

---

#  Model Evaluation

The repository currently contains the trained model files, but the application code does not provide a reproducible evaluation script for independently verifying a classification accuracy figure.

Therefore, accuracy should only be reported after evaluating the model on a clearly defined test dataset.

Recommended future evaluation metrics:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion matrix
* Per-class performance
* Top-3 accuracy

---

# 🔮 Future Enhancements

* [ ] Add reproducible model evaluation scripts
* [ ] Add prediction history
* [ ] Add batch image processing
* [ ] Add Grad-CAM/model explainability
* [ ] Add verified agricultural treatment database
* [ ] Add confidence-based warnings
* [ ] Add farmer-friendly regional language UI
* [ ] Add voice input/output
* [ ] Add mobile/PWA version
* [ ] Add automated tests
* [ ] Add deployment configuration
* [ ] Improve disease information pages
* [ ] Add agricultural expert verification workflow

---

# Contributing

Contributions are welcome!

### Steps

1. Fork the repository.
2. Create a new branch:

```bash
git checkout -b feature/your-feature
```

3. Make your changes.
4. Test the application.
5. Commit your changes:

```bash
git add .
git commit -m "Add your feature"
```

6. Push your branch:

```bash
git push origin feature/your-feature
```

7. Open a Pull Request.

---

# ⚠️ Disclaimer

AI Crop Doctor provides automated predictions and AI-generated agricultural guidance.

Predictions may be incorrect, and treatment recommendations should be independently verified before use.

For serious crop-health problems, consult a qualified agricultural professional or local agricultural extension service.

---

<div align="center">

###  AI Crop Doctor

**Computer Vision + Deep Learning + Generative AI for Plant Disease Assistance**

</div>
