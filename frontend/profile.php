<?php include 'includes/header.php'; ?>

<div class="container mt-5">
    <div class="row">
        <div class="col-md-12 mb-4">
            <h1>Profil Pengguna</h1>
            <p class="lead">Isi profil Anda untuk mendapatkan rekomendasi gaya hidup sehat yang personal</p>
        </div>
    </div>

    <div class="row">
        <div class="col-md-8 mx-auto">
            <!-- Alert untuk error -->
            <div id="errorAlert" class="alert alert-danger alert-dismissible fade show d-none" role="alert">
                <span id="errorMessage">Error message will appear here</span>
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
            
            <div class="card shadow-sm">
                <div class="card-body">
                    <form id="profileForm" action="recommendations.php" method="post" novalidate>
                        <div class="mb-3">
                            <label for="age" class="form-label">Usia</label>
                            <input type="number" class="form-control" id="age" name="age" min="18" max="100" required>
                            <div class="invalid-feedback">Usia harus antara 18-100 tahun</div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="gender" class="form-label">Jenis Kelamin</label>
                            <select class="form-select" id="gender" name="gender" required>
                                <option value="" selected disabled>Pilih jenis kelamin</option>
                                <option value="male">Laki-laki</option>
                                <option value="female">Perempuan</option>
                                <option value="other">Lainnya</option>
                            </select>
                            <div class="invalid-feedback">Silakan pilih jenis kelamin</div>
                        </div>
                        
                        <div class="row mb-3">
                            <div class="col-md-6">
                                <label for="height" class="form-label">Tinggi Badan (cm)</label>
                                <input type="number" class="form-control" id="height" name="height" min="100" max="250" required>
                                <div class="invalid-feedback">Tinggi badan harus antara 100-250 cm</div>
                            </div>
                            <div class="col-md-6">
                                <label for="weight" class="form-label">Berat Badan (kg)</label>
                                <input type="number" class="form-control" id="weight" name="weight" min="30" max="200" required>
                                <div class="invalid-feedback">Berat badan harus antara 30-200 kg</div>
                            </div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="activity_level" class="form-label">Tingkat Aktivitas</label>
                            <select class="form-select" id="activity_level" name="activity_level" required>
                                <option value="" selected disabled>Pilih tingkat aktivitas</option>
                                <option value="sedentary">Sedentary (Hampir tidak berolahraga)</option>
                                <option value="light">Ringan (Olahraga 1-3 kali seminggu)</option>
                                <option value="moderate">Sedang (Olahraga 3-5 kali seminggu)</option>
                                <option value="active">Aktif (Olahraga 6-7 kali seminggu)</option>
                                <option value="very_active">Sangat Aktif (Olahraga intensif atau pekerjaan fisik)</option>
                            </select>
                            <div class="invalid-feedback">Silakan pilih tingkat aktivitas</div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="health_goals" class="form-label">Tujuan Kesehatan</label>
                            <select class="form-select" id="health_goals" name="health_goals" required>
                                <option value="" selected disabled>Pilih tujuan kesehatan utama</option>
                                <option value="weight_loss">Penurunan Berat Badan</option>
                                <option value="muscle_gain">Penambahan Massa Otot</option>
                                <option value="general_health">Kesehatan Umum</option>
                                <option value="fitness">Peningkatan Kebugaran</option>
                                <option value="stress_reduction">Pengurangan Stres</option>
                            </select>
                            <div class="invalid-feedback">Silakan pilih tujuan kesehatan</div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="dietary_preferences" class="form-label">Preferensi Diet</label>
                            <select class="form-select" id="dietary_preferences" name="dietary_preferences" required>
                                <option value="" selected disabled>Pilih preferensi diet</option>
                                <option value="omnivore">Omnivore (Makan Semua)</option>
                                <option value="vegetarian">Vegetarian</option>
                                <option value="vegan">Vegan</option>
                                <option value="pescatarian">Pescatarian (Vegetarian + Ikan)</option>
                                <option value="keto">Keto</option>
                                <option value="paleo">Paleo</option>
                                <option value="low_carb">Rendah Karbohidrat</option>
                            </select>
                            <div class="invalid-feedback">Silakan pilih preferensi diet</div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="health_conditions" class="form-label">Kondisi Kesehatan (Opsional)</label>
                            <input type="text" class="form-control" id="health_conditions" name="health_conditions" placeholder="Contoh: diabetes, hipertensi, asma">
                            <div class="form-text">Pisahkan dengan koma jika lebih dari satu</div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="allergies" class="form-label">Alergi Makanan (Opsional)</label>
                            <input type="text" class="form-control" id="allergies" name="allergies" placeholder="Contoh: kacang, susu, telur">
                            <div class="form-text">Pisahkan dengan koma jika lebih dari satu</div>
                        </div>
                        
                        <div class="d-grid gap-2">
                            <button type="submit" class="btn btn-primary" id="submitBtn">Dapatkan Rekomendasi</button>
                            <a href="index.php" class="btn btn-outline-secondary">Kembali</a>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Loading overlay -->
