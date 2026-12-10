from flask import Flask, make_response, request
from marshmallow import ValidationError
from flask_migrate import Migrate

from models import db, Exercise, Workout, WorkoutExercise
from schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)

db.init_app(app)

#routes definition here
@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return make_response(WorkoutSchema(many=True, exclude=("workout_exercises",)).dump(workouts), 200)

@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response({"error": "Workout not found"}, 404)
    return make_response(WorkoutSchema().dump(workout), 200)

@app.route("/workouts", methods=["POST"])
def create_workout():
    try:
        data = WorkoutSchema().load(request.get_json())
        workout = Workout(**data)
    except ValidationError as err:
        return make_response({"errors": err.messages}, 400)
    except ValueError as err:
        return make_response({"errors": [str(err)]}, 400)

    db.session.add(workout)
    db.session.commit()
    return make_response(WorkoutSchema().dump(workout), 201)

@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response({"error": "Workout not found"}, 404)

    db.session.delete(workout)
    db.session.commit()
    return make_response({}, 204)

@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return make_response(ExerciseSchema(many=True, exclude=("workouts",)).dump(exercises), 200)

@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response({"error": "Exercise not found"}, 404)
    return make_response(ExerciseSchema().dump(exercise), 200)

@app.route("/exercises", methods=["POST"])
def create_exercise():
    try:
        data = ExerciseSchema().load(request.get_json())
        exercise = Exercise(**data)
    except ValidationError as err:
        return make_response({"errors": err.messages}, 400)
    except ValueError as err:
        return make_response({"errors": [str(err)]}, 400)

    db.session.add(exercise)
    db.session.commit()
    return make_response(ExerciseSchema().dump(exercise), 201)

@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response({"error": "Exercise not found"}, 404)

    db.session.delete(exercise)
    db.session.commit()
    return make_response({}, 204)

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"],
)
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)
    if not workout:
        return make_response({"error": "Workout not found"}, 404)
    if not exercise:
        return make_response({"error": "Exercise not found"}, 404)

    try:
        data = WorkoutExerciseSchema(
            exclude=("workout_id", "exercise_id")
        ).load(request.get_json())
        workout_exercise = WorkoutExercise(
            workout=workout, exercise=exercise, **data
        )
    except ValidationError as err:
        return make_response({"errors": err.messages}, 400)

    db.session.add(workout_exercise)
    db.session.commit()
    return make_response(WorkoutExerciseSchema().dump(workout_exercise), 201)


if __name__ == "__main__":
    app.run(port=5555, debug=True)
