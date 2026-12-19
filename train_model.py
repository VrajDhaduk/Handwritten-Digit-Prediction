import tensorflow as tf
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

print("===============================")
print("Handwritten Digit Prediction")
print("===============================")

# step-1: Load MNIST Dataset
print("\nLoading MNIST dataset...")


(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

print("Training images:", x_train.shape)
print("Testing images:", x_test.shape)

# step-2: Normalize Image Data

print("\n Normalizing image data...")

x_train = x_train.astype("float32") / 255.0
x_test - x_test.astype("float32") / 255.0


# step-3: Reshape Images

print("\nReshaping images...")

x_train = x_train.reshape(-1, 28, 28, 1)
x_test = x_test.reshape(-1, 28, 28, 1)


# step-4: Build CNN Model

print("\n Building CNN Model...")

model = keras.Sequential([

    #Input layer
    layers.Input(shape=(28,28,1)),

    #First Convolution layer
    layers.Conv2D(
        filters=32,
        kernel_size=(3,3),
        activation="relu"
    ),

    #First pooling layer
    layers.MaxPooling2D(pool_size=(2,2)),

    #second convolution layer
    layers.Conv2D(
        filters=64,
        kernel_size=(3,3),
        activation="relu"

    ),

    #secong pooling layer
    layers.MaxPooling2D(pool_size=(2,2)),

    #Convert 2D features into 1D
    layers.Flatten(),


    #Fully connected layer
    layers.Dense(
        units=128,
        activation="relu"
    ),


    # Reduce Overfitting
    layers.Dropout(0.3),

    #output layer for digit 0 to 9
    layers.Dense(
        units=10,
        activation="softmax"

    )
])


# step-5: Display Model Summary
print("\nModel Summary:")

model.summary()



# step-6: Compile Model

print("\nCompile Model...")

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]

)


# step-7: Train Model

print("\nStarting model training...")

history = model.fit(
    x_train,
    y_train,
    epochs=5,
    batch_size=128,
    validation_split=0.1,
    verbose=1
)



# step-8: Evaluate Model

print("\nEvaluating model on test data...")


test_loss, test_accuracy = model.evaluate(
    x_test, y_test,
    verbose=1
)



print("\n==============================")
print("model evaluation")
print("================================")

print("Test Loss:", round(test_loss, 4))
print("Test Accuracy:", round(test_accuracy *100, 2), "%")



# Step-9: Test One Sample Prediction

print("\nTesting one sample prediction...")
sample_image = x_test[0]
sample_image = np.expand_dims(sample_image, axis=0)
prediction = model.predict(sample_image, verbose=0)
predicted_digit = np.argmax(prediction)
actual_digit = y_test[0]
print("Actual Digit:", actual_digit)
print('Predicted Digit:', predicted_digit)


#step-10: Save Training Model

print("\nSaving trained model...")
model.save("model.keras")

print("\n==============================")
print(" MODEL TRAINED SUCCESSFULLY!")
(print("Model saved as model.keras"))
print("================================")
