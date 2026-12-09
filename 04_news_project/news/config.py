import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parents[1]

# 프로젝트 폴더의 .env 우선, 없으면 03_data_collection/.env 사용
load_dotenv(PROJECT_DIR / ".env")
load_dotenv(PROJECT_DIR.parents[1] / ".env")
load_dotenv()


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"{name} 환경변수가 설정되지 않았습니다. .env를 확인하세요.")
    return value


def get_naver_headers() -> dict:
    return {
        "X-NCP-APIGW-API-KEY-ID": _required("NAVER_CLIENT_ID"),
        "X-NCP-APIGW-API-KEY": _required("NAVER_CLIENT_SECRET"),
    }


def get_db_config() -> dict:
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": _required("DB_USER"),
        "password": _required("DB_PASSWORD"),
        "database": _required("DB_DATABASE"),
    }
