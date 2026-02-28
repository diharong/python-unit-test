# pytest 에는 규칙이 있음
# 파일이름도 test_ 로 시작해야함
# 함수이름도 test_ 로 시작해야함

import pytest
from calculator import add,divide

def test_add():
    assert add(2,3) == 5

def test_divide():
    assert divide(10,2) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)