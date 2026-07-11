import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify, g
from werkzeug.security import generate_password_hash, check_password_hash
import torch
import torchvision
from ultralytics import YOLO
import torch.nn as nn
from torchvision import transforms
from PIL import Image
from torchvision.models.detection import fasterrcnn_resnet50_fpn
import timm
from werkzeug.utils import secure_filename
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



app = Flask(__name__)
app.secret_key = "your_secret_key_here"
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

# Allowed image types
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

# --- User Database Setup (SQLite) ---
DATABASE = "users.db"

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

def init_db():
    with app.app_context():
        db = get_db()
        c = db.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        """)
        db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

# # --- ML Model Setup ---
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
def load_model():
    model = YOLO('best.pt')
    model.eval()
    return model


leaf_detection_model = load_model()
class_names = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust',
    'Apple___healthy', 'Blueberry___healthy', 'Cherry___Powdery_mildew',
    'Cherry___healthy', 'Corn___Cercospora_leaf_spot', 'Corn___Common_rust',
    'Corn___Northern_Leaf_Blight', 'Corn___healthy', 'Grape___Black_rot',
    'Grape___Esca', 'Grape___Leaf_blight', 'Grape___healthy',
    'Orange___Haunglongbing', 'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper_bell___Bacterial_spot', 'Pepper_bell___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot',
    'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites',
    'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]
 # Your class names here—not shown for brevity

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_transforms():
    return transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

preprocess_detection = transforms.Compose([
    transforms.ToTensor()
])

# def is_leaf_present(pil_img, model, threshold=0.5):
#     img_tensor = preprocess_detection(pil_img).to(device)
#     outputs = model([img_tensor])[0]
#     scores = outputs['scores'].detach().cpu().numpy()
#     labels = outputs['labels'].detach().cpu().numpy()
#     for score, label in zip(scores, labels):
#         if label == 1 and score >= threshold:
#             return True
#     return False

def is_leaf_present(pil_img, model, threshold=0.5):
    # Run YOLOv8 prediction
    results = model.predict(pil_img, verbose=False)

    if len(results) == 0 or len(results[0].boxes) == 0:
        return False

    for box in results[0].boxes:
        conf = float(box.conf[0])
        cls = int(box.cls[0])
        if conf >= threshold:
            # Assuming class 0 = "leaf" in your YOLO model
            return True

    return False


def load_model():
    model = timm.create_model('efficientnet_b0', pretrained=False, num_classes=len(class_names))
    try:
        model.load_state_dict(torch.load('best_model.pth', map_location=device))
        print("Model loaded successfully!")
    except FileNotFoundError:
        print("Warning: Model file 'best_model.pth' not found. Using pretrained weights.")
        model = timm.create_model('efficientnet_b0', pretrained=True, num_classes=len(class_names))
    model.to(device)
    model.eval()
    return model

model = load_model()
transform = get_transforms()

def predict_disease(image_path):
    try:
        image = Image.open(image_path).convert('RGB')
        image_tensor = transform(image).unsqueeze(0).to(device)
        with torch.no_grad():
            outputs = model(image_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probabilities, 1)
        predicted_class = class_names[predicted.item()]
        confidence_score = confidence.item() * 100
        top_3_prob, top_3_indices = torch.topk(probabilities, 3)
        top_3_predictions = []
        for i in range(3):
            class_name = class_names[top_3_indices[0][i].item()]
            prob = top_3_prob[0][i].item() * 100
            top_3_predictions.append({
                'class': class_name, 'confidence': prob
            })
        return {
            'success': True,
            'predicted_class': predicted_class,
            'confidence': confidence_score,
            'top_3': top_3_predictions
        }
    except Exception as e:
        return {'success': False, 'error': str(e)}

# --- Routes ---

@app.route('/')
def landing():
    if 'user_id' in session:
        return redirect(url_for("app_home"))
    return render_template('landing.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('app_home'))
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        c = db.cursor()
        c.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        user = c.fetchone()
        if user and check_password_hash(user[1], password):
            session['user_id'] = user[0]
            session['username'] = username
            return redirect(url_for('app_home'))
        else:
            flash('Invalid username or password.')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if 'user_id' in session:
        return redirect(url_for('app_home'))
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm = request.form['confirm']
        if not username or not password or not confirm:
            flash('All fields required.')
        elif password != confirm:
            flash('Passwords do not match.')
        else:
            db = get_db()
            c = db.cursor()
            try:
                c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                          (username, generate_password_hash(password)))
                db.commit()
                flash('Registration successful! Please log in.')
                return redirect(url_for('login'))
            except sqlite3.IntegrityError:
                flash('Username already taken.')
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    flash("You are logged out.")
    return redirect(url_for('landing'))

@app.route('/app', methods=['GET'])
def app_home():
    if 'user_id' not in session:
        return redirect(url_for("login"))
    return render_template('index.html')

advice_cache = {}

def get_disease_advice(disease_name,language='en'):
    # Cache to avoid repeated API calls
    cache_key = f"{disease_name}_{language}"
    if disease_name in advice_cache:
        return advice_cache[cache_key]
    lang_prompt_map = {
        'en': '',
        'hi': 'Answer in Hindi.',
        'kn': 'Answer in Kannada.',
        'ta': 'Answer in Tamil.',
        'te': 'Answer in Telugu.',
        'ml': 'Answer in Malayalam.'
    }
    translation_instruction = lang_prompt_map.get(language, '')

    prompt = f"""
    You are an agricultural expert. Give clear, reliable advice for the plant disease '{disease_name}'.
    Format it as:
    **Description:** (1-2 lines)
    **Precautions:** (3 short bullet points)
    **Treatments:** (3 short bullet points)

    {translation_instruction}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or "gpt-5" if you prefer
            messages=[
                {"role": "system", "content": "You are a plant pathologist providing expert farming advice."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
        )
        advice = response.choices[0].message.content.strip()
        advice_cache[cache_key] = advice
        return advice
    except Exception as e:
        return f"Error fetching advice: {e}"

def get_shopping_link(disease_name):
    # Convert model label like "Tomato___Late_blight" → "Tomato Late blight treatment pesticide"
    cleaned = disease_name.replace("___", " ").replace("_", " ")
    base_url = "https://www.google.com/search?tbm=shop&q="
    query = f"{cleaned} treatment pesticide"
    return base_url + query.replace(" ", "+")


@app.route('/predict', methods=['POST'])
def predict():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authorized'}), 401
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    language = request.form.get('language', 'en')
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        # Open the image for leaf detection, before you save/overwrite or delete
        pil_img = Image.open(filepath).convert('RGB')
        if not is_leaf_present(pil_img, leaf_detection_model):
            os.remove(filepath)
            return jsonify({
                'success': False,
                'error': 'Uploaded image does not appear to contain a leaf. Please upload a clear plant leaf image.'
            })
# else, proceed to disease prediction

        result = predict_disease(filepath)
        os.remove(filepath)
        if result["success"]:
            advice = get_disease_advice(result["predicted_class"],language)
            result["advice"] = advice
            result["shopping_link"] = get_shopping_link(result["predicted_class"])
        return jsonify(result)
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/about')
def about():
    return render_template('about.html')

# --- Init DB (run once at startup) ---
if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    init_db()
    app.run(debug=True)
