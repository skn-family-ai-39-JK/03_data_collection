import html
import re
from dataclasses import dataclass
from datetime import datetime


def clean_text(text: str) -> str:
    # <b>, </b> 태그와 &quot; 같은 HTML 문자 제거
    return html.unescape(re.sub(r"<[^>]+>", "", text))


@dataclass
class NaverNews:
    id: int | None
    title: str
    originallink: str
    link: str
    description: str
    pub_date: str
    created_at: datetime | None = None

    @classmethod
    def from_api_item(cls, item: dict) -> "NaverNews":
        return cls(
            id=None,
            title=clean_text(item.get("title", "")),
            originallink=item.get("originallink", ""),
            link=item.get("link", ""),
            description=clean_text(item.get("description", "")),
            pub_date=item.get("pubDate", ""),
        )
