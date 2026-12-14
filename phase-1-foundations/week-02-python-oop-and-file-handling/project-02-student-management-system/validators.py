class ValidationError(Exception):
    # Our own error type: it means 'the user typed something invalid'
    pass


def validate_name(name):
    name = str(name).strip()
    if len(name) < 2:
        raise ValidationError('Name must be at least 2 characters long.')
    if not all(ch.isalpha() or ch in ' .-' for ch in name):
        raise ValidationError('Name can contain only letters, spaces, dots and hyphens.')
    return name.title()


def validate_age(age):
    try:
        age = int(age)
    except ValueError:
        raise ValidationError('Age must be a whole number.')
    if age < 15 or age > 60:
        raise ValidationError('Age must be between 15 and 60.')
    return age


def validate_email(email):
    email = str(email).strip().lower()
    if ' ' in email or email.count('@') != 1:
        raise ValidationError('Email must contain exactly one @ and no spaces.')
    local, domain = email.split('@')
    if not local or '.' not in domain or domain.startswith('.') or domain.endswith('.'):
        raise ValidationError('Email looks incomplete (example: ali@gmail.com).')
    return email


def validate_roll_number(roll_number):
    roll_number = str(roll_number).strip().upper()
    if not 3 <= len(roll_number) <= 15:
        raise ValidationError('Roll number must be 3 to 15 characters long.')
    if not all(ch.isalnum() or ch == '-' for ch in roll_number):
        raise ValidationError('Roll number can contain only letters, digits and hyphens.')
    return roll_number


def validate_course(course):
    course = str(course).strip()
    if len(course) < 2:
        raise ValidationError('Course must be at least 2 characters long.')
    return course


def validate_gpa(gpa):
    try:
        gpa = float(gpa)
    except ValueError:
        raise ValidationError('GPA must be a number.')
    if not 0.0 <= gpa <= 4.0:
        raise ValidationError('GPA must be between 0.0 and 4.0.')
    return round(gpa, 2)


