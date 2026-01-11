import unittest
import json
import os
import sys
import logging
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup logging for debugging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

from src.services.recommendation_service import RecommendationService
from src.models.user_profile import UserProfile

class TestContentBasedFiltering(unittest.TestCase):
    """Test cases for content-based filtering algorithm"""
    
    def setUp(self):
        """Set up test environment"""
        self.recommendation_service = RecommendationService()
        
        # Create test profiles
        self.weight_loss_profile = {
            'age': 30,
            'gender': 'female',
            'height': 165,
            'weight': 75,
            'activity_level': 'moderate',
            'health_goals': 'weight_loss',
            'dietary_preferences': 'omnivore',
            'health_conditions': '',
            'allergies': ''
        }
        
        self.muscle_gain_profile = {
            'age': 25,
            'gender': 'male',
            'height': 180,
            'weight': 70,
            'activity_level': 'active',
            'health_goals': 'muscle_gain',
            'dietary_preferences': 'omnivore',
            'health_conditions': '',
            'allergies': ''
        }
        
        self.vegetarian_profile = {
            'age': 35,
            'gender': 'female',
            'height': 170,
            'weight': 65,
            'activity_level': 'light',
            'health_goals': 'general_health',
            'dietary_preferences': 'vegetarian',
            'health_conditions': '',
            'allergies': ''
        }
        
        self.health_condition_profile = {
            'age': 50,
            'gender': 'male',
            'height': 175,
            'weight': 80,
            'activity_level': 'light',
            'health_goals': 'general_health',
            'dietary_preferences': 'omnivore',
            'health_conditions': 'hypertension,joint pain',
            'allergies': ''
        }
    
    def test_weight_loss_recommendations(self):
        """Test recommendations for weight loss profile"""
        # Debug: Print available food items before filtering
        logger.debug("Available food items:")
        for item in self.recommendation_service.food_items:
            logger.debug(f"Food: {item['name']}, Category: {item['category']}, Protein: {item['protein']}")
        
        recommendations = self.recommendation_service.generate_recommendations_from_data(self.weight_loss_profile)
        
        # Debug: Print actual recommendations
        logger.debug("Weight loss recommendations:")
        for food in recommendations['food']:
            logger.debug(f"Recommended food: {food['name']}, Category: {food['category']}, Protein: {food['protein']}")
        
        # Check if recommendations are returned
        self.assertIn('food', recommendations)
        self.assertIn('exercise', recommendations)
        self.assertIn('sleep', recommendations)
        
        # Check if food recommendations are appropriate for weight loss
        food_names = [food['name'] for food in recommendations['food']]
        food_categories = [food['category'] for food in recommendations['food']]
        
        # Debug: Print categories found
        logger.debug(f"Food categories in recommendations: {food_categories}")
        
        # Weight loss recommendations should include protein sources and vegetables
        protein_or_veg_count = sum(1 for cat in food_categories if cat in ['protein', 'vegetables'])
        self.assertGreaterEqual(protein_or_veg_count, 1, "Weight loss recommendations should include protein sources or vegetables")
        
        # Check if exercise recommendations are appropriate for weight loss
        exercise_categories = [exercise['category'] for exercise in recommendations['exercise']]
        exercise_intensities = [exercise['intensity'] for exercise in recommendations['exercise']]
        
        # Weight loss recommendations should include cardio exercises
        self.assertIn('cardio', exercise_categories, "Weight loss recommendations should include cardio exercises")
    
    def test_muscle_gain_recommendations(self):
        """Test recommendations for muscle gain profile"""
        # Debug: Print available food items before filtering
        logger.debug("Available food items:")
        for item in self.recommendation_service.food_items:
            logger.debug(f"Food: {item['name']}, Category: {item['category']}, Protein: {item['protein']}")
        
        recommendations = self.recommendation_service.generate_recommendations_from_data(self.muscle_gain_profile)
        
        # Debug: Print actual recommendations
        logger.debug("Muscle gain recommendations:")
        for food in recommendations['food']:
            logger.debug(f"Recommended food: {food['name']}, Category: {food['category']}, Protein: {food['protein']}")
        
        # Check if recommendations are returned
        self.assertIn('food', recommendations)
        self.assertIn('exercise', recommendations)
        self.assertIn('sleep', recommendations)
        
        # Check if food recommendations are appropriate for muscle gain
        food_names = [food['name'] for food in recommendations['food']]
        high_protein_count = sum(1 for food in recommendations['food'] if food['protein'] > 15)
        
        # Debug: Print high protein count
        logger.debug(f"High protein foods count: {high_protein_count}")
        logger.debug(f"Food protein values: {[food['protein'] for food in recommendations['food']]}")
        
        # Muscle gain recommendations should include high-protein foods
        self.assertGreaterEqual(high_protein_count, 1, "Muscle gain recommendations should include high-protein foods")
        
        # Check if exercise recommendations are appropriate for muscle gain
        exercise_categories = [exercise['category'] for exercise in recommendations['exercise']]
        
        # Muscle gain recommendations should include strength exercises
        self.assertIn('strength', exercise_categories, "Muscle gain recommendations should include strength exercises")
    
    def test_vegetarian_diet_filtering(self):
        """Test dietary preference filtering for vegetarian profile"""
        recommendations = self.recommendation_service.generate_recommendations_from_data(self.vegetarian_profile)
        
        # Check if food recommendations respect vegetarian preference
        for food in recommendations['food']:
            self.assertNotIn('meat', food['name'].lower(), "Vegetarian recommendations should not include meat")
            self.assertNotIn('chicken', food['name'].lower(), "Vegetarian recommendations should not include chicken")
            self.assertNotIn('beef', food['name'].lower(), "Vegetarian recommendations should not include beef")
    
    def test_health_condition_filtering(self):
        """Test health condition filtering"""
        recommendations = self.recommendation_service.generate_recommendations_from_data(self.health_condition_profile)
        
        # Check if exercise recommendations respect health conditions
        for exercise in recommendations['exercise']:
            # Person with joint pain should not get high-impact exercises
            self.assertNotEqual(exercise['intensity'], 'high', "Person with joint pain should not get high-intensity exercises")
            self.assertNotIn('high_impact', exercise['tags'], "Person with joint pain should not get high-impact exercises")

if __name__ == '__main__':
    unittest.main()
