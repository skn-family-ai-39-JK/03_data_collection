import requests

from news.config import get_naver_headers
from news.models import NaverNews

NAVER_NEWS_URL = "https://naverapihub.apigw.ntruss.com/search/v1/news"


def search_news(keyword: str, display: int = 10) -> list[NaverNews]:
    params = {"query": keyword, "display": display}
    response = requests.get(NAVER_NEWS_URL, headers=get_naver_headers(), params=params, timeout=10)
    response.raise_for_status()
    return [NaverNews.from_api_item(item) for item in response.json().get("items", [])]
