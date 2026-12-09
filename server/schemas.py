from marshmallow import Schema, fields, validate

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    category = fields.Str()
    equipment_needed = fields.Bool()

    workouts = fields.List(
        fields.Nested("WorkoutSchema", exclude=("workout_exercises",)),
        dump_only=True,
    )

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date()
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1))
    notes = fields.Str()

    workout_exercises = fields.List(
        fields.Nested("WorkoutExerciseSchema", exclude=("workout_id",)),
        dump_only=True,
    )

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int()
    exercise_id = fields.Int()
    reps = fields.Int(validate=validate.Range(min=1))
    sets = fields.Int(validate=validate.Range(min=1))
    duration_seconds = fields.Int()

    exercise = fields.Nested("ExerciseSchema", exclude=("workouts",), dump_only=True)
