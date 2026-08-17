from django.contrib.auth.models import User
from django.test import TestCase


class UserApiDetailsTests(TestCase):
    def test_current_user_requires_authentication(self):
        response = self.client.get('/api/user/')

        self.assertEqual(response.status_code, 401)
        self.assertIn('detail', response.json())

    def test_current_user_includes_details_and_added_movies(self):
        user = User.objects.create_user(username='alice', password='secret123')
        user.media_set.create(title='Inception', type='MOVIE', status='WATCHED', rating=5)

        self.client.login(username='alice', password='secret123')
        response = self.client.get('/api/user/')

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['username'], 'alice')
        self.assertEqual(data['user']['username'], 'alice')
        self.assertEqual(data['user']['id'], user.id)
        self.assertEqual(data['added_movies_count'], 1)
        self.assertEqual(len(data['added_movies']), 1)
        self.assertEqual(data['added_movies'][0]['title'], 'Inception')

    def test_register_user_includes_details_and_added_movies(self):
        response = self.client.post('/api/register/', {'username': 'bob', 'password': 'secret123'})

        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data['username'], 'bob')
        self.assertEqual(data['user']['username'], 'bob')
        self.assertEqual(data['added_movies_count'], 4)
        self.assertEqual(len(data['added_movies']), 4)

    def test_login_and_logout_clear_session_state(self):
        response = self.client.post('/api/login/', {'username': 'user', 'password': 'user123'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.wsgi_request.user.is_authenticated)

        logout_response = self.client.post('/api/logout/')
        self.assertEqual(logout_response.status_code, 200)
        self.assertFalse(logout_response.wsgi_request.user.is_authenticated)
