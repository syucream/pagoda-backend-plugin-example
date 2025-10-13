# Pagoda Echo Plugin

A simple plugin that demonstrates basic Pagoda plugin functionality by echoing back request data.

## Overview

This is a minimal sample plugin that showcases:
- **Basic Plugin Structure**: Clean and simple plugin implementation without hooks
- **API Endpoints**: REST API endpoints for echoing request data
- **External Package**: Shows how to create plugins as separate Python packages
- **Plugin SDK Usage**: Uses `pagoda-plugin-sdk` for plugin development

This plugin is intentionally kept simple to serve as a clear starting point for plugin development.

## Features

- Echo back GET request query parameters
- Echo back POST request JSON data
- Plugin status information endpoint
- Authentication-free test endpoint
- No hooks or complex logic - just pure echo functionality

## Installation

### Quick Installation from GitHub

```bash
# Install pagoda-plugin-sdk
pip install git+https://github.com/syucream/airone.git@feature/backend-plugins#subdirectory=plugin/sdk

# Install this plugin
pip install git+https://github.com/syucream/pagoda-backend-plugin-example.git
```

### Development Installation

```bash
# Clone the repository
git clone https://github.com/syucream/pagoda-backend-plugin-example.git
cd pagoda-backend-plugin-example

# Install dependencies and the plugin in editable mode
uv sync
# Or use pip:
# pip install -e .
```

### Alternative Installation Methods

#### With SSH authentication
```bash
pip install git+ssh://git@github.com/syucream/airone.git@feature/backend-plugins#subdirectory=plugin/sdk
pip install git+ssh://git@github.com/syucream/pagoda-backend-plugin-example.git
```

## Configuration

Enable the plugin using the environment variable:

```bash
export ENABLED_PLUGINS=echo
```

For multiple plugins:
```bash
export ENABLED_PLUGINS=echo,another-plugin
```

## API Endpoints

The plugin provides the following API endpoints:

- `GET /api/v2/plugins/echo-plugin/echo/` - Echo back query parameters
- `POST /api/v2/plugins/echo-plugin/echo/` - Echo back request body data
- `GET /api/v2/plugins/echo-plugin/status/` - Plugin status information
- `GET /api/v2/plugins/echo-plugin/test/` - Authentication-free test endpoint

## Usage Examples

### Echo Query Parameters (GET)

```bash
curl -H "Authorization: Token YOUR_TOKEN" \
     "http://localhost:8000/api/v2/plugins/echo-plugin/echo/?message=hello&value=42"
```

Response:
```json
{
  "echo": {
    "method": "GET",
    "query_params": {
      "message": ["hello"],
      "value": ["42"]
    }
  },
  "plugin": {
    "id": "echo-plugin",
    "name": "Echo Plugin",
    "version": "1.0.0"
  },
  "user": {
    "username": "your_username",
    "is_authenticated": true
  },
  "timestamp": "2025-01-15T12:34:56.789Z"
}
```

### Echo Request Body (POST)

```bash
curl -X POST \
     -H "Authorization: Token YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"message": "hello", "data": {"key": "value"}}' \
     http://localhost:8000/api/v2/plugins/echo-plugin/echo/
```

Response:
```json
{
  "echo": {
    "method": "POST",
    "data": {
      "message": "hello",
      "data": {
        "key": "value"
      }
    }
  },
  "plugin": {
    "id": "echo-plugin",
    "name": "Echo Plugin",
    "version": "1.0.0"
  },
  "user": {
    "username": "your_username",
    "is_authenticated": true
  },
  "timestamp": "2025-01-15T12:34:56.789Z"
}
```

### Plugin Status

```bash
curl -H "Authorization: Token YOUR_TOKEN" \
     http://localhost:8000/api/v2/plugins/echo-plugin/status/
```

### Test Without Authentication

```bash
curl http://localhost:8000/api/v2/plugins/echo-plugin/test/
```

## Development

### Project Structure

```
pagoda-echo-plugin/
├── pyproject.toml              # Package configuration
├── README.md                   # This file
└── pagoda_echo_plugin/         # Main package
    ├── __init__.py             # Package exports
    ├── plugin.py               # Main plugin class
    ├── apps.py                 # Django app configuration
    ├── tests/                  # Test suite
    │   ├── __init__.py
    │   ├── test_plugin.py      # Plugin tests
    │   └── test_api_views.py   # API view tests
    └── api_v2/                 # API endpoints
        ├── __init__.py
        ├── views.py            # API views
        └── urls.py             # URL patterns
```

### Dependencies

- Django >= 3.2
- Django REST Framework >= 3.12
- pagoda-plugin-sdk >= 1.0.0

**Important**: This plugin uses the `pagoda-plugin-sdk` which provides the core functionality for external plugins. The plugin must be installed in the same Python environment as the host application.

### Running Tests

```bash
# Run tests
python -m pytest pagoda_echo_plugin/tests/

# Or with Django test runner
python manage.py test pagoda_echo_plugin.tests
```

### Plugin Discovery

This plugin uses Python entry points for automatic discovery:

```toml
[project.entry-points."pagoda.plugins"]
echo = "pagoda_echo_plugin.plugin:EchoPlugin"
```

The host application automatically discovers and loads plugins with this entry point.

## Design Philosophy

This plugin is intentionally simple:

- **No Hooks**: Unlike more complex plugins, this doesn't use the hook system to keep the code minimal
- **Pure Echo**: The functionality is straightforward - it just echoes back what you send
- **Clear Example**: Serves as a template for understanding the basic plugin structure

For more advanced features like hooks, database models, and complex business logic, refer to the official hello-world plugin example.

## License

MIT License - See the main Pagoda project for details.

## Contributing

This is a sample plugin for demonstration purposes. For real plugin development:

1. Fork this plugin as a template
2. Rename the package and update metadata in `pyproject.toml`
3. Update the entry point name in `[project.entry-points."pagoda.plugins"]`
4. Implement your specific functionality
5. Add comprehensive tests
6. Test thoroughly with your Pagoda installation using `ENABLED_PLUGINS=your-plugin`
7. Package and distribute as needed

## Quick Development Setup

```bash
# Clone and setup
git clone https://github.com/syucream/pagoda-backend-plugin-example.git
cd pagoda-backend-plugin-example

# Install in development mode
pip install -e .

# Test with host application
export ENABLED_PLUGINS=echo
python manage.py runserver
```

## Support

For issues, questions, or contributions:
- GitHub Issues: https://github.com/syucream/pagoda-backend-plugin-example/issues
- Main Project: https://github.com/syucream/airone
