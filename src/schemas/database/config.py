from pydantic import Field
from pydantic_settings import BaseSettings


class PostgreSQLSettings(BaseSettings):

    database_url: str = Field(
        default="postgresql://rag_user:rag_password@localhost:5432/rag_db", description="Postgresql Database URL"
    )

    echo_sql: bool = Field(default=False, description="Enable SQL QUERY logging")
    pool_size: int = Field(default=20, description="Database Connection pool size ")
    max_overflow: int = Field(default=0, description="Maximum pool overflow")

    class Config:
        env_prefix = "POSTGRES_"