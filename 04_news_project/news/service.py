from news.models import NaverNews
from news.naver_api import search_news
from news.repository import find_by_keyword, save_news

CACHE_MINUTES = 60  # 60분이 지나면 API 다시 호출


def get_news(keyword: str, display: int = 10) -> tuple[list[NaverNews], str]:
    keyword = " ".join(keyword.split()).lower()  # ' AI '와 'ai'를 같은 검색어로 처리
    if not keyword:
        raise ValueError("검색어를 입력하세요.")

    cached = find_by_keyword(keyword, display, CACHE_MINUTES)
    if len(cached) >= display:
        return cached, "DB"

    save_news(keyword, search_news(keyword, display))
    return find_by_keyword(keyword, display, CACHE_MINUTES), "API"
