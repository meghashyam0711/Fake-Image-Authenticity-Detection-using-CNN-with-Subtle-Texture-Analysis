// static/script.js

const uploadArea = document.getElementById('upload-area');
const imageInput = document.getElementById('imageInput');
const previewContainer = document.getElementById('previewContainer');
const imagePreview = document.getElementById('imagePreview');
const scanBtn = document.getElementById('scanBtn');
const scanLine = document.querySelector('.scan-line');
const loadingDiv = document.getElementById('loading');
const resultDiv = document.getElementById('result');
const resultTitle = document.getElementById('resultTitle');
const confidenceFill = document.getElementById('confidenceFill');
const confidenceText = document.getElementById('confidenceText');

// 1. Handle Click to Upload
uploadArea.addEventListener('click', () => imageInput.click());

// 2. Handle File Selection
imageInput.addEventListener('change', function () {
    const file = this.files[0];
    if (file) {
        showPreview(file);
    }
});

function showPreview(file) {
    const reader = new FileReader();
    reader.onload = function (e) {
        imagePreview.src = e.target.result;
        previewContainer.style.display = 'block';
        scanBtn.disabled = false;

        // Reset previous results
        resultDiv.classList.add('hidden');
        scanLine.style.display = 'none';
    }
    reader.readAsDataURL(file);
}

// 3. Handle Scan Button Click
scanBtn.addEventListener('click', async () => {
    if (!imageInput.files[0]) return;

    // Start Animation
    scanBtn.disabled = true;
    scanLine.style.display = 'block'; // Turn on Laser
    loadingDiv.classList.remove('hidden');
    resultDiv.classList.add('hidden');

    const formData = new FormData();
    formData.append('file', imageInput.files[0]);

    try {
        // Send to Flask Backend
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        // Simulate a small delay for "Drama" (optional)
        setTimeout(() => {
            showResult(data);
        }, 1500);

    } catch (error) {
        console.error('Error:', error);
        alert("Something went wrong with the scan!");
        resetUI();
    }
});

function showResult(data) {
    // Stop Animation
    loadingDiv.classList.add('hidden');
    scanLine.style.display = 'none'; // Turn off Laser
    resultDiv.classList.remove('hidden');
    scanBtn.disabled = false;

    // Update Text
    resultTitle.innerText = data.label;
    confidenceText.innerText = `Confidence: ${data.confidence}`;

    // Update Bar Width
    // Remove % sign to get number
    const percentage = parseFloat(data.confidence);
    confidenceFill.style.width = `${percentage}%`;

    // Color Coding
    if (data.label.includes("FAKE")) {
        resultTitle.style.color = "#ff0055"; // Red
        confidenceFill.style.background = "#ff0055";
        resultDiv.style.borderColor = "#ff0055";
    } else {
        resultTitle.style.color = "#00f3ff"; // Cyan/Green
        confidenceFill.style.background = "#00f3ff";
        resultDiv.style.borderColor = "#00f3ff";
    }
}

function resetUI() {
    scanBtn.disabled = false;
    loadingDiv.classList.add('hidden');
    scanLine.style.display = 'none';
}