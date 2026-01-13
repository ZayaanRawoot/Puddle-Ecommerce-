from django.apps import AppConfig

# Like a configuration file but just for this specific app
class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
