# Handwritten Digit Prediction

## Project Overview
Handwritten Digit Prediction is a Machine Learning project that recognizes handwritten digits from 0 to 9 using a Convolutional Neural Network (CNN).

Users can draw a digit on a web-based canvas, and the application predicts the digit with a confidence percentage.

## Technologies Used
- Python
- TensorFlow and Keras
- CNN (Convolutional Neural Network)
- Flask
- HTML
- CSS
- JavaScript
- NumPy
- Pillow

## Features
- Draw handwritten digits using a mouse or touch screen.
- Clear the drawing canvas.
- Predict handwritten digits from 0 to 9.
- Display prediction confidence.
- Simple and user-friendly interface.

## Project Structure
```text
Handwritten_Digit_Prediction/
├── app.py
├── train_model.py
├── model.keras
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/VrajDhaduk/Handwritten-Digit-Prediction.git
```

2. Open the project folder:
```bash
cd Handwritten-Digit-Prediction
```

3. Create a virtual environment:
```bash
python -m venv env
```

4. Activate the environment on macOS:
```bash
source env/bin/activate
```

5. Install dependencies:
```bash
pip install -r requirements.txt
```

6. Run the Flask application:
```bash
python app.py
```

7. Open your browser:
```text
http://127.0.0.1:5001/
```

## Machine Learning Model
The project uses a CNN trained on the MNIST handwritten digit dataset.

The model classifies input images into 10 categories (0–9).

## Future Improvements
- Recognize multiple-digit numbers.
- Improve prediction accuracy.
- Deploy the application online.

## Author
Vraj Dhaduk
