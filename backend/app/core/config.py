from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DumpVision API"
    app_env: str = "development"
    database_url: str = "sqlite:///./wildfire.sqlite3"
    image_storage_dir: Path = Path("storage/images")
    roboflow_api_key: str = ""
    roboflow_api_url: str = "https://serverless.roboflow.com"
    roboflow_workspace_name: str = "vladimirs-workspace-siake"
    roboflow_workflow_id: str = "waste-dump-vwaste-dump-davju-1-rfdetr-small-t1-logic"
    roboflow_predictions_output: str = "predictions"
    roboflow_timeout_seconds: int = 45
    roboflow_max_retries: int = 2

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
