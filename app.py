import streamlit as st

# 최대공약수(GCD) 계산 로직 (유클리드 호제법)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Streamlit 웹 앱의 제목 설정
st.title("최대공약수(GCD) 계산기")
st.markdown("두 개의 자연수를 입력하면 최대공약수를 계산해 드립니다.")

# 사용자 입력 받기
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("첫 번째 수", min_value=1, value=12, step=1)

with col2:
    num2 = st.number_input("두 번째 수", min_value=1, value=18, step=1)

# 계산 버튼
if st.button("최대공약수 계산"):
    if num1 is not None and num2 is not None and num1 >= 1 and num2 >= 1:
        result = gcd(int(num1), int(num2))
        st.success(f"**{int(num1)}**과 **{int(num2)}**의 최대공약수는 **{result}**입니다.")
    else:
        st.error("두 수 모두 1 이상의 자연수를 입력해 주세요.")
