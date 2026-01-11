<?php include 'includes/header.php'; ?>

<div class="container mt-5">
    <div class="row">
        <div class="col-md-12 mb-4">
            <h1>Rekomendasi Gaya Hidup Sehat</h1>
            <p class="lead">Berikut adalah rekomendasi personal berdasarkan profil Anda</p>
        </div>
    </div>

    <div class="row mb-4">
        <div class="col-md-12">
            <div class="alert alert-info" role="alert">
                <i class="fas fa-info-circle me-2"></i> Rekomendasi ini dibuat khusus berdasarkan profil yang Anda berikan. Untuk hasil terbaik, konsultasikan dengan profesional kesehatan sebelum memulai program diet atau olahraga baru.
            </div>
        </div>
    </div>

    <div class="row mb-5">
        <div class="col-md-12">
            <ul class="nav nav-tabs" id="recommendationTabs" role="tablist">
                <li class="nav-item" role="presentation">
                    <button class="nav-link active" id="food-tab" data-bs-toggle="tab" data-bs-target="#food" type="button" role="tab" aria-controls="food" aria-selected="true">
                        <i class="fas fa-utensils me-2"></i>Nutrisi
                    </button>
                </li>
                <li class="nav-item" role="presentation">
                    <button class="nav-link" id="exercise-tab" data-bs-toggle="tab" data-bs-target="#exercise" type="button" role="tab" aria-controls="exercise" aria-selected="false">
                        <i class="fas fa-running me-2"></i>Aktivitas Fisik
                    </button>
                </li>
                <li class="nav-item" role="presentation">
                    <button class="nav-link" id="sleep-tab" data-bs-toggle="tab" data-bs-target="#sleep" type="button" role="tab" aria-controls="sleep" aria-selected="false">
                        <i class="fas fa-bed me-2"></i>Pola Tidur
                    </button>
                </li>
            </ul>
            <div class="tab-content p-3 border border-top-0 rounded-bottom" id="recommendationTabsContent">
                <div class="tab-pane fade show active" id="food" role="tabpanel" aria-labelledby="food-tab">
                    <h3 class="mb-4">Rekomendasi Nutrisi</h3>
                    <div id="foodRecommendations" class="row">
                        <div class="col-12 text-center py-5">
                            <div class="spinner-border text-primary" role="status">
                                <span class="visually-hidden">Loading...</span>
                            </div>
                            <p class="mt-2">Memuat rekomendasi...</p>
                        </div>
                    </div>
                </div>
                <div class="tab-pane fade" id="exercise" role="tabpanel" aria-labelledby="exercise-tab">
                    <h3 class="mb-4">Rekomendasi Aktivitas Fisik</h3>
                    <div id="exerciseRecommendations" class="row">
                        <div class="col-12 text-center py-5">
                            <div class="spinner-border text-success" role="status">
                                <span class="visually-hidden">Loading...</span>
                            </div>
                            <p class="mt-2">Memuat rekomendasi...</p>
                        </div>
                    </div>
                </div>
                <div class="tab-pane fade" id="sleep" role="tabpanel" aria-labelledby="sleep-tab">
                    <h3 class="mb-4">Tips Pola Tidur</h3>
                    <div id="sleepRecommendations" class="row">
                        <div class="col-12 text-center py-5">
                            <div class="spinner-border text-info" role="status">
                                <span class="visually-hidden">Loading...</span>
                            </div>
                            <p class="mt-2">Memuat rekomendasi...</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div class="row mb-4">
        <div class="col-md-12 text-center">
            <a href="profile.php" class="btn btn-outline-primary me-2">Ubah Profil</a>
            <a href="index.php" class="btn btn-outline-secondary">Kembali ke Beranda</a>
        </div>
    </div>
</div>

