@echo off
echo Starting Healthy Lifestyle Recommender Backend...
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
pause
