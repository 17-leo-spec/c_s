from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# 项目根目录下的 .env（whh/config/config.py 向上三级）
ENV_FILE = Path(__file__).parents[2] / '.env'


class Settings(BaseSettings):
    # LLM
    llm_api_key: str
    llm_model: str
    llm_base_url: str

    # 数据库
    database_url: str

    # 商城 API
    commerce_api_base_url: str

    # 服务器
    app_host: str
    app_port: int
    # 接口鉴权（可选）：配置后请求需携带 X-API-Key 头
    app_api_key: str | None = None

    model_config = SettingsConfigDict(env_file=ENV_FILE)


settings = Settings()
