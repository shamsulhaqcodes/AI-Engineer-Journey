from manager import StudentManager, StudentNotFoundError
from storage import JsonStorage
from student import Student
from validators import (
    ValidationError,
    validate_name,
    validate_age,
    validate_email,
    validate_roll_number,
    validate_course,
    validate_gpa,
)

MENU = '''
===== Student Management System =====
1. Add student
2. View all students
3. Search by name
4. Update student
5. Delete student
6. Statistics
0. Exit
'''

HEADER = (
    'Roll No'.ljust(12) + 'Name'.ljust(22) + 'Age'.ljust(6) + 'Course'.ljust(14) + 'GPA'
)


def ask(prompt, validator):
    # Keep asking until the user types something valid
    while True:
        try:
            return validator(input(prompt))
        except ValidationError as error:
            print(f'  Invalid: {error}')


def print_students(students):
    if not students:
        print('No students found.')
        return
    print(HEADER)
    print('-' * 60)
    for student in students:
        print(student)


def add_student(manager):
    print('--- Add a new student ---')
    roll_number = ask('Roll number: ', validate_roll_number)
    if manager.exists(roll_number):
        print('That roll number already exists.')
        return
    name = ask('Name: ', validate_name)
    age = ask('Age: ', validate_age)
    email = ask('Email: ', validate_email)
    course = ask('Course: ', validate_course)
    gpa = ask('GPA (0.0 - 4.0): ', validate_gpa)
    manager.add_student(Student(roll_number, name, age, email, course, gpa))
    print('Student added successfully.')


def view_all(manager):
    print_students(manager.list_students())


def search_students(manager):
    text = input('Search name: ')
    print_students(manager.search_by_name(text))


def update_student(manager):
    roll_number = input('Roll number to update: ')
    try:
        print(manager.get_student(roll_number))
        field = input('Field to change (name/age/email/course/gpa): ').strip().lower()
        new_value = input(f'New {field}: ')
        manager.update_student(roll_number, field, new_value)
        print('Student updated.')
    except (ValidationError, StudentNotFoundError) as error:
        print(f'Error: {error}')


def delete_student(manager):
    roll_number = input('Roll number to delete: ')
    try:
        student = manager.get_student(roll_number)
        confirm = input(f'Delete {student.name}? (y/n): ').strip().lower()
        if confirm == 'y':
            manager.delete_student(roll_number)
            print('Student deleted.')
        else:
            print('Cancelled.')
    except (ValidationError, StudentNotFoundError) as error:
        print(f'Error: {error}')


def show_statistics(manager):
    stats = manager.statistics()
    if stats is None:
        print('No data yet.')
        return
    top = stats['top_student']
    print('Total students :', stats['total'])
    print('Average GPA    :', stats['average_gpa'])
    print('Average age    :', stats['average_age'])
    print('Top student    :', top.name, '-', top.gpa)
    print('Students per course:')
    for course, count in stats['per_course'].items():
        print('  ', course, ':', count)


def main():
    manager = StudentManager(JsonStorage())
    actions = {
        '1': add_student,
        '2': view_all,
        '3': search_students,
        '4': update_student,
        '5': delete_student,
        '6': show_statistics,
    }
    while True:
        print(MENU)
        choice = input('Choose an option: ').strip()
        if choice == '0':
            print('Goodbye!')
            break
        action = actions.get(choice)
        if action is None:
            print('Please choose a number from the menu.')
        else:
            action(manager)


if __name__ == '__main__':
    main()