<script>
document.addEventListener('DOMContentLoaded', function() {
    // Get session ID from cookie
    function getCookie(name) {
        const value = `; ${document.cookie}`;
        const parts = value.split(`; ${name}=`);
        if (parts.length === 2) return parts.pop().split(';').shift();
    }
    
    const sessionId = getCookie('hlr_session_id');
    
    if (!sessionId) {
        window.location.href = 'profile.php';
        return;
    }
    
    // Fetch recommendations from API
    fetch('<?php echo $api_base_url; ?>/api/recommendations', { // Corrected URL and syntax
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            session_id: sessionId
        }),
    })
    .then(response => {
        // Check if response is ok (status in the range 200-299)
        if (!response.ok) {
            // Try to parse error response from backend if available
            return response.json().then(errData => {
                throw new Error(errData.message || `HTTP error! Status: ${response.status}`);
            }).catch(() => {
                // If parsing fails or no JSON body, throw generic error
                throw new Error(`HTTP error! Status: ${response.status}`);
            });
        }
        return response.json(); // Parse JSON body for successful responses
    })
    .then(data => {
        if (data.status === 'success') {
            displayRecommendations(data.recommendations);
        } else {
            // Use message from backend response if available
            alert('Gagal memuat rekomendasi: ' + (data.message || 'Status tidak sukses.'));
            // Optionally redirect or show error message on page
            // window.location.href = 'profile.php'; 
        }
    })
    .catch(error => {
        console.error('Fetch Error:', error);
        // Display a user-friendly error message
        alert('Terjadi kesalahan saat mengambil rekomendasi. Detail: ' + error.message + '. Silakan coba lagi atau kembali ke profil.');
        // Optionally redirect or show error message on page
        // window.location.href = 'profile.php'; 
    });
    
    // Display recommendations
    function displayRecommendations(recommendations) {
        // Display food recommendations
        const foodContainer = document.getElementById('foodRecommendations');
        foodContainer.innerHTML = ''; // Clear loading indicator
        
        if (recommendations && recommendations.food && recommendations.food.length > 0) {
            recommendations.food.forEach(food => {
                const foodCard = document.createElement('div');
                foodCard.className = 'col-md-6 col-lg-4 mb-4';
                foodCard.innerHTML = `
                    <div class="card h-100 shadow-sm">
                        <div class="card-body">
                            <h5 class="card-title">${food.name}</h5>
                            <p class="card-text">${food.description || 'Deskripsi tidak tersedia'}</p>
                            <div class="d-flex justify-content-between align-items-center mt-3">
                                <span class="badge bg-primary">${food.category || 'N/A'}</span>
                                <span>${food.calories !== undefined ? food.calories + ' kcal/100g' : 'N/A'}</span>
                            </div>
                        </div>
                        <div class="card-footer bg-transparent">
                            <div class="row text-center small">
                                <div class="col">
                                    <div>Protein</div>
                                    <strong>${food.protein !== undefined ? food.protein + 'g' : 'N/A'}</strong>
                                </div>
                                <div class="col">
                                    <div>Carbs</div>
                                    <strong>${food.carbs !== undefined ? food.carbs + 'g' : 'N/A'}</strong>
                                </div>
                                <div class="col">
                                    <div>Fat</div>
                                    <strong>${food.fat !== undefined ? food.fat + 'g' : 'N/A'}</strong>
                                </div>
                                <div class="col">
                                    <div>Fiber</div>
                                    <strong>${food.fiber !== undefined ? food.fiber + 'g' : 'N/A'}</strong>
                                </div>
                            </div>
                        </div>
                    </div>
                `;
                foodContainer.appendChild(foodCard);
            });
        } else {
            foodContainer.innerHTML = '<div class="col-12"><p class="text-center">Tidak ada rekomendasi makanan yang sesuai.</p></div>';
        }
        
        // Display exercise recommendations
        const exerciseContainer = document.getElementById('exerciseRecommendations');
        exerciseContainer.innerHTML = ''; // Clear loading indicator
        
        if (recommendations && recommendations.exercise && recommendations.exercise.length > 0) {
            recommendations.exercise.forEach(exercise => {
                const exerciseCard = document.createElement('div');
                exerciseCard.className = 'col-md-6 col-lg-4 mb-4';
                exerciseCard.innerHTML = `
                    <div class="card h-100 shadow-sm">
                        <div class="card-body">
                            <h5 class="card-title">${exercise.name}</h5>
                            <p class="card-text">${exercise.description || 'Deskripsi tidak tersedia'}</p>
                            <div class="d-flex justify-content-between align-items-center mt-3">
                                <span class="badge bg-success">${exercise.category || 'N/A'}</span>
                                <span class="badge bg-${exercise.intensity === 'low' ? 'info' : exercise.intensity === 'medium' ? 'warning' : 'danger'}">${exercise.intensity || 'N/A'} intensity</span>
                            </div>
                        </div>
                        <div class="card-footer bg-transparent">
                            <div class="row text-center small">
                                <div class="col">
                                    <div>Duration</div>
                                    <strong>${exercise.duration_minutes !== undefined ? exercise.duration_minutes + ' min' : 'N/A'}</strong>
                                </div>
                                <div class="col">
                                    <div>Calories</div>
                                    <strong>~${exercise.calories_burned !== undefined ? exercise.calories_burned + ' kcal' : 'N/A'}</strong>
                                </div>
                            </div>
                        </div>
                    </div>
                `;
                exerciseContainer.appendChild(exerciseCard);
            });
        } else {
            exerciseContainer.innerHTML = '<div class="col-12"><p class="text-center">Tidak ada rekomendasi aktivitas fisik yang sesuai.</p></div>';
        }
        
        // Display sleep recommendations
        const sleepContainer = document.getElementById('sleepRecommendations');
        sleepContainer.innerHTML = ''; // Clear loading indicator
        
        if (recommendations && recommendations.sleep && recommendations.sleep.length > 0) {
            recommendations.sleep.forEach(sleep => {
                const sleepCard = document.createElement('div');
                sleepCard.className = 'col-md-6 mb-4';
                sleepCard.innerHTML = `
                    <div class="card h-100 shadow-sm">
                        <div class="card-body">
                            <h5 class="card-title">${sleep.title}</h5>
                            <p class="card-text">${sleep.description || 'Deskripsi tidak tersedia'}</p>
                            <div class="mt-3">
                                <span class="badge bg-info">${sleep.category || 'N/A'}</span>
                            </div>
                        </div>
                    </div>
                `;
                sleepContainer.appendChild(sleepCard);
            });
        } else {
            sleepContainer.innerHTML = '<div class="col-12"><p class="text-center">Tidak ada tips pola tidur yang sesuai.</p></div>';
        }
    }
});
</script>

<?php include 'includes/footer.php'; ?>

