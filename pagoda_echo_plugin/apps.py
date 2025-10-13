"""
Django application configuration for Echo Plugin

Configures the plugin as a Django application.
"""

from django.apps import AppConfig


class EchoPluginConfig(AppConfig):
    """Django application configuration for Echo Plugin"""

    default_auto_field = "django.db.models.BigAutoField"
    name = "pagoda_echo_plugin"
    label = "pagoda_echo_plugin"
    verbose_name = "Pagoda Echo Plugin"

    def ready(self):
        """Initialize the plugin when Django is ready

        This method is called when Django has finished loading all applications.
        """
        import logging

        logger = logging.getLogger("airone.plugins.echo")
        logger.info("Echo Plugin is ready!")
