# Workout Tracker API

A Flask REST API for tracking workouts and the exercises in them. Built with Flask, SQLAlchemy, Flask-Migrate, and marshmallow.

Each workout can include many exercises, with reps, sets, or duration attached to each. Exercises are reusable across workouts.

## Installation

1. Clone the repo and go into it:

   git clone https://github.com/malukivictor/workout-app.git
   cd workout-app

2. Create and activate a virtual environment:

   python3 -m venv venv
   source venv/bin/activate

3. Install the packages:

   pip install -r requirements.txt

4. Set up the database:

   cd server
   flask --app app db upgrade head

5. Add the sample data (optional, rerun anytime to reset):

   python seed.py

## Running the app

From the server folder:

   python app.py

The API runs at http://localhost:5555

## Endpoints

- GET /workouts: list all workouts
- GET /workouts/<id>: show one workout with its exercises, reps, sets, and duration
- POST /workouts: create a workout
- DELETE /workouts/<id>: delete a workout and its workout exercises
- GET /exercises: list all exercises
- GET /exercises/<id>: show one exercise with its workouts
- POST /exercises: create an exercise
- DELETE /exercises/<id>: delete an exercise and its workout exercises
- POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises: add an exercise to a workout with reps, sets, or duration_seconds

## Validations

- Table constraints: exercise name is required, and workout duration, reps, and sets must be greater than 0.
- Model validations: exercise name cannot be blank, and workout duration must be positive.
- Schema validations: exercise name is 1 to 50 characters, workout duration is at least 1, and reps and sets are at least 1.
