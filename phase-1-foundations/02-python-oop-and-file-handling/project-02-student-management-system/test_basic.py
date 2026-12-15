from student import Student
from validators import (
    ValidationError,
    validate_age,
    validate_email,
    validate_gpa,
    validate_name,
)


def expect_error(function, value):
    try:
        function(value)
    except ValidationError:
        return  # good: it failed as expected
    raise AssertionError(f'{function.__name__}({value!r}) should have failed')


def run_tests():
    # Good input is cleaned correctly
    assert validate_name('  ali khan ') == 'Ali Khan'
    assert validate_age('20') == 20
    assert validate_email(' ALI@Gmail.com ') == 'ali@gmail.com'
    assert validate_gpa('3.456') == 3.46

    # Bad input is rejected
    expect_error(validate_age, 'abc')
    expect_error(validate_age, '5')
    expect_error(validate_email, 'ali.gmail.com')
    expect_error(validate_gpa, '5')
    expect_error(validate_name, 'A')

    # Student survives the dict round trip (this is what JSON saving relies on)
    student = Student('cs-101', 'sara ahmed', 20, 'sara@mail.com', 'BSCS', 3.5)
    assert student.roll_number == 'CS-101'
    copy = Student.from_dict(student.to_dict())
    assert copy.to_dict() == student.to_dict()

    print('All tests passed.')


run_tests()
