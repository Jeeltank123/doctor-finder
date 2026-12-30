from rest_framework.test import APITestCase

from .models import Doctor

URL = '/api/doctors/'
DATA = {'name': 'Dr. Asha Patel', 'specialization': 'Cardiology', 'city': 'Surat'}


class DoctorAPITests(APITestCase):
    def test_create_returns_201(self):
        response = self.client.post(URL, DATA, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['name'], DATA['name'])

    def test_invalid_name_returns_400(self):
        response = self.client.post(URL, {**DATA, 'name': 'A1'}, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Doctor.objects.count(), 0)

    def test_pagination_and_ordering(self):
        for name in ['Amit', 'Zara', 'Meera']:
            Doctor.objects.create(**{**DATA, 'name': name})
        response = self.client.get(URL + '?ordering=-name&limit=2')
        self.assertEqual(response.data['count'], 3)
        self.assertEqual([d['name'] for d in response.data['results']], ['Zara', 'Meera'])

    def test_update_and_delete(self):
        doctor = Doctor.objects.create(**DATA)
        detail = f'{URL}{doctor.pk}/'
        response = self.client.patch(detail, {'city': 'Ahmedabad'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.delete(detail).status_code, 204)
