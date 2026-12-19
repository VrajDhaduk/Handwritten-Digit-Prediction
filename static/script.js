// Get the canvas element from HTML
const canvas = document.getElementById("canvas");

// Get the 2D drawing context
const ctx = canvas.getContext("2d");

// Get buttons from HTML
const clearBtn = document.getElementById("clearBtn");
const predictBtn = document.getElementById("predictBtn");

// Get result elements from HTML
const result = document.getElementById("result");
const confidence = document.getElementById("confidence");

// Variables to track drawing
let drawing = false;
let hasDrawing = false;


// Function to clear the canvas
function clearCanvas() {

    // Set canvas background to black
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    hasDrawing = false;

    // Reset prediction result
    result.textContent = "?";
    confidence.textContent = "Draw a digit and click Predict.";
}


// Clear canvas when page loads
clearCanvas();


// Set drawing color and brush style
ctx.strokeStyle = "white";
ctx.lineWidth = 18;
ctx.lineCap = "round";
ctx.lineJoin = "round";


// Get mouse or touch position
function getPosition(event) {

    const rect = canvas.getBoundingClientRect();

    return {
        x: (event.clientX - rect.left) * canvas.width / rect.width,
        y: (event.clientY - rect.top) * canvas.height / rect.height
    };
}


// Start drawing
canvas.addEventListener("pointerdown", function(event) {

    event.preventDefault();

    drawing = true;
    hasDrawing = true;

    canvas.setPointerCapture(event.pointerId);

    const pos = getPosition(event);

    ctx.beginPath();
    ctx.moveTo(pos.x, pos.y);
    ctx.lineTo(pos.x + 0.1, pos.y + 0.1);
    ctx.stroke();
});


// Continue drawing
canvas.addEventListener("pointermove", function(event) {

    if (!drawing) {
        return;
    }

    event.preventDefault();

    const pos = getPosition(event);

    ctx.lineTo(pos.x, pos.y);
    ctx.stroke();
});


// Stop drawing
function stopDrawing() {
    drawing = false;
}

canvas.addEventListener("pointerup", stopDrawing);
canvas.addEventListener("pointercancel", stopDrawing);
canvas.addEventListener("lostpointercapture", stopDrawing);


// Clear button event
clearBtn.addEventListener("click", clearCanvas);


// Predict button event
predictBtn.addEventListener("click", async function() {

    if (!hasDrawing) {
        confidence.textContent = "Please draw a digit first.";
        return;
    }

    predictBtn.disabled = true;
    predictBtn.textContent = "Predicting...";

    try {

        // Convert canvas drawing into image data
        const imageData = canvas.toDataURL("image/png");

        // Send image to Flask backend
        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                image: imageData
            })
        });

        // Receive prediction result
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed.");
        }

        // Display predicted digit
        result.textContent = data.digit;

        // Display confidence percentage
        confidence.textContent =
            "Confidence: " + data.confidence + "%";

    } catch (error) {

        // Display error message
        result.textContent = "?";
        confidence.textContent = error.message;

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Predict";
    }
});