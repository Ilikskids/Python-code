from student import *

def test_student_id_is_integer():
    result = get_student_id(2)
    assert isinstance(result, int) # Use an assertion method

# insert a test here for the finding the correct student for id 300
def test_student_name_for_id():
    assert get_student_name_for_id(300) == 'Jill'
# insert a test here for returning "Not Found" for student with id 800
def test_student_id_not_found():
    assert get_student_name_for_id(800)=="Not Found"
# insert a test here for finding the correct student name for array position 0
def test_student_name_for_array_pos(): 
    assert get_student_name(0)=="Fred"