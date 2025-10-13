"""
Echo Plugin for Pagoda

A simple plugin that demonstrates basic plugin functionality by echoing back request data.
"""

import logging

# Import from Pagoda Plugin SDK libraries (fully independent)
from pagoda_plugin_sdk import Plugin

# Use airone namespace logger to ensure logs are captured
logger = logging.getLogger("airone.plugins.echo")


class EchoPlugin(Plugin):
    """Echo Plugin

    A minimal sample plugin that demonstrates:
    - Basic plugin structure
    - API endpoint registration
    - Simple request/response handling

    This plugin does not use hooks to keep the implementation simple.
    """

    # Plugin metadata
    id = "echo-plugin"
    name = "Echo Plugin"
    version = "1.0.0"
    description = "A simple plugin that echoes back request data"
    author = "Pagoda Development Team"

    # Django app configuration
    django_apps = ["pagoda_echo_plugin"]

    # API v2 endpoint configuration
    api_v2_patterns = "pagoda_echo_plugin.api_v2.urls"

    def __init__(self):
        """Initialize the Echo plugin"""
        super().__init__()
        logger.info(f"Initialized {self.name} v{self.version}")
