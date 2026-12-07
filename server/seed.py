from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()
    print("Cleared the old workout data...")

    knuckle_pressups = Exercise(name="knuckle press-ups", category="strength", equipment_needed=False)
    squats = Exercise(name="squats", category="strength", equipment_needed=False)
    situps = Exercise(name="sit-ups", category="core", equipment_needed=False)
    plank = Exercise(name="plank", category="core", equipment_needed=False)
    jump_rope = Exercise(name="jump rope", category="cardio", equipment_needed=True)

    db.session.add_all([knuckle_pressups, squats, situps, plank, jump_rope])
    db.session.commit()
    print("Exercises created.")