<?php
// Configuration file for the Healthy Lifestyle Recommender frontend

// Set ke true untuk mode debugging
$debug_mode = false;

// API endpoint URL - Adjusted for Docker environment
// $api_base_url = 'http://backend:5000';

// For local development without Docker, uncomment this line:
$api_base_url = 'http://localhost:5000';

// Fungsi untuk menampilkan debug info jika mode debug aktif
function debug_log($message) {
    global $debug_mode;
    if ($debug_mode) {
        echo "<div class='debug-info' style='background:#f8f9fa;padding:5px;margin:5px 0;border:1px solid #ddd;'>" . $message . "</div>";
    }
}

// Function to make API requests with improved error handling
function callAPI($method, $url, $data = false) {
    global $debug_mode;
    
    if ($debug_mode) {
        debug_log("API Call: $method $url");
        if ($data) {
            debug_log("Data: " . json_encode($data));
        }
    }
    
    $curl = curl_init();

    switch ($method) {
        case "POST":
            curl_setopt($curl, CURLOPT_POST, 1);
            if ($data)
                curl_setopt($curl, CURLOPT_POSTFIELDS, json_encode($data));
            break;
        case "PUT":
            curl_setopt($curl, CURLOPT_CUSTOMREQUEST, "PUT");
            if ($data)
                curl_setopt($curl, CURLOPT_POSTFIELDS, json_encode($data));
            break;
        default:
            if ($data)
                $url = sprintf("%s?%s", $url, http_build_query($data));
    }

    // Set options
    curl_setopt($curl, CURLOPT_URL, $url);
    curl_setopt($curl, CURLOPT_RETURNTRANSFER, 1);
    curl_setopt($curl, CURLOPT_HTTPHEADER, array(
        'Content-Type: application/json',
    ));
    
    // Tambahkan timeout untuk menghindari hanging
    curl_setopt($curl, CURLOPT_CONNECTTIMEOUT, 5); 
    curl_setopt($curl, CURLOPT_TIMEOUT, 10);
    
    // Execute
    $result = curl_exec($curl);
    
    // Cek error
    if(curl_errno($curl)){
        $error = curl_error($curl);
        if ($debug_mode) {
            debug_log("Curl error: " . $error);
        }
        curl_close($curl);
        return array('status' => 'error', 'message' => 'Connection error: ' . $error);
    }
    
    $httpCode = curl_getinfo($curl, CURLINFO_HTTP_CODE);
    curl_close($curl);
    
    if ($debug_mode) {
        debug_log("HTTP Code: $httpCode");
        debug_log("Response: $result");
    }
    
    // Cek HTTP status code
    if($httpCode >= 400){
        if ($debug_mode) {
            debug_log("API error: HTTP code $httpCode");
        }
        return array('status' => 'error', 'message' => 'API error: ' . $httpCode, 'details' => $result);
    }

    // Cek apakah response valid JSON
    $decoded = json_decode($result, true);
    if(json_last_error() !== JSON_ERROR_NONE) {
        if ($debug_mode) {
            debug_log("Invalid JSON response: $result");
        }
        return array('status' => 'error', 'message' => 'Invalid response format');
    }

    return $decoded;
}

// Function to get session ID from cookie or create new one
function getSessionId() {
    if (isset($_COOKIE['hlr_session_id'])) {
        return $_COOKIE['hlr_session_id'];
    } else {
        $session_id = uniqid('hlr_', true);
        setcookie('hlr_session_id', $session_id, time() + (86400 * 30), "/"); // 30 days
        return $session_id;
    }
}

// Function to check if profile exists for current session with retry mechanism
function profileExists($api_base_url, $retries = 3) {
    global $debug_mode;
    $session_id = getSessionId();
    
    if ($debug_mode) {
        debug_log("Checking profile for session: $session_id");
    }
    
    // Implement retry mechanism
    $attempt = 0;
    $delay = 1; // Start with 1 second delay
    
    while ($attempt < $retries) {
        try {
            $result = callAPI('GET', $api_base_url . '/api/profiles/' . $session_id);
            
            // Cek apakah response valid
            if(isset($result['status'])) {
                if($result['status'] === 'success') {
                    if ($debug_mode) {
                        debug_log("Profile exists: Yes");
                    }
                    return true;
                } else {
                    if ($debug_mode) {
                        debug_log("Profile exists: No (Status not success)");
                    }
                    return false;
                }
            } else {
                if ($debug_mode) {
                    debug_log("Profile exists: No (Invalid response)");
                }
                
                // If backend might be starting up, retry
                $attempt++;
                if ($attempt < $retries) {
                    if ($debug_mode) {
                        debug_log("Retrying in $delay seconds... (Attempt $attempt of $retries)");
                    }
                    sleep($delay);
                    $delay *= 2; // Exponential backoff
                }
                continue;
            }
        } catch (Exception $e) {
            if ($debug_mode) {
                debug_log("Exception in profileExists: " . $e->getMessage());
            }
            
            // If exception occurred, retry
            $attempt++;
            if ($attempt < $retries) {
                if ($debug_mode) {
                    debug_log("Retrying in $delay seconds... (Attempt $attempt of $retries)");
                }
                sleep($delay);
                $delay *= 2; // Exponential backoff
            }
            continue;
        }
    }
    
    return false;
}

// Test API connection if debug mode is on
if ($debug_mode && isset($_GET['test_api'])) {
    echo "<h2>Testing API Connection</h2>";
    echo "<p>API URL: $api_base_url</p>";
    
    echo "<h3>Testing Health Endpoint</h3>";
    $test_result = callAPI('GET', $api_base_url . '/api/health');
    echo "<pre>";
    print_r($test_result);
    echo "</pre>";
    
    echo "<h3>Testing Session</h3>";
    echo "Session ID: " . getSessionId();
    
    echo "<h3>Testing Profile Exists</h3>";
    echo "Profile exists: " . (profileExists($api_base_url) ? "Yes" : "No");
    
    exit;
}
?>
