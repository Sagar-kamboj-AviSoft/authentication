from typing import Optional
from core.settings import Settings


class PostgresConfig(Settings):

    POSTGRES_DB_NAME: str 
    POSTGRES_HOST: str 
    POSTGRES_ENCRYPTION_KEY: str = "95gfNmxIfM4HlY5goO-rlZiX_on-wjyrBnDes8fW5eo="
    POSTGRES_USERNAME: Optional[str] = None
    POSTGRES_PASSWORD: Optional[str] = None
    POSTGRES_PORT: Optional[int] = 5432

postgres_config = PostgresConfig()