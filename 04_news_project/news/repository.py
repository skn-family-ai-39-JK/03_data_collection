import mysql.connector

from news.config import get_db_config
from news.models import NaverNews


def save_news(keyword: str, news_list: list[NaverNews]) -> None:
    with mysql.connector.connect(**get_db_config()) as conn:
        with conn.cursor() as cursor:
            for news in news_list:
                # link가 같은 기사는 이미 저장돼 있으므로 넘어감
                cursor.execute(
                    """
                    insert into naver_news (title, originallink, link, description, pub_date)
                    values (%s, %s, %s, %s, %s)
                    on duplicate key update link = link
                    """,
                    (news.title, news.originallink, news.link, news.description, news.pub_date),
                )
                cursor.execute("select id from naver_news where link = %s", (news.link,))
                (news_id,) = cursor.fetchone()

                # 검색어와 기사 연결. 이미 있으면 created_at만 갱신
                cursor.execute(
                    """
                    insert into news_search (keyword, news_id)
                    values (%s, %s)
                    on duplicate key update created_at = current_timestamp
                    """,
                    (keyword, news_id),
                )
        conn.commit()


def find_by_keyword(keyword: str, limit: int, within_minutes: int) -> list[NaverNews]:
    with mysql.connector.connect(**get_db_config()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                select n.id, n.title, n.originallink, n.link, n.description, n.pub_date, n.created_at
                from news_search s
                join naver_news n on n.id = s.news_id
                where s.keyword = %s
                  and s.created_at >= now() - interval %s minute
                order by s.id
                limit %s
                """,
                (keyword, within_minutes, limit),
            )
            return [NaverNews(*row) for row in cursor.fetchall()]
