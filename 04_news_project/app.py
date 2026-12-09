import streamlit as st

from news.service import get_news

st.set_page_config(page_title="네이버 뉴스 검색", layout="wide")  # 표가 잘리지 않게 넓은 화면 사용
st.title("네이버 뉴스 검색")

keyword = st.text_input("검색어", value="인공지능")
display = st.slider("개수", min_value=10, max_value=100, value=10, step=10)

if keyword.strip():
    try:
        news_list, source = get_news(keyword, display)
    except Exception as e:
        st.error(f"검색 오류: {e}")
        st.stop()

    st.info(f"출처: {source} · {len(news_list)}건")
    st.dataframe(
        [{"제목": n.title, "발행일": n.pub_date, "링크": n.link} for n in news_list],
        hide_index=True,
        column_config={
            "제목": st.column_config.TextColumn(width="large"),
            "링크": st.column_config.LinkColumn(display_text="기사 열기"),  # 새 탭에서 기사 열기
        },
    )
