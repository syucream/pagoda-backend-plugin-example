"""
Tests for EchoPlugin class

Tests the basic functionality of the EchoPlugin including:
- Plugin initialization and metadata
- Plugin information retrieval
"""

import unittest
from unittest.mock import patch

from pagoda_echo_plugin.plugin import EchoPlugin


class TestEchoPlugin(unittest.TestCase):
    """Test cases for EchoPlugin class"""

    def setUp(self):
        """Set up test fixtures"""
        self.plugin = EchoPlugin()

    def test_plugin_metadata(self):
        """Test plugin metadata is correctly defined"""
        self.assertEqual(self.plugin.id, "echo-plugin")
        self.assertEqual(self.plugin.name, "Echo Plugin")
        self.assertEqual(self.plugin.version, "1.0.0")
        self.assertEqual(self.plugin.description, "A simple plugin that echoes back request data")
        self.assertEqual(self.plugin.author, "Pagoda Development Team")

    def test_plugin_django_apps(self):
        """Test Django apps configuration"""
        self.assertEqual(self.plugin.django_apps, ["pagoda_echo_plugin"])

    def test_plugin_api_v2_patterns(self):
        """Test API v2 patterns configuration"""
        self.assertEqual(self.plugin.api_v2_patterns, "pagoda_echo_plugin.api_v2.urls")

    def test_plugin_initialization_logging(self):
        """Test that plugin initialization logs correctly"""
        with patch("pagoda_echo_plugin.plugin.logger") as mock_logger:
            _ = EchoPlugin()
            mock_logger.info.assert_called_once_with("Initialized Echo Plugin v1.0.0")

    def test_plugin_get_info(self):
        """Test get_info() returns complete plugin information"""
        info = self.plugin.get_info()

        # Check basic metadata
        self.assertEqual(info["id"], "echo-plugin")
        self.assertEqual(info["name"], "Echo Plugin")
        self.assertEqual(info["version"], "1.0.0")
        self.assertEqual(info["description"], "A simple plugin that echoes back request data")
        self.assertEqual(info["author"], "Pagoda Development Team")

        # Check configuration
        self.assertEqual(info["django_apps"], ["pagoda_echo_plugin"])
        self.assertEqual(info["api_v2_patterns"], "pagoda_echo_plugin.api_v2.urls")

        # Check that hooks list is empty (no hooks in echo plugin)
        self.assertIsInstance(info["hooks"], list)
        self.assertEqual(len(info["hooks"]), 0)

    def test_plugin_string_representation(self):
        """Test __str__ method"""
        expected = "Echo Plugin v1.0.0 (echo-plugin)"
        self.assertEqual(str(self.plugin), expected)

    def test_plugin_repr_representation(self):
        """Test __repr__ method"""
        expected = "<Plugin: echo-plugin>"
        self.assertEqual(repr(self.plugin), expected)


if __name__ == "__main__":
    unittest.main()
