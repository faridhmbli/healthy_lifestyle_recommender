# Corrected user_profile.py
from uuid import uuid4
import json
import os
from datetime import datetime

# Define the base directory for profile data storage within the container
# This path corresponds to the volume mount `- ./backend/data:/app/data` in docker-compose.yml
PROFILES_BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'backend', 'data', 'profiles')

class UserProfile:
    """Model for user profile data"""

    def __init__(self, profile_id=None, session_id=None, age=None, gender=None,
                 height=None, weight=None, activity_level=None, health_goals=None,
                 dietary_preferences=None, health_conditions=None, allergies=None,
                 created_at=None, updated_at=None):
        self.profile_id = profile_id
        self.session_id = session_id or str(uuid4())
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.activity_level = activity_level
        self.health_goals = health_goals
        self.dietary_preferences = dietary_preferences
        # Ensure optional list fields are handled correctly (initialize as empty list if None)
        self.health_conditions = health_conditions if health_conditions is not None else []
        self.allergies = allergies if allergies is not None else []
        # Use ISO format for timestamps
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.updated_at = updated_at or datetime.utcnow().isoformat()

    @classmethod
    def from_dict(cls, data):
        """Create a UserProfile instance from dictionary data"""
        return cls(
            profile_id=data.get('profile_id'),
            session_id=data.get('session_id'),
            age=data.get('age'),
            gender=data.get('gender'),
            height=data.get('height'),
            weight=data.get('weight'),
            activity_level=data.get('activity_level'),
            health_goals=data.get('health_goals'),
            dietary_preferences=data.get('dietary_preferences'),
            # Ensure lists are loaded correctly
            health_conditions=data.get('health_conditions', []),
            allergies=data.get('allergies', []),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )

    def to_dict(self):
        """Convert UserProfile instance to dictionary"""
        return {
            'profile_id': self.profile_id,
            'session_id': self.session_id,
            'age': self.age,
            'gender': self.gender,
            'height': self.height,
            'weight': self.weight,
            'activity_level': self.activity_level,
            'health_goals': self.health_goals,
            'dietary_preferences': self.dietary_preferences,
            'health_conditions': self.health_conditions,
            'allergies': self.allergies,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def save(self):
        """Save user profile to JSON file"""
        # Use the defined base directory
        profiles_dir = PROFILES_BASE_DIR
        os.makedirs(profiles_dir, exist_ok=True)

        # Update the updated_at timestamp before saving
        self.updated_at = datetime.utcnow().isoformat()

        # Save profile to JSON file
        profile_path = os.path.join(profiles_dir, f"{self.session_id}.json")
        try:
            with open(profile_path, 'w') as f:
                json.dump(self.to_dict(), f, indent=2)
            print(f"Profile saved successfully to {profile_path}") # Added for debugging
            return self.session_id
        except IOError as e:
            print(f"Error saving profile to {profile_path}: {e}") # Added for debugging
            # Re-raise the exception or handle it appropriately
            raise IOError(f"Could not write profile file: {e}")
        except Exception as e:
            print(f"An unexpected error occurred during save: {e}") # Added for debugging
            raise

    @classmethod
    def load(cls, session_id):
        """Load user profile from JSON file"""
        # Use the defined base directory
        profiles_dir = PROFILES_BASE_DIR
        profile_path = os.path.join(profiles_dir, f"{session_id}.json")

        if not os.path.exists(profile_path):
            print(f"Profile file not found: {profile_path}") # Added for debugging
            return None

        try:
            with open(profile_path, 'r') as f:
                data = json.load(f)
            return cls.from_dict(data)
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON from {profile_path}: {e}") # Added for debugging
            return None # Or handle corrupted file
        except Exception as e:
            print(f"An unexpected error occurred during load: {e}") # Added for debugging
            return None

