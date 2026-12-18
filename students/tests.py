from django.test import TestCase
from django.urls import reverse

from .models import Student


class AddStudentTests(TestCase):
    def test_add_student_page_renders_form(self):
        response = self.client.get(reverse('students:add'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Save Student')

    def test_valid_submission_creates_student(self):
        response = self.client.post(
            reverse('students:add'),
            {
                'roll_number': 'S1001',
                'student_name': 'Asha Kumar',
                'age': '20',
                'gender': 'Female',
                'department': 'Science',
                'email': 'asha@example.com',
                'phone': '5551234567',
                'marks': '87.50',
            },
        )

        self.assertRedirects(response, reverse('students:add'))
        self.assertEqual(Student.objects.count(), 1)
        self.assertEqual(Student.objects.get().roll_number, 'S1001')

    def test_invalid_submission_does_not_create_student(self):
        response = self.client.post(
            reverse('students:add'),
            {
                'roll_number': '',
                'student_name': 'Asha Kumar',
                'age': '20',
                'gender': 'Female',
                'department': 'Science',
                'email': 'asha@example.com',
                'phone': '5551234567',
                'marks': '87.50',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 0)

