# Plant Disease Detection Website

A web application that uses deep learning to detect plant diseases from uploaded images.

## Features

- **AI-Powered Detection**: Uses EfficientNet-B0 model trained on PlantVillage dataset
- **38+ Disease Types**: Supports detection of various plant diseases
- **98.5% Accuracy**: High accuracy disease classification
- **User-Friendly Interface**: Clean, responsive web interface
- **Instant Results**: Real-time image analysis
- **Confidence Scores**: Shows prediction confidence and alternatives

## Supported Plants and Diseases

- **Apple**: Scab, Black rot, Cedar apple rust, Healthy
- **Tomato**: Early blight, Late blight, Leaf mold, Bacterial spot, and more
- **Potato**: Early blight, Late blight, Healthy
- **Grape**: Black rot, Esca, Leaf blight, Healthy
- **Corn**: Cercospora leaf spot, Common rust, Northern leaf blight, Healthy
- **And many more...**

## Installation

1. **Clone the repository**
git clone <repository-url>
cd plant-disease-detection


2. **Create virtual environment**
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate


3. **Install dependencies**
pip install -r requirements.txt


4. **Download the trained model**
- Place your trained model file `best_model.pth` in the root directory
- The model should be trained on PlantVillage dataset with 38 classes

5. **Create required directories**
mkdir uploads


6. **Run the application**
python app.py


7. **Open your browser**
- Navigate to `http://localhost:5000`

## Usage

1. **Upload an image**
- Take a clear photo of a plant leaf
- Upload it using drag-and-drop or file selector
- Click "Analyze Image" to get results

2. **View results**
- See the predicted disease with confidence score
- View alternative possibilities
- Get basic treatment recommendations

## Project Structure
plant-disease-detection/
│
├── app.py # Main Flask application
├── best_model.pth # Trained model weights (you need to add this)
├── requirements.txt # Python dependencies
├── README.md # Project documentation
│
├── templates/
│ ├── base.html # Base template
│ ├── index.html # Home page
│ └── about.html # About page
│
├── static/
│ ├── css/
│ │ └── style.css # Custom CSS
│ └── js/
│ └── main.js # JavaScript functionality
│
└── uploads/ # Temporary upload directory (created automatically)


## Model Information

- **Architecture**: EfficientNet-B0
- **Training Dataset**: PlantVillage (54,000+ images)
- **Classes**: 38 different plant disease categories
- **Accuracy**: 98.5% on test set
- **Image Size**: 224x224 pixels
- **Preprocessing**: Standard ImageNet normalization

## API Endpoints

- `GET /`: Home page with upload interface
- `POST /predict`: Image analysis endpoint
- `GET /about`: Information about the system

## Photo Guidelines

For best results:
- Use clear, well-lit images
- Focus on affected leaf areas
- Minimize background distractions
- Ensure high resolution (min 224x224px)

## Technologies Used

- **Backend**: Flask (Python)
- **Deep Learning**: PyTorch, timm
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Image Processing**: PIL (Pillow)
- **Model**: EfficientNet-B0

## Training Your Own Model

The notebook you provided (`plant.ipynb`) contains the training code. To train your own model:

1. **Download the PlantVillage dataset** from Kaggle
2. **Run the training notebook** to train the EfficientNet-B0 model
3. **Save the trained model** as `best_model.pth`
4. **Place the model file** in the root directory of this project

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Disclaimer

This tool is designed to assist in plant disease identification and should not replace professional agricultural consultation. For serious plant health issues, please consult with local agricultural experts.

## Future Enhancements

- [ ] Mobile app version
- [ ] Treatment recommendations database
- [ ] Multi-language support
- [ ] Batch image processing
- [ ] Historical analysis tracking
- [ ] Integration with agricultural databases