<div id="loadingOverlay" class="position-fixed top-0 start-0 w-100 h-100 d-none" style="background-color: rgba(0,0,0,0.5); z-index: 9999;">
    <div class="d-flex justify-content-center align-items-center h-100">
        <div class="card p-4">
            <div class="text-center">
                <div class="spinner-border text-primary mb-3" role="status">
                    <span class="visually-hidden">Loading...</span>
                </div>
                <p class="mb-0">Sedang memproses data Anda...</p>
            </div>
        </div>
    </div>
</div>

<script>
// Form validation
(function() {
    'use strict';
    
    // Fetch all forms we want to apply validation to
    const forms = document.querySelectorAll('#profileForm');
    
    // Loop over them and prevent submission
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            form.classList.add('was-validated');
        }, false);
    });
})();

// Handle form submission
document.getElementById('profileForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Check form validity
    if (!this.checkValidity()) {
        return;
    }
    
    // Show loading overlay
    document.getElementById('loadingOverlay').classList.remove('d-none');
    
    // Get form data
    const formData = new FormData(this);
    const profileData = {};
    
    // Convert FormData to object
    for (const [key, value] of formData.entries()) {
        profileData[key] = value;
    }
    
    // Convert numeric fields to numbers
    ['age', 'height', 'weight'].forEach(field => {
        if (profileData[field]) {
            profileData[field] = parseFloat(profileData[field]);
        }
    });
    
    // Convert comma-separated fields to arrays
    ['health_conditions', 'allergies'].forEach(field => {
        if (profileData[field]) {
            profileData[field] = profileData[field].split(',').map(item => item.trim()).filter(item => item);
        }
    });
    
    // Send data to API with retry mechanism
    sendProfileData(profileData, 3);
});

// Function to send profile data with retry
function sendProfileData(profileData, maxRetries) {
    let retryCount = 0;
    
    function attemptSend() {
        fetch('<?php echo $api_base_url; ?>/api/profiles', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(profileData),
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            // Hide loading overlay
            document.getElementById('loadingOverlay').classList.add('d-none');
            
            if (data.status === 'success') {
                // Store session ID in cookie
                document.cookie = `hlr_session_id=${data.session_id}; max-age=${60*60*24*30}; path=/`;
                
                // Redirect to recommendations page
                window.location.href = 'recommendations.php';
            } else {
                showError('Error: ' + data.message);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            
            if (retryCount < maxRetries) {
                retryCount++;
                // Exponential backoff: 1s, 2s, 4s, etc.
                const delay = Math.pow(2, retryCount - 1) * 1000;
                
                console.log(`Retrying in ${delay}ms... (Attempt ${retryCount} of ${maxRetries})`);
                setTimeout(attemptSend, delay);
            } else {
                // Hide loading overlay
                document.getElementById('loadingOverlay').classList.add('d-none');
                showError('Terjadi kesalahan saat mengirim data. Silakan coba lagi.');
            }
        });
    }
    
    // Start the first attempt
    attemptSend();
}

// Function to show error message
function showError(message) {
    const errorAlert = document.getElementById('errorAlert');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorAlert.classList.remove('d-none');
    
    // Scroll to error message
    errorAlert.scrollIntoView({ behavior: 'smooth', block: 'start' });
}
</script>

<?php include 'includes/footer.php'; ?>
