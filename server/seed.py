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

    upper_body = Workout(date=date(2026, 12, 7), duration_minutes=8, notes="upper body")
    core_strength = Workout(date=date(2026, 12, 9), duration_minutes=8, notes="core strength")
    cardio = Workout(date=date(2026, 12, 11), duration_minutes=8, notes="cardio")

    db.session.add_all([upper_body, core_strength, cardio])
    db.session.commit()
    print("Workouts created.")

    workout_exercises = [
        WorkoutExercise(workout=upper_body, exercise=knuckle_pressups, reps=10, sets=4),
        WorkoutExercise(workout=upper_body, exercise=situps, reps=10, sets=4),
        WorkoutExercise(workout=core_strength, exercise=plank, reps=10, sets=4),
        WorkoutExercise(workout=core_strength, exercise=jump_rope, reps=10, sets=4),
        WorkoutExercise(workout=cardio, exercise=squats, reps=10, sets=4),
        WorkoutExercise(workout=cardio, exercise=knuckle_pressups, reps=10, sets=4),
    ]

    db.session.add_all(workout_exercises)
    db.session.commit()
    print("Workout exercises created.")
