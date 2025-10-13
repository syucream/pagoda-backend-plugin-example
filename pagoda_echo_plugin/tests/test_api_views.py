"""
Tests for EchoPlugin API views

Tests the behavior of all API endpoints including:
- Echo view (GET/POST)
- Status view
- Test view
- Authentication and permissions
- Error handling
"""

import unittest
from unittest.mock import Mock

from django.test import RequestFactory, TestCase
from pagoda_echo_plugin.api_v2.views import EchoView, StatusView, TestView
from rest_framework import status


class TestEchoView(TestCase):
    """Test cases for EchoView"""

    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
        self.view = EchoView.as_view()

    def test_get_with_query_params(self):
        """Test GET request with query parameters"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/echo/?foo=bar&test=123")
        request.user = Mock()
        request.user.username = "test_user"
        request.user.is_authenticated = True

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("echo", response.data)
        self.assertEqual(response.data["echo"]["method"], "GET")
        self.assertIn("query_params", response.data["echo"])
        self.assertEqual(response.data["echo"]["query_params"]["foo"], ["bar"])
        self.assertEqual(response.data["echo"]["query_params"]["test"], ["123"])

    def test_get_without_query_params(self):
        """Test GET request without query parameters"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/echo/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("echo", response.data)
        self.assertEqual(response.data["echo"]["method"], "GET")
        self.assertEqual(response.data["echo"]["query_params"], {})

    def test_get_response_structure(self):
        """Test GET response has correct structure"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/echo/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        # Check required fields
        self.assertIn("echo", response.data)
        self.assertIn("plugin", response.data)
        self.assertIn("user", response.data)
        self.assertIn("timestamp", response.data)

        # Check plugin info
        plugin = response.data["plugin"]
        self.assertEqual(plugin["id"], "echo-plugin")
        self.assertEqual(plugin["name"], "Echo Plugin")
        self.assertEqual(plugin["version"], "1.0.0")

    def test_post_with_json_data(self):
        """Test POST request with JSON data"""
        test_data = {"message": "Hello", "value": 42, "nested": {"key": "value"}}
        request = self.factory.post(
            "/api/v2/plugins/echo-plugin/echo/", data=test_data, content_type="application/json"
        )
        request.user = Mock()
        request.user.username = "test_user"
        request.user.is_authenticated = True

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("echo", response.data)
        self.assertEqual(response.data["echo"]["method"], "POST")
        self.assertEqual(response.data["echo"]["data"], test_data)

    def test_post_with_empty_data(self):
        """Test POST request with empty data"""
        request = self.factory.post(
            "/api/v2/plugins/echo-plugin/echo/", data={}, content_type="application/json"
        )
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["echo"]["data"], {})

    def test_post_with_array_data(self):
        """Test POST request with array data"""
        test_data = [1, 2, 3, "test", {"key": "value"}]
        request = self.factory.post(
            "/api/v2/plugins/echo-plugin/echo/", data=test_data, content_type="application/json"
        )
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["echo"]["data"], test_data)

    def test_user_info_authenticated(self):
        """Test that user info is correctly returned for authenticated user"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/echo/")
        request.user = Mock()
        request.user.username = "test_user"
        request.user.is_authenticated = True

        response = self.view(request)

        self.assertEqual(response.data["user"]["username"], "test_user")
        self.assertTrue(response.data["user"]["is_authenticated"])

    def test_user_info_anonymous(self):
        """Test that user info is correctly returned for anonymous user"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/echo/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.data["user"]["username"], "anonymous")
        self.assertFalse(response.data["user"]["is_authenticated"])


class TestStatusView(TestCase):
    """Test cases for StatusView"""

    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
        self.view = StatusView.as_view()

    def test_status_response(self):
        """Test status endpoint returns correct information"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/status/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Check plugin info
        plugin = response.data["plugin"]
        self.assertEqual(plugin["id"], "echo-plugin")
        self.assertEqual(plugin["name"], "Echo Plugin")
        self.assertEqual(plugin["version"], "1.0.0")
        self.assertEqual(plugin["status"], "active")
        self.assertEqual(plugin["author"], "Pagoda Development Team")

        # Check system info
        system = response.data["system"]
        self.assertEqual(system["django_app"], "pagoda_echo_plugin")
        self.assertEqual(system["package_name"], "pagoda-echo-plugin")
        self.assertIn("endpoints", system)
        self.assertIsInstance(system["endpoints"], list)

    def test_status_endpoints_list(self):
        """Test that status returns list of available endpoints"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/status/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        endpoints = response.data["system"]["endpoints"]
        self.assertGreater(len(endpoints), 0)
        self.assertIn("/api/v2/plugins/echo-plugin/echo/", endpoints)
        self.assertIn("/api/v2/plugins/echo-plugin/status/", endpoints)
        self.assertIn("/api/v2/plugins/echo-plugin/test/", endpoints)


class TestTestView(TestCase):
    """Test cases for TestView (authentication-free endpoint)"""

    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
        self.view = TestView.as_view()

    def test_test_endpoint_without_auth(self):
        """Test that test endpoint works without authentication"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/test/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("message", response.data)
        self.assertEqual(response.data["message"], "Echo Plugin is working!")
        self.assertEqual(response.data["test"], "no-auth")

    def test_test_endpoint_response_structure(self):
        """Test test endpoint response structure"""
        request = self.factory.get("/api/v2/plugins/echo-plugin/test/")
        request.user = Mock()
        request.user.is_authenticated = False

        response = self.view(request)

        # Check required fields
        self.assertIn("message", response.data)
        self.assertIn("plugin", response.data)
        self.assertIn("test", response.data)
        self.assertIn("user", response.data)

        # Check plugin info
        plugin = response.data["plugin"]
        self.assertEqual(plugin["id"], "echo-plugin")
        self.assertEqual(plugin["name"], "Echo Plugin")
        self.assertEqual(plugin["version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
