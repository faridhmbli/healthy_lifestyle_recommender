# API Documentation - Healthy Lifestyle Recommender

## Overview
This document provides comprehensive documentation for the Healthy Lifestyle Recommender API. The API allows clients to create user profiles, retrieve profiles, and generate personalized health recommendations based on user data.

## Base URL
```
http://backend:5000
```

## Authentication
No authentication is required for this version of the API. User profiles are identified by session IDs.

## Endpoints

### Health Check
```
GET /api/health
```
Checks if the API is running properly.

**Response:**
```json
{
  "status": "success",
  "message": "API is healthy",
  "version": "1.0.0"
}
```

### Create Profile
```
POST /api/profiles
```
Creates a new user profile and returns a session ID.

**Request Body:**
```json
{
  "age": 30,
  "gender": "female",
  "height": 165,
  "weight": 65,
  "activity_level": "moderate",
  "health_goals": "weight_loss",
  "dietary_preferences": "omnivore",
  "health_conditions": ["diabetes", "hypertension"],
  "allergies": ["peanuts", "shellfish"]
}
```

**Required Fields:**
- age (number): User's age (18-100)
- gender (string): User's gender (male, female, other)
- height (number): User's height in cm (100-250)
- weight (number): User's weight in kg (30-200)
- activity_level (string): User's activity level (sedentary, light, moderate, active, very_active)
- health_goals (string): User's health goals (weight_loss, muscle_gain, general_health, fitness, stress_reduction)
- dietary_preferences (string): User's dietary preferences (omnivore, vegetarian, vegan, pescatarian, keto, paleo, low_carb)

**Optional Fields:**
- health_conditions (array): User's health conditions
- allergies (array): User's food allergies

**Response:**
```json
{
  "status": "success",
  "session_id": "hlr_1234567890abcdef"
}
```

### Get Profile
```
GET /api/profiles/{session_id}
```
Retrieves a user profile by session ID.

**Parameters:**
- session_id (path): The session ID returned when creating a profile

**Response:**
```json
{
  "status": "success",
  "profile": {
    "age": 30,
    "gender": "female",
    "height": 165,
    "weight": 65,
    "activity_level": "moderate",
    "health_goals": "weight_loss",
    "dietary_preferences": "omnivore",
    "health_conditions": ["diabetes", "hypertension"],
    "allergies": ["peanuts", "shellfish"]
  }
}
```

### Get Recommendations
```
POST /api/recommendations
```
Generates personalized recommendations based on a user profile.

**Request Body (with session ID):**
```json
{
  "session_id": "hlr_1234567890abcdef"
}
```

**Request Body (with profile data):**
```json
{
  "profile_data": {
    "age": 30,
    "gender": "female",
    "height": 165,
    "weight": 65,
    "activity_level": "moderate",
    "health_goals": "weight_loss",
    "dietary_preferences": "omnivore",
    "health_conditions": ["diabetes", "hypertension"],
    "allergies": ["peanuts", "shellfish"]
  }
}
```

**Response:**
```json
{
  "status": "success",
  "recommendations": {
    "food": [...],
    "exercise": [...],
    "sleep": [...]
  }
}
```

### Get Food Items
```
GET /api/food
```
Retrieves food items with optional filters.

**Query Parameters:**
- category (optional): Filter by food category
- tags (optional): Filter by comma-separated tags

**Response:**
```json
{
  "status": "success",
  "food_items": [...]
}
```

### Get Exercise Items
```
GET /api/exercises
```
Retrieves exercise items with optional filters.

**Query Parameters:**
- category (optional): Filter by exercise category
- intensity (optional): Filter by exercise intensity
- tags (optional): Filter by comma-separated tags

**Response:**
```json
{
  "status": "success",
  "exercise_items": [...]
}
```

### Get Sleep Tips
```
GET /api/sleep-tips
```
Retrieves sleep tips with optional filters.

**Query Parameters:**
- category (optional): Filter by sleep tip category
- tags (optional): Filter by comma-separated tags

**Response:**
```json
{
  "status": "success",
  "sleep_tips": [...]
}
```

## Error Handling
All endpoints return a standardized error response:

```json
{
  "status": "error",
  "message": "Error message describing what went wrong"
}
```

Common HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request
- 404: Not Found
- 500: Internal Server Error

## Rate Limiting
There are currently no rate limits implemented for this API.

## Data Persistence
User profiles are stored in JSON files on the server and persist between sessions. Data is stored in the `/app/data` directory within the backend container.
