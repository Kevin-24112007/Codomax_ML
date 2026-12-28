import unittest
from student_grade_analyzer import calculate_performance

class TestGradeAnalyzer(unittest.TestCase):

    def test_total_and_average(self):
        subjects = [
            {"subject": "Maths", "marks": 85},
            {"subject": "Physics", "marks": 76},
            {"subject": "Python", "marks": 92}
        ]
        total, average, grade, result, failed = calculate_performance(subjects)
        self.assertEqual(total, 253)
        self.assertAlmostEqual(average, 84.33, places=2)
        self.assertEqual(grade, "A")
        self.assertEqual(result, "PASS")
        self.assertEqual(failed, [])

    def test_grade_A_plus(self):
        subjects = [
            {"subject": "Maths", "marks": 95},
            {"subject": "Physics", "marks": 92}
        ]
        total, average, grade, result, failed = calculate_performance(subjects)
        self.assertEqual(grade, "A+")
        self.assertEqual(result, "PASS")

    def test_grade_F(self):
        subjects = [
            {"subject": "Maths", "marks": 40},
            {"subject": "Physics", "marks": 45}
        ]
        total, average, grade, result, failed = calculate_performance(subjects)
        self.assertEqual(grade, "F")
        self.assertEqual(result, "PASS")

    def test_student_fails_if_subject_is_below_35(self):
        subjects = [
            {"subject": "Maths", "marks": 100},
            {"subject": "Physics", "marks": 100},
            {"subject": "Python", "marks": 20}
        ]
        total, average, grade, result, failed = calculate_performance(subjects)
        self.assertEqual(result, "FAIL")
        self.assertEqual(failed, ["Python"])


if __name__ == "__main__":
    unittest.main()