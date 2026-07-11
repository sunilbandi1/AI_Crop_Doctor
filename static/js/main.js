// JavaScript for Plant Disease Detection Website

document.addEventListener('DOMContentLoaded', function() {
    const imageInput = document.getElementById('imageInput');
    const dropZone = document.getElementById('dropZone');
    const imagePreview = document.getElementById('imagePreview');
    const previewImg = document.getElementById('previewImg');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const results = document.getElementById('results');
    const resultContent = document.getElementById('resultContent');

    // File input change handler
    imageInput.addEventListener('change', handleFileSelect);

    // Drag and drop handlers
    dropZone.addEventListener('dragover', handleDragOver);
    dropZone.addEventListener('dragleave', handleDragLeave);
    dropZone.addEventListener('drop', handleDrop);
    //dropZone.addEventListener('click', () => imageInput.click());

    // Analyze button handler
    analyzeBtn.addEventListener('click', analyzeImage);

    function handleFileSelect(event) {
        const file = event.target.files[0];
        if (file) {
            displayImagePreview(file);
        }
    }

    function handleDragOver(event) {
        event.preventDefault();
        dropZone.classList.add('dragover');
    }

    function handleDragLeave(event) {
        event.preventDefault();
        dropZone.classList.remove('dragover');
    }

    function handleDrop(event) {
        event.preventDefault();
        dropZone.classList.remove('dragover');
        
        const files = event.dataTransfer.files;
        if (files.length > 0) {
            const file = files[0];
            if (file.type.startsWith('image/')) {
                imageInput.files = files;
                displayImagePreview(file);
            } else {
                showError('Please upload a valid image file.');
            }
        }
    }

    function displayImagePreview(file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            imagePreview.style.display = 'block';
            dropZone.style.display = 'none';
            results.style.display = 'none';
        };
        reader.readAsDataURL(file);
    }

    function analyzeImage() {
        const file = imageInput.files[0];
        if (!file) {
            showError('Please select an image first.');
            return;
        }

        // Show loading spinner
        loadingSpinner.style.display = 'block';
        analyzeBtn.disabled = true;
        results.style.display = 'none';

        // Create FormData object
        const formData = new FormData();
        formData.append('file', file);
        const selectedLanguage = document.getElementById('languageSelector').value;
        formData.append('language', selectedLanguage);


        // Send request to backend
        fetch('/predict', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            loadingSpinner.style.display = 'none';
            analyzeBtn.disabled = false;
            
            if (data.success) {
                displayResults(data);
            } else {
                showError(data.error || 'An error occurred during analysis.');
            }
            const buyLink = document.getElementById("buyProduct");
            buyLink.href = data.shopping_link;
            buyLink.style.display = "inline-block";
        })
        .catch(error => {
            loadingSpinner.style.display = 'none';
            analyzeBtn.disabled = false;
            showError('Network error. Please try again.');
            console.error('Error:', error);
        });
    }
    function displayResults(data) {
    const { predicted_class, confidence, advice } = data;
    const [plant, disease] = predicted_class.split('___');
    const isHealthy = disease === 'healthy';

    let html = `
        <div class="row">
            <div class="col-md-12">
                <h6><strong>Primary Diagnosis:</strong></h6>
                <div class="d-flex align-items-center mb-2">
                    <span class="badge ${isHealthy ? 'bg-success' : 'bg-warning'} me-2">
                        ${plant.replace(/_/g, ' ')}
                    </span>
                </div>
                <h5 class="${isHealthy ? 'text-success' : 'text-danger'}">
                    ${disease.replace(/_/g, ' ')}
                </h5>
                <div class="confidence-bar mb-2">
                    <div class="confidence-fill" style="width: ${confidence}%"></div>
                </div>
                <small class="text-muted">Confidence: ${confidence.toFixed(1)}%</small>
            </div>
        </div>
    `;

    if (advice) {
        html += `
            <hr>
            <div class="mt-3">
                <h6><strong>AI Recommendations (via OpenAI):</strong></h6>
                <div class="alert alert-info" style="white-space: pre-line;">
                    ${advice}
                </div>
            </div>
        `;
    } else if (!isHealthy) {
        html += `
            <hr>
            <div class="mt-3">
                <div class="alert alert-warning">
                    <small>
                        <i class="fas fa-exclamation-triangle me-1"></i>
                        Disease detected. Consider consulting with an agricultural expert for proper treatment.
                    </small>
                </div>
            </div>
        `;
    } else {
        html += `
            <hr>
            <div class="mt-3">
                <div class="alert alert-success">
                    <small>
                        <i class="fas fa-check-circle me-1"></i>
                        Great news! Your plant appears to be healthy. Continue with regular care and monitoring.
                    </small>
                </div>
            </div>
        `;
    }

    resultContent.innerHTML = html;
    results.style.display = 'block';
    }
    function showError(message) {
        resultContent.innerHTML = `
            <div class="alert alert-danger">
                <i class="fas fa-exclamation-circle me-2"></i>
                ${message}
            </div>
        `;
        results.style.display = 'block';
    }
    // Reset function
    window.resetUpload = function() {
        imageInput.value = '';
        imagePreview.style.display = 'none';
        dropZone.style.display = 'block';
        results.style.display = 'none';
        loadingSpinner.style.display = 'none';
        analyzeBtn.disabled = false;
    };

    // ---- Camera Capture Logic ----
    const cameraBtn = document.getElementById('cameraBtn');
    const cameraModal = document.getElementById('cameraModal');
    const cameraStream = document.getElementById('cameraStream');
    const cameraCanvas = document.getElementById('cameraCanvas');
    const captureBtn = document.getElementById('captureBtn');
    let stream;

// Open camera modal and start stream
    cameraBtn?.addEventListener('click', async () => {
        try {
            stream = await navigator.mediaDevices.getUserMedia({ video: true });
            cameraStream.srcObject = stream;
            const modal = new bootstrap.Modal(cameraModal);
            modal.show();
        } catch (err) {
            alert('Unable to access camera. Please check permissions.');
            console.error(err);
        }
    });

    // Capture image from video stream
    captureBtn?.addEventListener('click', () => {
        const context = cameraCanvas.getContext('2d');
        cameraCanvas.width = cameraStream.videoWidth;
        cameraCanvas.height = cameraStream.videoHeight;
        context.drawImage(cameraStream, 0, 0, cameraCanvas.width, cameraCanvas.height);

        cameraCanvas.toBlob(blob => {
            const file = new File([blob], "captured_image.jpg", { type: "image/jpeg" });
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(file);
            imageInput.files = dataTransfer.files;
            displayImagePreview(file);
        }, "image/jpeg");

        stopCamera();
        const modal = bootstrap.Modal.getInstance(cameraModal);
        modal.hide();
    });

    // Stop the camera when modal closes
    cameraModal?.addEventListener('hidden.bs.modal', stopCamera);

    function stopCamera() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
        }
    }

}); // <-- closes DOMContentLoaded
// Utility functions
function formatClassName(className) {
    return className
        .replace(/_/g, ' ')
        .replace(/\b\w/g, l => l.toUpperCase())
        .replace(/\(/g, ' (')
        .replace(/\)/g, ') ');
}