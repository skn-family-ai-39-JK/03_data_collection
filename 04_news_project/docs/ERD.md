# ERD

```mermaid
erDiagram
    naver_news ||--o{ news_search : "검색 결과"
    naver_news {
        int id PK
        varchar title
        varchar originallink
        varchar link UK
        text description
        varchar pub_date
        datetime created_at
    }
    news_search {
        int id PK
        varchar keyword UK "keyword + news_id"
        int news_id FK, UK
        datetime created_at "이 검색어로 API를 부른 시각"
    }
```

- `naver_news`: 기사 정보. `link`가 같으면 같은 기사로 본다.
- `news_search`: 검색어와 기사를 연결한다. 한 기사가 여러 검색어에 걸릴 수 있어서 테이블을 따로 만들었다.
- 테이블 생성 SQL은 [sql/schema.sql](../sql/schema.sql) 참고
