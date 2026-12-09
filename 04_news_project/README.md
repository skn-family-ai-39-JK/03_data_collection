# 네이버 뉴스 검색 프로젝트

네이버 뉴스 검색 API로 가져온 뉴스를 MySQL에 저장하고 Streamlit 화면으로 보여 준다.
한 번 검색한 검색어는 API를 다시 호출하지 않고 DB에서 꺼내 온다.

## 폴더 구조

```text
04_news_project/
├── README.md
├── .env.example         # 복사해서 .env 만들기
├── docs/                # 설계 문서
│   ├── 요구사항.md
│   ├── ERD.md
│   └── 화면설계.md
├── data/                # 수집한 csv 등
├── notebooks/           # 테스트용 노트북
├── sql/
│   └── schema.sql       # naver_news, news_search 테이블
├── news/
│   ├── __init__.py
│   ├── config.py        # .env 읽기
│   ├── models.py        # NaverNews 클래스
│   ├── naver_api.py     # 네이버 API 호출
│   ├── repository.py    # DB 저장, 조회
│   └── service.py       # DB에 없으면 API 호출 후 저장
└── app.py               # Streamlit 화면
```

- 코드를 짜기 전에 `docs/`에 요구사항, 테이블, 화면을 정리해 두고 팀원과 같이 본다.
- 노트북에서 테스트한 코드는 동작을 확인한 뒤 `news/` 안으로 옮긴다.
- `.env`는 GitHub에 올리지 않는다. 올리는 건 `.env.example`뿐이다.
- 수집할 사이트가 늘어나면 `naver_api.py` 옆에 파일을 하나씩 추가한다. 화면이 여러 개가 되면 `pages/`로 나눈다.

03_api_db 노트북에서 작성한 코드가 어느 파일로 옮겨졌는지:

| 03_api_db 노트북 | 프로젝트 파일 |
|---|---|
| `create table naver_news ...` | `sql/schema.sql` |
| `NaverNews` 클래스 | `news/models.py` |
| `.env`에서 키, 접속 정보 읽기 | `news/config.py` |
| `requests.get(...)` 결과를 객체로 바꾸기 | `news/naver_api.py` |
| `insert ...`, `select ...` | `news/repository.py` |

## 실행 방법

`04_news_project` 폴더에서 실행한다.

1. `.env.example`을 복사해 `.env`를 만들고 값을 채운다. `03_data_collection/.env`가 이미 있으면 그대로 써도 된다.
2. MySQL에서 `sql/schema.sql`을 실행한다. 03에서 만든 `naver_news` 테이블이 이미 있다면 `link`에 unique 제약조건을 추가한다.

   ```sql
   alter table naver_news add constraint uq_naver_news_link unique (link);
   ```

3. 화면 실행

   ```bash
   uv run streamlit run app.py
   ```

## 검색 순서 (`service.py`의 `get_news`)

1. 검색어 앞뒤 공백을 지우고 소문자로 바꾼다.
2. 같은 검색어로 60분 안에 저장된 뉴스가 요청한 개수만큼 있으면 DB 결과를 돌려준다. 화면에 "출처: DB"로 나온다.
3. 없거나 모자라면 API를 호출해 저장한 뒤 DB에서 다시 읽는다. 화면에 "출처: API"로 나온다.

## 동작 흐름

검색어를 입력하면 파일이 이 순서로 호출된다.

```text
app.py                 검색어, 개수 입력
 └ service.get_news
    ├ repository.find_by_keyword   DB에서 먼저 찾기
    │   (있으면 여기서 바로 화면에 표시)
    ├ naver_api.search_news        없으면 API 호출
    ├ repository.save_news         결과를 DB에 저장
    └ repository.find_by_keyword   저장한 결과를 다시 읽어 화면에 표시
```

`config.py`는 API 키와 DB 접속 정보가 필요할 때마다 불리고, `models.py`의 `NaverNews`는 모든 단계에서 뉴스 한 건을 담는 데 쓰인다.

## 코드 읽는 순서

처음 볼 때는 아래 순서로 읽으면 이해하기 쉽다. 다른 파일을 가져다 쓰지 않는 파일부터 읽는다.

1. `sql/schema.sql`: 어떤 테이블에 저장하는지
2. `news/models.py`: 뉴스 한 건을 담는 `NaverNews`
3. `news/config.py`: `.env`에서 키와 접속 정보 읽기
4. `news/naver_api.py`: API 호출
5. `news/repository.py`: DB 저장, 조회
6. `news/service.py`: DB와 API 중 어디서 가져올지 결정
7. `app.py`: 화면
