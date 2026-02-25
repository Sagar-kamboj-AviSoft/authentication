from typing import ClassVar, Dict, Optional, List
from django.apps import AppConfig

from core.settings import settings


class APIConfig:
    PROJECT_NAME: str = settings.PROJECT_NAME
    BACKEND_CORS_ORIGINS: Optional[str] = None
    API_VER_STR_V1: str = "/api/v1"
    
    
api_config = APIConfig()
