from student import student_details

def test_student_details():
    result = student_details("Sujnyani", "01FE25ICA057", "KLE Tech", "Hubli")
    assert result == ("Sujnyani", "01FE25ICA057", "KLE Tech", "Hubli")