from student import Student
from validators import ValidationError, validate_roll_number


class StudentNotFoundError(Exception):
    pass


class StudentManager:
    def __init__(self, storage):
        self.storage = storage
        self.students = {}  # {roll_number: Student}
        self._load()

    # ---------- private helpers (the underscore means 'internal use') ----------
    def _load(self):
        for record in self.storage.load():
            try:
                student = Student.from_dict(record)
            except (ValidationError, TypeError):
                print(f'Skipping invalid record: {record}')
                continue
            self.students[student.roll_number] = student

    def _save(self):
        records = [student.to_dict() for student in self.students.values()]
        self.storage.save(records)

    # ---------- features ----------
    def exists(self, roll_number):
        return roll_number in self.students

    def add_student(self, student):
        if self.exists(student.roll_number):
            raise ValidationError(f'Roll number {student.roll_number} already exists.')
        self.students[student.roll_number] = student
        self._save()

    def get_student(self, roll_number):
        roll_number = validate_roll_number(roll_number)
        if roll_number not in self.students:
            raise StudentNotFoundError(f'No student with roll number {roll_number}.')
        return self.students[roll_number]

    def search_by_name(self, text):
        text = text.strip().lower()
        return [s for s in self.students.values() if text in s.name.lower()]

    def list_students(self, sort_by='roll_number'):
        return sorted(self.students.values(), key=lambda s: getattr(s, sort_by))

    def update_student(self, roll_number, field, raw_value):
        student = self.get_student(roll_number)
        student.update_field(field, raw_value)
        self._save()

    def delete_student(self, roll_number):
        student = self.get_student(roll_number)
        del self.students[student.roll_number]
        self._save()

    def statistics(self):
        if not self.students:
            return None
        students = list(self.students.values())
        total = len(students)
        per_course = {}
        for s in students:
            per_course[s.course] = per_course.get(s.course, 0) + 1
        return {
            'total': total,
            'average_gpa': round(sum(s.gpa for s in students) / total, 2),
            'average_age': round(sum(s.age for s in students) / total, 1),
            'top_student': max(students, key=lambda s: s.gpa),
            'per_course': per_course,
        }

    