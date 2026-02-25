
import os
import django


from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from fastapi import FastAPI
from config.api_config import api_config

app = FastAPI(title=api_config.PROJECT_NAME,docs_url="/api/docs",redoc_url=None,openapi_url="/api/openapi.json")


from core.fastapi_app import connect_router as connect_router_v1
app.include_router(connect_router_v1, prefix=api_config.API_VER_STR_V1)

# @app.middleware("http")
# async def enforce_content_type(request: Request, call_next):
#     if request.method in ("POST", "PUT", "PATCH"): 
#         content_type = request.headers.get("Content-Type", "")
#         allowed_content_types = [
#             "application/json",
#             "multipart/form-data",
#             "image/jpeg",
#             "image/png",
#             "application/x-www-form-urlencoded",
#         ]

#         # Check if the content type starts with any of the allowed types
#         if not any(content_type.startswith(allowed_type) for allowed_type in allowed_content_types):
#             return JSONResponse(
#                 status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
#                 content={
#                     "status": False,
#                     "status_code": 415,
#                     "message": "Unsupported Media Type: Please use Content-Type application/json, multipart/form-data, or appropriate image/media type",
#                 },
#             )

#     return await call_next(request)



django_application = get_asgi_application()

app.mount("/api/django", django_application)