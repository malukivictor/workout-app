from flask import Flask, make_response, request
from marshmallow import ValidationError
from flask_migrate import Migrate

from models import *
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
    return make_response({"message": f"show exercise {id}"}, 200)

@app.route("/exercises", methods=["POST"])
def create_exercise():
    return make_response({"message": "create exercise"}, 201)

@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    return make_response({"message": f"delete exercise {id}"}, 200)

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"],
)
def add_exercise_to_workout(workout_id, exercise_id):
    return make_response(
        {"message": f"add exercise {exercise_id} to workout {workout_id}"}, 201
    )


if __name__ == "__main__":
    app.run(port=5555, debug=True)
