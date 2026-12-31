'''Why testing?

You already test code: you run it, print the result and check it by eye. That breaks down with 50 functions, because you won't recheck all of them after every change.

An automated test is code that checks your code. pytest is the most popular Python tool for this, because a test is just a function with a plain assert
'''

from main import get_weather, add, divide
import pytest

def test_get_weather():
    assert get_weather(21) == 'Hot'
    # assert get_weather(21) == 'Cold'      

def test_add():
    assert add(2, 3) == 5, "2 + 3 should be 5"
    assert add(-1, 1) == 0, "-1 + 1 should be 0"
    assert add(0, 0) == 1, "0 + 0 should be 0"

def test_divide():
    with pytest.raises(ValueError, match = "Can't divide by 0"):
        divide(10, 0)

