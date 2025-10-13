"""
API views for Echo Plugin

Demonstrates simple echo functionality - echoing back request data.
"""

from datetime import datetime

# Import from Pagoda Plugin SDK libraries (fully independent)
from pagoda_plugin_sdk import PluginAPIViewMixin
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


class EchoView(PluginAPIViewMixin):
    """Simple Echo API

    Echoes back the request data sent by the client.
    """

    def get(self, request):
        """Echo back query parameters

        Returns:
            JSON response with echoed query parameters and plugin metadata
        """
        user_info = {
            "username": request.user.username if request.user.is_authenticated else "anonymous",
            "is_authenticated": request.user.is_authenticated,
        }

        # Echo back query parameters
        query_params = dict(request.query_params)

        return Response(
            {
                "echo": {
                    "method": "GET",
                    "query_params": query_params,
                },
                "plugin": {
                    "id": "echo-plugin",
                    "name": "Echo Plugin",
                    "version": "1.0.0",
                },
                "user": user_info,
                "timestamp": datetime.now().isoformat(),
            }
        )

    def post(self, request):
        """Echo back request body data

        Request body can be any JSON data.

        Returns:
            JSON response with echoed request data and plugin metadata
        """
        user_info = {
            "username": request.user.username if request.user.is_authenticated else "anonymous",
            "is_authenticated": request.user.is_authenticated,
        }

        # Echo back the request data
        request_data = request.data

        return Response(
            {
                "echo": {
                    "method": "POST",
                    "data": request_data,
                },
                "plugin": {
                    "id": "echo-plugin",
                    "name": "Echo Plugin",
                    "version": "1.0.0",
                },
                "user": user_info,
                "timestamp": datetime.now().isoformat(),
            },
            status=status.HTTP_200_OK,
        )


class StatusView(PluginAPIViewMixin):
    """Plugin status information API

    Returns basic information and operational status of the plugin.
    """

    def get(self, request):
        """Return plugin status information"""
        user_info = {
            "username": request.user.username if request.user.is_authenticated else "anonymous",
            "is_authenticated": request.user.is_authenticated,
        }

        return Response(
            {
                "plugin": {
                    "id": "echo-plugin",
                    "name": "Echo Plugin",
                    "version": "1.0.0",
                    "status": "active",
                    "author": "Pagoda Development Team",
                    "description": "A simple plugin that echoes back request data",
                },
                "system": {
                    "django_app": "pagoda_echo_plugin",
                    "package_name": "pagoda-echo-plugin",
                    "endpoints": [
                        "/api/v2/plugins/echo-plugin/echo/",
                        "/api/v2/plugins/echo-plugin/status/",
                        "/api/v2/plugins/echo-plugin/test/",
                    ],
                },
                "user": user_info,
                "timestamp": datetime.now().isoformat(),
            }
        )


class TestView(PluginAPIViewMixin):
    """Authentication-free test endpoint"""

    permission_classes = [AllowAny]

    def get(self, request):
        """Test basic plugin functionality without authentication"""
        user_info = {
            "username": request.user.username if request.user.is_authenticated else "anonymous",
            "is_authenticated": request.user.is_authenticated,
        }

        return Response(
            {
                "message": "Echo Plugin is working!",
                "plugin": {
                    "id": "echo-plugin",
                    "name": "Echo Plugin",
                    "version": "1.0.0",
                },
                "test": "no-auth",
                "user": user_info,
                "timestamp": datetime.now().isoformat(),
            }
        )
