from flask import Flask, render_template, request, jsonify
from tensorflow import keras
from PIL import Image
import numpy as np
import base64
import io
import os


app = Flask(__name__)


#Load THE TRAINED CNN model

model_path = os.path.join(os.path.dirname(__file__), "model.keras")
model = keras.models.load_model(model_path)


print("Handwritten Digit Prediction Model Loaded!")


#Home page

@app.route("/")
def home():
    return render_template("index.html")



#Process the drawn image
def preprocess_image(image_data):


    # Remove the image format information
    image_data = image_data.split(",", 1)[1]


    #Convert Base64 data into image bytes
    image_bytes = base64.b64decode(image_data)


    # Open image and convert it into grayscale
    image = Image.open(io.BytesIO(image_bytes)).convert("L")

    # Find the drawn digit
    bbox = image.getbbox()

    if bbox is None:
        raise ValueError("Please draw a digit first.")


    # Crop the empty space around the digit
    image = image.crop(bbox)

    # Resize the digit
    image.thumbnail((20,20))

    #create a black 28x28 image
    new_image = Image.new("L",(28,28), 0)

    # Place the digit in the center
    x = (28 - image.width) // 2
    y = (28 - image.height) // 2
    new_image.paste(image, (x,y))


    #convert image into NumPy array
    image_array = np.array(new_image)

    #Normalize pixel values between 0 and 1
    image_array = image_array.astype("float32") /255.0


    #Reshaoe image for CNN model
    image_array = image_array.reshape(1, 28, 28, 1)

    return image_array


#Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if not data or "image" not in data:
            return jsonify({"error" : "No image received"}), 400

        processed_image = preprocess_image(data["image"])
        predictions = model.predict(processed_image, verbose=0)[0]
        predicted_digit = int(np.argmax(predictions))
        confidence = float(predictions[predicted_digit] * 100)

        return jsonify({
            "digit": predicted_digit,
            "confidence": round(confidence, 2)
        })

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except Exception as error:
        print("Prediction Error:", error)
        return jsonify({"error": "Something went wrong during prediction."}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5001)