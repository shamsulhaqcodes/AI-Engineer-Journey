from validators import (
    ValidationError,
    validate_name,
    validate_age,
    validate_email,
    validate_roll_number,
    validate_course,
    validate_gpa,
)


class Student:
    # Class-level data, shared by all students
    VALIDATORS = {
        'name': validate_name,
        'age': validate_age,
        'email': validate_email,
        'course': validate_course,
        'gpa': validate_gpa,
    }
    EDITABLE_FIELDS = ('name', 'age', 'email', 'course', 'gpa')

    def __init__(self, roll_number, name, age, email, course, gpa=0.0):
        self.roll_number = validate_roll_number(roll_number)
        self.name = validate_name(name)
        self.age = validate_age(age)
        self.email = validate_email(email)
        self.course = validate_course(course)
        self.gpa = validate_gpa(gpa)

    def update_field(self, field, raw_value):
        if field not in self.EDITABLE_FIELDS:
            raise ValidationError(f'You cannot edit {field}. Choose from: ' + ', '.join(self.EDITABLE_FIELDS))
        # Validate first; only then change the object
        setattr(self, field, self.VALIDATORS[field](raw_value))

    def to_dict(self):
        return {
            'roll_number': self.roll_number,
            'name': self.name,
            'age': self.age,
            'email': self.email,
            'course': self.course,
            'gpa': self.gpa,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    def __str__(self):
        return (
            self.roll_number.ljust(12)
            + self.name.ljust(22)
            + str(self.age).ljust(6)
            + self.course.ljust(14)
            + f'{self.gpa:.2f}'
        )

    # __str__ controls what print(student) shows. .ljust(12) pads text to 12 characters so columns line up.