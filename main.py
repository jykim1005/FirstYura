import streamlit as st
import numpy as np

# --- 앱 설정 ---
st.set_page_config(page_title="출동! 미로찾기", layout="centered")

# --- 1. 게임 데이터 설정 (미로 모양) ---
# 0은 갈 수 있는 길, 1은 벽, 2는 도착점
MAZE_EASY = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 1, 2]
]

MAZE_NORMAL = [
    [0, 0, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0],
    [1, 1, 0, 0, 0, 1, 2]
]

# --- 2. 게임 상태 초기화 ---
if 'stage' not in st.session_state:
    st.session_state.stage = "SETTING" # 설정 -> 게임중 -> 성공 순서
if 'char_pos' not in st.session_state:
    st.session_state.char_pos = [0, 0] # 캐릭터 시작 위치 [줄, 칸]

# --- 3. 첫 화면: 이름과 캐릭터 선택 ---
if st.session_state.stage == "SETTING":
    st.title("🐾 미로찾기 대모험!")
    name = st.text_input("탐험가 이름을 적어주세요:", "무적초딩")
    char_choice = st.selectbox("함께할 캐릭터를 골라주세요:", ["강아지 🐶", "고양이 🐱", "비버 🦫"])
    difficulty = st.radio("난이도를 선택하세요:", ["초급 (5x5)", "중급 (7x7)"])

    if st.button("게임 시작! 🚀"):
        st.session_state.user_name = name
        st.session_state.char_emoji = char_choice.split()[-1]
        st.session_state.maze = MAZE_EASY if difficulty == "초급 (5x5)" else MAZE_NORMAL
        st.session_state.char_pos = [0, 0]
        st.session_state.stage = "PLAYING"
        st.rerun()

# --- 4. 게임 화면: 미로 움직이기 ---
elif st.session_state.stage == "PLAYING":
    st.title(f"{st.session_state.char_emoji} {st.session_state.user_name}의 탐험")
    
    maze = st.session_state.maze
    r, c = st.session_state.char_pos

    # 미로 그리기 (글자로 표현)
    for ri, row in enumerate(maze):
        cols = st.columns(len(row))
        for ci, cell in enumerate(row):
            if ri == r and ci == c:
                cols[ci].write(st.session_state.char_emoji) # 캐릭터 위치
            elif cell == 1:
                cols[ci].write("⬛") # 벽
            elif cell == 2:
                cols[ci].write("🚩") # 도착점
            else:
                cols[ci].write("⬜") # 길

    st.write("---")
    st.write("버튼을 눌러서 이동하세요!")

    # 이동 버튼
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("위 (Up)"):
            if r > 0 and maze[r-1][c] != 1: st.session_state.char_pos[0] -= 1; st.rerun()
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("왼쪽 (Left)"):
            if c > 0 and maze[r][c-1] != 1: st.session_state.char_pos[1] -= 1; st.rerun()
    with col3:
        if st.button("오른쪽 (Right)"):
            if c < len(maze[0])-1 and maze[r][c+1] != 1: st.session_state.char_pos[1] += 1; st.rerun()
            
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("아래 (Down)"):
            if r < len(maze)-1 and maze[r+1][c] != 1: st.session_state.char_pos[0] += 1; st.rerun()

    # 도착 확인
    if maze[r][c] == 2:
        st.session_state.stage = "WIN"
        st.rerun()

# --- 5. 결과 화면 ---
elif st.session_state.stage == "WIN":
    st.balloons()
    st.title("🎉 탈출 성공!")
    st.write(f"대단해요, {st.session_state.user_name} 탐험가님!")
    if st.button("다시 하기"):
        st.session_state.stage = "SETTING"
        st.rerun()