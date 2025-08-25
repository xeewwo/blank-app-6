import streamlit as st
import random

# 음식 리스트
foods = [
    "김치찌개", "된장찌개", "비빔밥", "불고기", 
    "라면", "초밥", "치킨", "피자", "파스타", "햄버거", "떡볶이"
]

# 제목
st.title("🍽️ 오늘 뭐 먹을까? 음식 추천기")

st.write("버튼을 눌러 오늘의 음식을 추천받아 보세요!")

# 버튼
if st.button("추천받기"):
    choice = random.choice(foods)
    st.success(f"오늘의 추천 메뉴는 👉 **{choice}** 🍴")
