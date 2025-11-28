import streamlit as st
from exercises import EXERCISE_DATA, SEARCH_KEYWORDS, find_exercises_by_keyword

# 페이지 설정
st.set_page_config(
    page_title="운동 치료 앱",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 커스텀 CSS 스타일
st.markdown("""
    <style>
        .main {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        .header-container {
            background: rgba(255, 255, 255, 0.95);
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            margin-bottom: 2rem;
            text-align: center;
        }
        .exercise-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 1.5rem;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .exercise-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15);
        }
        .exercise-name {
            color: #333;
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        .exercise-description {
            color: #666;
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 1rem;
        }
        .badge {
            display: inline-block;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 500;
            margin-right: 0.5rem;
        }
        .badge-difficulty {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .badge-duration {
            background: #f0f0f0;
            color: #666;
        }
        .steps-list {
            margin-top: 1rem;
            padding-left: 1.5rem;
        }
        .step-item {
            color: #555;
            font-size: 1rem;
            line-height: 1.8;
            margin-bottom: 0.8rem;
        }
        .welcome-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-top: 2rem;
        }
        .instruction-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 1rem;
        }
        .step-number {
            display: inline-block;
            width: 40px;
            height: 40px;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            line-height: 40px;
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 1rem;
        }
        .tag {
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-size: 0.9rem;
            cursor: pointer;
            margin: 0.25rem;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .tag:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }
        .footer {
            background: rgba(0, 0, 0, 0.3);
            color: white;
            padding: 1.5rem;
            text-align: center;
            margin-top: 3rem;
            border-radius: 12px;
        }
        .no-results {
            background: rgba(255, 255, 255, 0.95);
            padding: 2rem;
            border-radius: 12px;
            text-align: center;
            margin-top: 2rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
    </style>
""", unsafe_allow_html=True)

# 헤더
st.markdown("""
    <div class="header-container">
        <h1 style="font-size: 2.5rem; color: #333; margin-bottom: 0.5rem;">🏥 운동 치료 앱</h1>
        <p style="color: #666; font-size: 1.1rem;">부상 회복을 위한 맞춤 운동 가이드</p>
    </div>
""", unsafe_allow_html=True)

# 세션 상태 초기화
if 'current_search' not in st.session_state:
    st.session_state.current_search = ""

# 태그 버튼 클릭 처리
if 'tag_clicked' in st.session_state:
    st.session_state.current_search = st.session_state.tag_clicked
    del st.session_state.tag_clicked

# 검색 기능
col1, col2 = st.columns([4, 1])

with col1:
    search_input = st.text_input(
        "다친 부위를 입력하세요",
        value=st.session_state.current_search,
        placeholder="예: 허리, 목, 어깨, 무릎, 발목, 손목, 팔꿈치, 엉덩이",
        label_visibility="collapsed",
        key="search_input"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    search_button = st.button("🔍 검색", use_container_width=True)

# 검색어 업데이트
if search_button:
    st.session_state.current_search = search_input

search_term = st.session_state.current_search

# 검색 실행
if search_term:
    exercises = find_exercises_by_keyword(search_term)
    
    if exercises:
        st.markdown(f"""
            <h2 style="color: white; font-size: 1.8rem; margin: 2rem 0 1.5rem 0; text-align: center;">
                "{search_term}" 관련 운동 치료법
            </h2>
        """, unsafe_allow_html=True)
        
        # 운동 카드 표시
        for exercise in exercises:
            with st.expander(f"**{exercise['name']}** - {exercise['description']}", expanded=False):
                st.markdown(f"""
                    <div class="exercise-card">
                        <div class="exercise-description">{exercise['description']}</div>
                        <div>
                            <span class="badge badge-difficulty">{exercise['difficulty']}</span>
                            <span class="badge badge-duration">⏱️ {exercise['duration']}</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("**운동 방법:**")
                st.markdown("<ol class='steps-list'>", unsafe_allow_html=True)
                for step in exercise['steps']:
                    st.markdown(f"<li class='step-item'>{step}</li>", unsafe_allow_html=True)
                st.markdown("</ol>", unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div class="no-results">
                <p style="color: #666; font-size: 1.1rem; margin-bottom: 0.5rem;">
                    "{search_term}"에 대한 운동 치료법을 찾을 수 없습니다.
                </p>
                <p style="color: #999; font-size: 0.95rem;">
                    다른 부위를 검색해보세요 (예: 허리, 목, 어깨, 무릎, 발목, 손목, 팔꿈치, 엉덩이)
                </p>
            </div>
        """, unsafe_allow_html=True)
else:
    # 검색어가 없을 때 환영 메시지
    st.markdown("""
        <div class="welcome-card">
            <h2 style="color: #333; text-align: center; margin-bottom: 2rem; font-size: 1.8rem;">
                어떻게 사용하나요?
            </h2>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; margin-bottom: 2rem;">
                <div class="instruction-card">
                    <div class="step-number">1</div>
                    <p>다친 부위를 검색창에 입력하세요</p>
                </div>
                <div class="instruction-card">
                    <div class="step-number">2</div>
                    <p>해당 부위에 맞는 운동 치료법이 표시됩니다</p>
                </div>
                <div class="instruction-card">
                    <div class="step-number">3</div>
                    <p>운동 방법을 따라 꾸준히 실천하세요</p>
                </div>
            </div>
            <div style="margin-top: 2rem; text-align: center;">
                <h3 style="color: #333; margin-bottom: 1rem; font-size: 1.3rem;">인기 검색 부위</h3>
                <div>
    """, unsafe_allow_html=True)
    
    # 인기 검색 부위 태그
    popular_tags = ['허리', '목', '어깨', '무릎', '발목', '손목']
    tag_cols = st.columns(len(popular_tags))
    
    for i, tag in enumerate(popular_tags):
        with tag_cols[i]:
            if st.button(tag, key=f"tag_{tag}", use_container_width=True):
                st.session_state.tag_clicked = tag
                st.rerun()
    
    st.markdown("</div></div>", unsafe_allow_html=True)

# 푸터
st.markdown("""
    <div class="footer">
        <p style="margin: 0.3rem 0; font-size: 0.9rem;">
            ⚠️ 주의: 심각한 부상의 경우 반드시 전문의와 상담하세요.
        </p>
        <p style="margin: 0.3rem 0; font-size: 0.9rem;">
            이 앱은 가벼운 통증 완화를 위한 보조 도구입니다.
        </p>
    </div>
""", unsafe_allow_html=True)

