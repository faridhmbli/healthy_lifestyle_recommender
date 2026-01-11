from src.models.user_profile import UserProfile
import uuid
import os
import json
import random
import numpy as np
from datetime import datetime

class RecommendationService:
    """Service for generating personalized recommendations"""
    
    def __init__(self):
        # Initialize data paths
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'data')
        self.profiles_dir = os.path.join(self.data_dir, 'profiles')
        
        # Create directories if they don't exist
        os.makedirs(self.profiles_dir, exist_ok=True)
        
        # Load sample data (in a real system, this would be from a database)
        self._load_sample_data()
    
    def _load_sample_data(self):
        """Load sample data for recommendations"""
        # Create sample data directory if it doesn't exist
        sample_data_dir = os.path.join(self.data_dir, 'sample')
        os.makedirs(sample_data_dir, exist_ok=True)
        
        # Sample food items
        self.food_items = [
            {
                "food_id": 1,
                "name": "Grilled Chicken Breast",
                "description": "Lean protein source, low in fat and high in protein.",
                "category": "protein",
                "calories": 165,
                "protein": 31,
                "carbs": 0,
                "fat": 3.6,
                "fiber": 0,
                "tags": "lean,high_protein,low_fat",
                "image_url": "grilled_chicken.jpg"
            },
            {
                "food_id": 2,
                "name": "Quinoa",
                "description": "Complete protein grain, rich in fiber and minerals.",
                "category": "carbs",
                "calories": 120,
                "protein": 4.4,
                "carbs": 21.3,
                "fat": 1.9,
                "fiber": 2.8,
                "tags": "whole_grain,gluten_free,high_fiber",
                "image_url": "quinoa.jpg"
            },
            {
                "food_id": 3,
                "name": "Spinach",
                "description": "Leafy green vegetable rich in iron and antioxidants.",
                "category": "vegetables",
                "calories": 23,
                "protein": 2.9,
                "carbs": 3.6,
                "fat": 0.4,
                "fiber": 2.2,
                "tags": "leafy_green,low_calorie,high_iron",
                "image_url": "spinach.jpg"
            },
            {
                "food_id": 4,
                "name": "Salmon",
                "description": "Fatty fish rich in omega-3 fatty acids and protein.",
                "category": "protein",
                "calories": 208,
                "protein": 20,
                "carbs": 0,
                "fat": 13,
                "fiber": 0,
                "tags": "fatty_fish,omega_3,high_protein",
                "image_url": "salmon.jpg"
            },
            {
                "food_id": 5,
                "name": "Sweet Potato",
                "description": "Starchy root vegetable rich in beta-carotene and fiber.",
                "category": "carbs",
                "calories": 86,
                "protein": 1.6,
                "carbs": 20.1,
                "fat": 0.1,
                "fiber": 3,
                "tags": "complex_carb,high_fiber,low_fat",
                "image_url": "sweet_potato.jpg"
            },
            {
                "food_id": 6,
                "name": "Greek Yogurt",
                "description": "High-protein dairy product with probiotics.",
                "category": "dairy",
                "calories": 59,
                "protein": 10,
                "carbs": 3.6,
                "fat": 0.4,
                "fiber": 0,
                "tags": "high_protein,probiotic,low_fat",
                "image_url": "greek_yogurt.jpg"
            },
            {
                "food_id": 7,
                "name": "Avocado",
                "description": "Fruit rich in healthy fats and fiber.",
                "category": "fruits",
                "calories": 160,
                "protein": 2,
                "carbs": 8.5,
                "fat": 14.7,
                "fiber": 6.7,
                "tags": "healthy_fat,high_fiber,low_carb",
                "image_url": "avocado.jpg"
            },
            {
                "food_id": 8,
                "name": "Oatmeal",
                "description": "Whole grain cereal rich in soluble fiber.",
                "category": "carbs",
                "calories": 68,
                "protein": 2.4,
                "carbs": 12,
                "fat": 1.4,
                "fiber": 1.7,
                "tags": "whole_grain,high_fiber,breakfast",
                "image_url": "oatmeal.jpg"
            },
            {
                "food_id": 9,
                "name": "Almonds",
                "description": "Tree nuts rich in healthy fats, protein, and vitamin E.",
                "category": "nuts",
                "calories": 164,
                "protein": 6,
                "carbs": 6,
                "fat": 14,
                "fiber": 3.5,
                "tags": "healthy_fat,high_protein,vitamin_e",
                "image_url": "almonds.jpg"
            },
            {
                "food_id": 10,
                "name": "Blueberries",
                "description": "Berries rich in antioxidants and low in calories.",
                "category": "fruits",
                "calories": 57,
                "protein": 0.7,
                "carbs": 14.5,
                "fat": 0.3,
                "fiber": 2.4,
                "tags": "antioxidant,low_calorie,low_gi",
                "image_url": "blueberries.jpg"
            }
        ]
        
        # Save food items to JSON file
        food_file = os.path.join(sample_data_dir, 'food_items.json')
        with open(food_file, 'w') as f:
            json.dump(self.food_items, f, indent=2)
        
        # Sample exercise items
        self.exercise_items = [
            {
                "exercise_id": 1,
                "name": "Walking",
                "description": "Low-impact cardio exercise suitable for all fitness levels.",
                "category": "cardio",
                "intensity": "low",
                "calories_burned": 100,
                "duration_minutes": 30,
                "equipment_needed": "none",
                "tags": "beginner,outdoor,low_impact",
                "image_url": "walking.jpg"
            },
            {
                "exercise_id": 2,
                "name": "Jogging",
                "description": "Moderate-impact cardio exercise for improved cardiovascular health.",
                "category": "cardio",
                "intensity": "medium",
                "calories_burned": 280,
                "duration_minutes": 30,
                "equipment_needed": "running_shoes",
                "tags": "intermediate,outdoor,moderate_impact",
                "image_url": "jogging.jpg"
            },
            {
                "exercise_id": 3,
                "name": "Bodyweight Squats",
                "description": "Lower body strength exercise using your own bodyweight.",
                "category": "strength",
                "intensity": "medium",
                "calories_burned": 100,
                "duration_minutes": 15,
                "equipment_needed": "none",
                "tags": "beginner,lower_body,no_equipment",
                "image_url": "squats.jpg"
            },
            {
                "exercise_id": 4,
                "name": "Push-ups",
                "description": "Upper body strength exercise targeting chest, shoulders, and triceps.",
                "category": "strength",
                "intensity": "medium",
                "calories_burned": 100,
                "duration_minutes": 15,
                "equipment_needed": "none",
                "tags": "intermediate,upper_body,no_equipment",
                "image_url": "pushups.jpg"
            },
            {
                "exercise_id": 5,
                "name": "Yoga",
                "description": "Mind-body practice combining physical postures, breathing techniques, and meditation.",
                "category": "flexibility",
                "intensity": "low",
                "calories_burned": 150,
                "duration_minutes": 30,
                "equipment_needed": "yoga_mat",
                "tags": "beginner,mind_body,stress_reduction",
                "image_url": "yoga.jpg"
            },
            {
                "exercise_id": 6,
                "name": "HIIT Workout",
                "description": "High-intensity interval training alternating between intense exercise and rest periods.",
                "category": "cardio",
                "intensity": "high",
                "calories_burned": 400,
                "duration_minutes": 20,
                "equipment_needed": "none",
                "tags": "advanced,time_efficient,fat_burning",
                "image_url": "hiit.jpg"
            },
            {
                "exercise_id": 7,
                "name": "Swimming",
                "description": "Full-body, low-impact exercise in water.",
                "category": "cardio",
                "intensity": "medium",
                "calories_burned": 300,
                "duration_minutes": 30,
                "equipment_needed": "swimwear",
                "tags": "intermediate,full_body,low_impact",
                "image_url": "swimming.jpg"
            },
            {
                "exercise_id": 8,
                "name": "Cycling",
                "description": "Lower body cardio exercise with low joint impact.",
                "category": "cardio",
                "intensity": "medium",
                "calories_burned": 300,
                "duration_minutes": 30,
                "equipment_needed": "bicycle",
                "tags": "intermediate,lower_body,low_impact",
                "image_url": "cycling.jpg"
            },
            {
                "exercise_id": 9,
                "name": "Plank",
                "description": "Core strengthening isometric exercise.",
                "category": "strength",
                "intensity": "medium",
                "calories_burned": 50,
                "duration_minutes": 5,
                "equipment_needed": "none",
                "tags": "beginner,core,no_equipment",
                "image_url": "plank.jpg"
            },
            {
                "exercise_id": 10,
                "name": "Pilates",
                "description": "Exercise system focused on core strength, flexibility, and body awareness.",
                "category": "flexibility",
                "intensity": "medium",
                "calories_burned": 175,
                "duration_minutes": 30,
                "equipment_needed": "mat",
                "tags": "intermediate,core,mind_body",
                "image_url": "pilates.jpg"
            }
        ]
        
        # Save exercise items to JSON file
        exercise_file = os.path.join(sample_data_dir, 'exercise_items.json')
        with open(exercise_file, 'w') as f:
            json.dump(self.exercise_items, f, indent=2)
        
        # Sample sleep tips
        self.sleep_tips = [
            {
                "sleep_rec_id": 1,
                "title": "Maintain a Consistent Sleep Schedule",
                "description": "Go to bed and wake up at the same time every day, even on weekends, to regulate your body's internal clock.",
                "category": "sleep_schedule",
                "tags": "consistency,routine,circadian_rhythm"
            },
            {
                "sleep_rec_id": 2,
                "title": "Create a Relaxing Bedtime Routine",
                "description": "Develop a pre-sleep routine that helps you wind down, such as reading, taking a warm bath, or practicing relaxation techniques.",
                "category": "falling_asleep",
                "tags": "relaxation,routine,stress_reduction"
            },
            {
                "sleep_rec_id": 3,
                "title": "Optimize Your Sleep Environment",
                "description": "Keep your bedroom cool, dark, and quiet. Consider using earplugs, eye shades, or white noise machines if needed.",
                "category": "sleep_environment",
                "tags": "bedroom,comfort,distraction_free"
            },
            {
                "sleep_rec_id": 4,
                "title": "Limit Screen Time Before Bed",
                "description": "Avoid screens (phones, tablets, computers) at least 1 hour before bedtime, as blue light can interfere with melatonin production.",
                "category": "falling_asleep",
                "tags": "blue_light,electronics,melatonin"
            },
            {
                "sleep_rec_id": 5,
                "title": "Watch Your Diet",
                "description": "Avoid large meals, caffeine, and alcohol close to bedtime, as they can disrupt sleep quality.",
                "category": "sleep_quality",
                "tags": "diet,caffeine,alcohol"
            },
            {
                "sleep_rec_id": 6,
                "title": "Regular Physical Activity",
                "description": "Regular exercise can help you fall asleep faster and enjoy deeper sleep, but avoid vigorous activity close to bedtime.",
                "category": "sleep_quality",
                "tags": "exercise,timing,energy"
            },
            {
                "sleep_rec_id": 7,
                "title": "Manage Stress and Anxiety",
                "description": "Practice stress-reduction techniques such as meditation, deep breathing, or journaling to calm your mind before sleep.",
                "category": "falling_asleep",
                "tags": "stress,anxiety,relaxation_techniques"
            },
            {
                "sleep_rec_id": 8,
                "title": "Limit Daytime Naps",
                "description": "If you nap during the day, keep it short (20-30 minutes) and before 3 PM to avoid interfering with nighttime sleep.",
                "category": "sleep_schedule",
                "tags": "napping,daytime,duration"
            },
            {
                "sleep_rec_id": 9,
                "title": "Evaluate Your Mattress and Pillows",
                "description": "Ensure your mattress and pillows provide proper support and comfort. Replace them if they're old or uncomfortable.",
                "category": "sleep_environment",
                "tags": "comfort,support,equipment"
            },
            {
                "sleep_rec_id": 10,
                "title": "Seek Morning Sunlight",
                "description": "Exposure to natural light in the morning helps regulate your circadian rhythm and improve sleep quality at night.",
                "category": "sleep_schedule",
                "tags": "sunlight,circadian_rhythm,morning_routine"
            }
        ]
        
        # Save sleep tips to JSON file
        sleep_file = os.path.join(sample_data_dir, 'sleep_tips.json')
        with open(sleep_file, 'w') as f:
            json.dump(self.sleep_tips, f, indent=2)
    
    def create_profile(self, profile_data):
        """Create a new user profile and return session ID"""
        # Create UserProfile instance
        user_profile = UserProfile.from_dict(profile_data)
        
        # Save profile to file
        session_id = user_profile.save()
        
        return session_id
    
    def get_profile(self, session_id):
        """Get user profile by session ID"""
        user_profile = UserProfile.load(session_id)
        
        if user_profile:
            return user_profile.to_dict()
        
        return None
    
    def generate_recommendations(self, session_id):
        """Generate recommendations based on user profile"""
        # Load user profile
        user_profile = UserProfile.load(session_id)
        
        if not user_profile:
            raise ValueError(f"Profile not found for session ID: {session_id}")
        
        # Generate recommendations based on profile
        return self._generate_recommendations_for_profile(user_profile.to_dict())
    
    def generate_recommendations_from_data(self, profile_data):
        """Generate recommendations directly from profile data without saving"""
        return self._generate_recommendations_for_profile(profile_data)
    
    def _generate_recommendations_for_profile(self, profile):
        """Generate personalized recommendations based on user profile"""
        # Extract relevant profile features
        age = profile.get('age')
        gender = profile.get('gender')
        height = profile.get('height')
        weight = profile.get('weight')
        activity_level = profile.get('activity_level')
        health_goals = profile.get('health_goals')
        dietary_preferences = profile.get('dietary_preferences')
        health_conditions = profile.get('health_conditions', '')
        allergies = profile.get('allergies', '')
        
        # Convert string lists to actual lists if needed
        if isinstance(health_conditions, str) and health_conditions:
            health_conditions = [c.strip() for c in health_conditions.split(',')]
        elif not health_conditions:
            health_conditions = []
            
        if isinstance(allergies, str) and allergies:
            allergies = [a.strip() for a in allergies.split(',')]
        elif not allergies:
            allergies = []
            
        if isinstance(dietary_preferences, str) and dietary_preferences:
            dietary_preferences = [p.strip() for p in dietary_preferences.split(',')]
        elif not dietary_preferences:
            dietary_preferences = []
        
        # Filter food items based on dietary preferences and allergies
        suitable_food_items = self._filter_food_items(dietary_preferences, allergies)
        
        # Filter exercise items based on activity level and health conditions
        suitable_exercise_items = self._filter_exercise_items(activity_level, health_conditions)
        
        # Filter sleep tips based on profile
        suitable_sleep_tips = self._filter_sleep_tips(age, health_conditions)
        
        # Apply content-based filtering to rank items
        food_recommendations = self._rank_food_items(suitable_food_items, profile)
        exercise_recommendations = self._rank_exercise_items(suitable_exercise_items, profile)
        sleep_recommendations = self._rank_sleep_tips(suitable_sleep_tips, profile)
        
        # Return top recommendations
        return {
            'food': food_recommendations[:5],  # Top 5 food recommendations
            'exercise': exercise_recommendations[:3],  # Top 3 exercise recommendations
            'sleep': sleep_recommendations[:2]  # Top 2 sleep recommendations
        }
    
    def _filter_food_items(self, dietary_preferences, allergies):
        """Filter food items based on dietary preferences and allergies"""
        filtered_items = []
        
        # Debug print
        print(f"Filtering food items with preferences: {dietary_preferences}, allergies: {allergies}")
        
        for item in self.food_items:
            # Skip items that contain allergens
            allergen_match = False
            if allergies:
                allergen_match = any(allergen.lower() in item['name'].lower() or 
                                    allergen.lower() in item['description'].lower() or 
                                    allergen.lower() in item['tags'].lower() 
                                    for allergen in allergies)
            
            if allergen_match:
                print(f"Skipping {item['name']} due to allergen match")
                continue
            
            # For omnivore or no preference, include all items
            if not dietary_preferences or 'omnivore' in dietary_preferences:
                filtered_items.append(item)
                print(f"Including {item['name']} for omnivore/no preference")
                continue
                
            # For specific dietary preferences, check if item matches
            pref_match = any(pref.lower() in item['name'].lower() or 
                            pref.lower() in item['description'].lower() or 
                            pref.lower() in item['tags'].lower() 
                            for pref in dietary_preferences)
            
            # Special case for vegetarian/vegan: exclude meat items
            if 'vegetarian' in dietary_preferences or 'vegan' in dietary_preferences:
                if item['category'] != 'protein' or ('plant' in item['tags'].lower()):
                    filtered_items.append(item)
                    print(f"Including {item['name']} for vegetarian/vegan")
            elif pref_match:
                filtered_items.append(item)
                print(f"Including {item['name']} due to preference match")
        
        print(f"Filtered items count: {len(filtered_items)}")
        return filtered_items
    
    def _filter_exercise_items(self, activity_level, health_conditions):
        """Filter exercise items based on activity level and health conditions"""
        filtered_items = []
        
        # Map activity level to intensity
        intensity_map = {
            'sedentary': 'low',
            'light': 'low',
            'moderate': 'medium',
            'active': 'medium',
            'very_active': 'high'
        }
        
        target_intensity = intensity_map.get(activity_level, 'medium')
        
        for item in self.exercise_items:
            # Skip high-intensity exercises for people with certain health conditions
            if item['intensity'] == 'high' and any(condition.lower() in ['heart disease', 'hypertension', 'joint pain', 'arthritis'] 
                                                for condition in health_conditions):
                continue
            
            # Skip high-impact exercises for people with joint issues
            if 'high_impact' in item['tags'] and any(condition.lower() in ['joint pain', 'arthritis', 'osteoporosis'] 
                                                   for condition in health_conditions):
                continue
            
            # Include exercises that match or are below the target intensity
            intensity_levels = ['low', 'medium', 'high']
            if intensity_levels.index(item['intensity']) <= intensity_levels.index(target_intensity):
                filtered_items.append(item)
        
        return filtered_items
    
    def _filter_sleep_tips(self, age, health_conditions):
        """Filter sleep tips based on age and health conditions"""
        # For this simple implementation, we're not filtering sleep tips
        # In a real system, we might have age-specific or condition-specific tips
        return self.sleep_tips
    
    def _rank_food_items(self, food_items, profile):
        """Rank food items using content-based filtering"""
        # In a real system, this would use more sophisticated algorithms
        # For this demo, we'll use a simple scoring system
        
        health_goals = profile.get('health_goals', '')
        
        # Convert string to list if needed
        if isinstance(health_goals, str) and health_goals:
            health_goals = [g.strip() for g in health_goals.split(',')]
        elif not health_goals:
            health_goals = []
        
        scored_items = []
        
        for item in food_items:
            score = 0
            
            # Base scoring for all items
            # Always give some points to protein and vegetables to ensure they're included
            if item['category'] == 'protein':
                score += 2
            if item['category'] == 'vegetables':
                score += 2
            
            # Score based on health goals
            if 'weight_loss' in health_goals:
                # Prefer low-calorie, high-protein, high-fiber foods
                if item['calories'] < 150:
                    score += 3
                if item['protein'] > 15:
                    score += 4  # Increased from 2 to ensure high-protein foods are included
                if item['fiber'] > 3:
                    score += 3
                if 'low_calorie' in item['tags']:
                    score += 2
                # Extra points for vegetables for weight loss
                if item['category'] == 'vegetables':
                    score += 3
            
            elif 'muscle_gain' in health_goals:
                # Prefer high-protein, moderate-calorie foods
                if item['protein'] > 15:  # Lowered threshold from 20 to 15
                    score += 5  # Increased from 3 to ensure high-protein foods are included
                if 150 < item['calories'] < 300:
                    score += 3
                if 'high_protein' in item['tags']:
                    score += 3  # Increased from 1
                # Protein category gets extra points for muscle gain
                if item['category'] == 'protein':
                    score += 4
            
            elif 'general_health' in health_goals or not health_goals:
                # Prefer balanced nutrition
                if item['fiber'] > 2:
                    score += 2
                if 'whole_grain' in item['tags'] or 'vegetables' in item['category'] or 'fruits' in item['category']:
                    score += 3
                if 'healthy_fat' in item['tags']:
                    score += 2
            
            # Add some randomness to avoid same recommendations every time
            score += random.uniform(0, 0.5)  # Reduced randomness to ensure consistent recommendations
            
            scored_items.append((item, score))
        
        # Sort by score (descending)
        scored_items.sort(key=lambda x: x[1], reverse=True)
        
        # Return only the items (without scores)
        return [item for item, _ in scored_items]
    
    def _rank_exercise_items(self, exercise_items, profile):
        """Rank exercise items using content-based filtering"""
        health_goals = profile.get('health_goals', '')
        activity_level = profile.get('activity_level', 'moderate')
        
        # Convert string to list if needed
        if isinstance(health_goals, str) and health_goals:
            health_goals = [g.strip() for g in health_goals.split(',')]
        elif not health_goals:
            health_goals = []
        
        scored_items = []
        
        for item in exercise_items:
            score = 0
            
            # Score based on health goals
            if 'weight_loss' in health_goals:
                # Prefer high-calorie-burning exercises
                if item['calories_burned'] > 250:
                    score += 3
                if 'fat_burning' in item['tags']:
                    score += 2
                if item['category'] == 'cardio':
                    score += 1
            
            elif 'muscle_gain' in health_goals:
                # Prefer strength training
                if item['category'] == 'strength':
                    score += 3
                if 'muscle_building' in item['tags']:
                    score += 2
            
            elif 'general_health' in health_goals or not health_goals:
                # Prefer balanced mix of exercises
                if item['category'] in ['cardio', 'flexibility']:
                    score += 1
                if 'full_body' in item['tags']:
                    score += 2
            
            # Score based on activity level
            intensity_map = {
                'sedentary': ['low'],
                'light': ['low'],
                'moderate': ['low', 'medium'],
                'active': ['medium'],
                'very_active': ['medium', 'high']
            }
            
            preferred_intensities = intensity_map.get(activity_level, ['low', 'medium'])
            if item['intensity'] in preferred_intensities:
                score += 2
            
            # Add some randomness to avoid same recommendations every time
            score += random.uniform(0, 1)
            
            scored_items.append((item, score))
        
        # Sort by score (descending)
        scored_items.sort(key=lambda x: x[1], reverse=True)
        
        # Return only the items (without scores)
        return [item for item, _ in scored_items]
    
    def _rank_sleep_tips(self, sleep_tips, profile):
        """Rank sleep tips using content-based filtering"""
        # For this simple implementation, we'll just randomize the tips
        # In a real system, we would use more sophisticated algorithms
        
        # Create a copy of the list to avoid modifying the original
        tips_copy = sleep_tips.copy()
        
        # Shuffle the list
        random.shuffle(tips_copy)
        
        return tips_copy
    
    def get_food_items(self, category=None, tags=None):
        """Get food items with optional filters"""
        filtered_items = self.food_items
        
        if category:
            filtered_items = [item for item in filtered_items if item['category'] == category]
        
        if tags:
            filtered_items = [item for item in filtered_items if any(tag in item['tags'] for tag in tags)]
        
        return filtered_items
    
    def get_exercise_items(self, category=None, intensity=None, tags=None):
        """Get exercise items with optional filters"""
        filtered_items = self.exercise_items
        
        if category:
            filtered_items = [item for item in filtered_items if item['category'] == category]
        
        if intensity:
            filtered_items = [item for item in filtered_items if item['intensity'] == intensity]
        
        if tags:
            filtered_items = [item for item in filtered_items if any(tag in item['tags'] for tag in tags)]
        
        return filtered_items
    
    def get_sleep_tips(self, category=None, tags=None):
        """Get sleep tips with optional filters"""
        filtered_items = self.sleep_tips
        
        if category:
            filtered_items = [item for item in filtered_items if item['category'] == category]
        
        if tags:
            filtered_items = [item for item in filtered_items if any(tag in item['tags'] for tag in tags)]
        
        return filtered_items
