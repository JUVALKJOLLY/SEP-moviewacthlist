#!/usr/bin/env python
"""
Test the login flow the same way the React app will - with JSON encoding
and proper content-type headers.
"""
import django
import os
import json
import sys

# Configure Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movies_backend.settings')
django.setup()

from django.test import TestCase, Client
from django.contrib.auth.models import User
from watchlist_app.models import Media

# Test using the test client with JSON
print("=" * 60)
print("Testing login flow with DRF/Django test client")
print("=" * 60)

class LoginTest(TestCase):
    def test_login_json(self):
        """Test login endpoint with JSON payload"""
        c = Client(enforce_csrf_checks=False)
        
        print("\n1. Testing JSON Login...")
        # Try JSON POST
        response = c.post(
            '/api/login/',
            data=json.dumps({'username': 'user', 'password': 'user123'}),
            content_type='application/json'
        )
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"   User: {data.get('username')}")
                print(f"   Media Count: {data.get('added_movies_count')}")
                print(f"   ✓ JSON Login successful")
            except Exception as e:
                print(f"   Error parsing response: {e}")
                print(f"   Response: {response.content}")
        else:
            print(f"   Status code: {response.status_code}")
            print(f"   Response: {response.content[:500]}")
            if hasattr(response, '_resource_closers'):
                try:
                    print(f"   Detailed: {response.json()}")
                except:
                    pass
    
    def test_login_form(self):
        """Test login endpoint with form data"""
        c = Client(enforce_csrf_checks=False)
        
        print("\n2. Testing Form Login...")
        response = c.post('/api/login/', {'username': 'user', 'password': 'user123'})
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"   User: {data.get('username')}")
                print(f"   Media Count: {data.get('added_movies_count')}")
                print(f"   ✓ Form Login successful")
            except Exception as e:
                print(f"   Error parsing response: {e}")
        else:
            print(f"   Status code: {response.status_code}")
            print(f"   Response: {response.content[:500]}")
    
    def test_logout(self):
        """Test logout endpoint"""
        c = Client(enforce_csrf_checks=False)
        
        print("\n3. Testing Logout...")
        # First login
        c.post(
            '/api/login/',
            data=json.dumps({'username': 'user', 'password': 'user123'}),
            content_type='application/json'
        )
        
        # Then logout
        response = c.post('/api/logout/')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"   Message: {data.get('detail')}")
                print(f"   ✓ Logout successful")
            except Exception as e:
                print(f"   Error parsing response: {e}")
        else:
            print(f"   Status code: {response.status_code}")
            print(f"   Response: {response.content[:500]}")
    
    def test_user_endpoint(self):
        """Test getting current user"""
        c = Client(enforce_csrf_checks=False)
        
        print("\n4. Testing Current User Endpoint...")
        response = c.get('/api/user/')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"   User: {data.get('username')}")
                print(f"   ✓ User endpoint successful")
            except Exception as e:
                print(f"   Error parsing response: {e}")
        else:
            print(f"   Status code: {response.status_code}")
            print(f"   Response: {response.content[:500]}")

# Run test
test = LoginTest()
test._pre_setup()
try:
    test.test_user_endpoint()
    test.test_login_json()
    test.test_logout()
    test.test_login_form()
finally:
    test._post_teardown()

print("\n" + "=" * 60)
