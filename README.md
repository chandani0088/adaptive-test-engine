# AI Driven Adaptive Diagnostic Engine

This project implements a 1D Adaptive Testing System.

The system dynamically selects questions based on the
student's previous answers to estimate their ability level.

Tech Stack

Python
FastAPI
MongoDB
OpenAI API

Features

Adaptive question difficulty
Ability score estimation using IRT
MongoDB based question storage
AI generated personalized study plan

API Endpoints

GET /start-test

Starts a new test session

POST /submit-answer

Submit answer and get next adaptive question

POST /generate-plan

Generate AI based study plan

Run the Project

pip install -r requirements.txt

uvicorn app.main:app --reload