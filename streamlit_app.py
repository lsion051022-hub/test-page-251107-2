
import random
import streamlit as st


def reset_game():
    st.session_state.number = random.randint(1, 10)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.finished = False
    st.session_state.message = ""


if "number" not in st.session_state:
    reset_game()


st.title("🎯 1부터 10 중 하나 고르기 게임")
st.write("숫자 1에서 10 사이에서 하나를 맞춰보세요. 입력하고 '추측' 버튼을 누르세요.")

col1, col2 = st.columns([3, 1])

with col1:
    with st.form(key="guess_form"):
        guess = st.number_input("숫자를 입력하세요", min_value=1, max_value=10, step=1, value=1)
        submit = st.form_submit_button("추측")

        if submit and not st.session_state.finished:
            st.session_state.attempts += 1
            st.session_state.history.append(int(guess))

            if int(guess) == st.session_state.number:
                st.session_state.finished = True
                st.session_state.message = f"정답입니다! 🎉 {st.session_state.attempts}번 만에 맞추셨어요."
            elif int(guess) < st.session_state.number:
                st.session_state.message = "좀 더 큰 숫자예요. 🔼"
            else:
                st.session_state.message = "좀 더 작은 숫자예요. 🔽"

with col2:
    if st.button("다시 시작"):
        reset_game()

if st.session_state.message:
    if st.session_state.finished:
        st.success(st.session_state.message)
        st.info(f"정답: {st.session_state.number}")
    else:
        st.warning(st.session_state.message)

st.markdown("---")
st.write(f"시도 횟수: {st.session_state.attempts}")
if st.session_state.history:
    st.write("추측 기록:", st.session_state.history)

st.write("팁: 숫자를 추측한 후 페이지가 새로고침되면 이전 상태가 유지됩니다.")
