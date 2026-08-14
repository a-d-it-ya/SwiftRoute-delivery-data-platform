from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Centralized application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    postgres_host: str = "postgres"
    postgres_port: int = 5432
    postgres_db: str = "swiftroute"
    postgres_user: str = "swiftroute"
    postgres_password: str = "swiftroute"

    kafka_bootstrap_servers: str = "kafka:9092"
    kafka_topic: str = "delivery_events"
    kafka_alert_topic: str = "delivery_alerts"
    kafka_consumer_group: str = "delivery-event-writers"

    api_host: str = "0.0.0.0"
    api_port: int = 8000
    dashboard_port: int = 8501
    events_per_second: float = 5.0

    log_level: str = "INFO"

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def psycopg_dsn(self) -> str:
        return (
            f"host={self.postgres_host} port={self.postgres_port} dbname={self.postgres_db} "
            f"user={self.postgres_user} password={self.postgres_password}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()

