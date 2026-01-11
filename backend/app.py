import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  # Enable CORS for all API routes

# Import services
try:
    from src.services.recommendation_service import RecommendationService
    # Initialize services
    recommendation_service = RecommendationService()
    logger.info("RecommendationService initialized successfully")
except Exception as e:
    logger.error(f"Error initializing RecommendationService: {str(e)}")
    recommendation_service = None

@app.route('/')
def index():
    logger.info("Root endpoint accessed")
    return jsonify({
        "status": "success",
        "message": "Healthy Lifestyle Recommender API is running"
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for API status verification"""
    try:
        logger.info("Health check endpoint accessed")
        return jsonify({
            "status": "success",
            "message": "API is healthy",
            "version": "1.0.0"
        })
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return jsonify({
            "status": "error",
            "message": "API health check failed"
        }), 500

@app.route('/api/profiles', methods=['POST'])
def create_profile():
    """Create a new user profile and return session ID"""
    try:
        profile_data = request.json
        logger.info(f"Creating profile with data: {profile_data}")
        
        # Validate required fields
        required_fields = ['age', 'gender', 'height', 'weight', 'activity_level', 'health_goals', 'dietary_preferences']
        for field in required_fields:
            if field not in profile_data or not profile_data[field]:
                return jsonify({
                    "status": "error",
                    "message": f"Missing required field: {field}"
                }), 400
        
        # Validate data types
        if not isinstance(profile_data.get('age'), (int, float)) or profile_data.get('age') < 18:
            return jsonify({
                "status": "error",
                "message": "Age must be a number and at least 18"
            }), 400
            
        if not isinstance(profile_data.get('height'), (int, float)) or profile_data.get('height') < 100:
            return jsonify({
                "status": "error",
                "message": "Height must be a number and at least 100 cm"
            }), 400
            
        if not isinstance(profile_data.get('weight'), (int, float)) or profile_data.get('weight') < 30:
            return jsonify({
                "status": "error",
                "message": "Weight must be a number and at least 30 kg"
            }), 400
        
        if recommendation_service:
            session_id = recommendation_service.create_profile(profile_data)
            logger.info(f"Created profile with session ID: {session_id}")
            
            return jsonify({
                "status": "success",
                "session_id": session_id
            }), 201
        else:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
    except Exception as e:
        logger.error(f"Error creating profile: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to create profile: {str(e)}"
        }), 400

@app.route('/api/profiles/<session_id>', methods=['GET'])
def get_profile(session_id):
    """Get user profile by session ID"""
    try:
        logger.info(f"Getting profile for session ID: {session_id}")
        if recommendation_service:
            profile = recommendation_service.get_profile(session_id)
            if profile:
                return jsonify({
                    "status": "success",
                    "profile": profile
                })
            else:
                logger.warning(f"Profile not found for session ID: {session_id}")
                return jsonify({
                    "status": "error",
                    "message": "Profile not found"
                }), 404
        else:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
    except Exception as e:
        logger.error(f"Error retrieving profile: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to retrieve profile: {str(e)}"
        }), 500

@app.route('/api/recommendations', methods=['POST'])
def get_recommendations():
    """Generate recommendations based on user profile"""
    try:
        data = request.json
        logger.info(f"Generating recommendations with data: {data}")
        session_id = data.get('session_id')
        
        if not recommendation_service:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
        
        if not session_id:
            # If no session ID provided, use profile data directly
            profile_data = data.get('profile_data')
            if not profile_data:
                return jsonify({
                    "status": "error",
                    "message": "Either session_id or profile_data must be provided"
                }), 400
                
            # Validate required fields in profile_data
            required_fields = ['age', 'gender', 'height', 'weight', 'activity_level', 'health_goals', 'dietary_preferences']
            for field in required_fields:
                if field not in profile_data or not profile_data[field]:
                    return jsonify({
                        "status": "error",
                        "message": f"Missing required field in profile_data: {field}"
                    }), 400
                    
            recommendations = recommendation_service.generate_recommendations_from_data(profile_data)
        else:
            # Use session ID to retrieve profile and generate recommendations
            recommendations = recommendation_service.generate_recommendations(session_id)
        
        logger.info(f"Generated recommendations for {'session_id: ' + session_id if session_id else 'direct profile data'}")
        return jsonify({
            "status": "success",
            "recommendations": recommendations
        })
    except Exception as e:
        logger.error(f"Error generating recommendations: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to generate recommendations: {str(e)}"
        }), 500

@app.route('/api/food', methods=['GET'])
def get_food_items():
    """Get food items with optional filters"""
    try:
        category = request.args.get('category')
        tags = request.args.get('tags')
        logger.info(f"Getting food items with category: {category}, tags: {tags}")
        
        if not recommendation_service:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
        
        # Convert tags to list if provided
        tag_list = tags.split(',') if tags else None
        
        food_items = recommendation_service.get_food_items(category, tag_list)
        return jsonify({
            "status": "success",
            "food_items": food_items
        })
    except Exception as e:
        logger.error(f"Error retrieving food items: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to retrieve food items: {str(e)}"
        }), 500

@app.route('/api/exercises', methods=['GET'])
def get_exercise_items():
    """Get exercise items with optional filters"""
    try:
        category = request.args.get('category')
        intensity = request.args.get('intensity')
        tags = request.args.get('tags')
        logger.info(f"Getting exercise items with category: {category}, intensity: {intensity}, tags: {tags}")
        
        if not recommendation_service:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
        
        # Convert tags to list if provided
        tag_list = tags.split(',') if tags else None
        
        exercise_items = recommendation_service.get_exercise_items(category, intensity, tag_list)
        return jsonify({
            "status": "success",
            "exercise_items": exercise_items
        })
    except Exception as e:
        logger.error(f"Error retrieving exercise items: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to retrieve exercise items: {str(e)}"
        }), 500

@app.route('/api/sleep-tips', methods=['GET'])
def get_sleep_tips():
    """Get sleep tips with optional filters"""
    try:
        category = request.args.get('category')
        tags = request.args.get('tags')
        logger.info(f"Getting sleep tips with category: {category}, tags: {tags}")
        
        if not recommendation_service:
            logger.error("RecommendationService not available")
            return jsonify({
                "status": "error",
                "message": "Service temporarily unavailable"
            }), 503
        
        # Convert tags to list if provided
        tag_list = tags.split(',') if tags else None
        
        sleep_tips = recommendation_service.get_sleep_tips(category, tag_list)
        return jsonify({
            "status": "success",
            "sleep_tips": sleep_tips
        })
    except Exception as e:
        logger.error(f"Error retrieving sleep tips: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Failed to retrieve sleep tips: {str(e)}"
        }), 500

@app.errorhandler(404)
def not_found(e):
    logger.warning(f"404 error: {request.path}")
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404

@app.errorhandler(500)
def server_error(e):
    logger.error(f"500 error: {str(e)}")
    return jsonify({
        "status": "error",
        "message": "Internal server error"
    }), 500

# Direct execution for testing
if __name__ == '__main__':
    logger.info("Starting Flask application directly")
    app.run(host='0.0.0.0', port=5000, debug=True)
