import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# 1. 페이지 설정
st.set_page_config(page_title="전국 배구장 지도", layout="wide")

st.title("🏐 전국 주요 배구장 위치 검색")
st.write("우리 동네 근처의 배구 경기장을 찾아보세요!")

# 2. 샘플 데이터 (실제 프로젝트 시 공공데이터 CSV를 로드하세요)
# 실제 데이터 사용 시: data = pd.read_csv('volleyball_courts.csv')
data = pd.DataFrame([
    {"이름": "장충체육관", "지역": "서울", "lat": 37.5582, "lon": 127.0068, "설명": "우리카드, GS칼텍스 홈구장"},
    {"이름": "인천계양체육관", "지역": "인천", "lat": 37.5401, "lon": 126.7371, "설명": "대한항공, 흥국생명 홈구장"},
    {"이름": "수원실내체육관", "지역": "경기도", "lat": 37.2982, "lon": 127.0104, "설명": "한국전력, 현대건설 홈구장"},
    {"이름": "의정부체육관", "지역": "경기도", "lat": 37.7533, "lon": 127.0253, "설명": "KB손해보험 홈구장"},
    {"이름": "천안유관순체육관", "지역": "충청도", "lat": 36.8202, "lon": 127.1293, "설명": "현대캐피탈 홈구장"},
    {"이름": "대전충무실내체육관", "지역": "대전", "lat": 36.3175, "lon": 127.4304, "설명": "삼성화재, 정관장 홈구장"},
    {"이름": "광주페퍼스타디움", "지역": "광주", "lat": 35.1332, "lon": 126.8778, "설명": "페퍼저축은행 홈구장"},
])

# 3. 사이드바 필터링
st.sidebar.header("🔍 검색 필터")
region_list = ["전체"] + sorted(data["지역"].unique().tolist())
selected_region = st.sidebar.selectbox("지역을 선택하세요", region_list)

if selected_region != "전체":
    filtered_data = data[data["지역"] == selected_region]
else:
    filtered_data = data

# 4. 지도 생성
# 지도의 초기 중심점 설정 (데이터의 평균 위치)
m = folium.Map(location=[filtered_data["lat"].mean(), filtered_data["lon"].mean()], zoom_start=7)

# 마커 추가
for i, row in filtered_data.iterrows():
    folium.Marker(
        location=[row["lat"], row["lon"]],
        popup=f"<b>{row['이름']}</b><br>{row['설명']}",
        tooltip=row["이름"],
        icon=folium.Icon(color="blue", icon="info-sign")
    ).add_to(m)

# 5. 레이아웃 배치
col1, col2 = st.columns([3, 1])

with col1:
    # 지도 출력
    st_folium(m, width=800, height=600)

with col2:
    st.subheader("📍 경기장 목록")
    for i, row in filtered_data.iterrows():
        st.markdown(f"**{row['이름']}**")
        st.caption(f"{row['지역']} | {row['설명']}")
        st.divider()