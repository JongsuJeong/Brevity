import streamlit as st
from kss import split_sentences
import google.generativeai as genai
import json
import difflib # <-- 이거 한 줄을 맨 위 import 모여있는 곳에 추가하세요


# 1. 앱 기본 설정
st.set_page_config(page_title="Brevity 훈련소", page_icon="💎", layout="wide")
st.title("💎 Brevity: Insight Training (Powered by Gemini)")

# 2. 상태 저장
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'analyze_result' not in st.session_state:
    st.session_state.analyze_result = None

# --- Gemini 호출 함수 (Reasoning 추가 버전) ---
def get_ai_insight(text, sentences):
    if "GOOGLE_API_KEY" not in st.secrets:
        st.error("Google API Key가 없습니다.")
        return None

    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    
    # 모델: 무료 티어용 최신 모델
    model = genai.GenerativeModel(
        'gemini-flash-latest',
        generation_config={"response_mime_type": "application/json"}
    )

    # 프롬프트: 'reasoning' 필드를 추가하여 추론 과정을 요구함
    prompt = f"""
    You are an expert editor named 'Brevity'.
    
    Task:
    1. Select exactly 3 sentences that represent the logical flow (Context -> Problem -> Solution/Insight).
    2. Write a 1-sentence summary in KOREAN (under 40 characters).
    3. Explain your reasoning: Why did you choose these sentences? What is the logical structure?

    Input Text:
    {text}

    Sentence List:
    {json.dumps([(i, s) for i, s in enumerate(sentences)], ensure_ascii=False)}

    Output Requirement:
    Return ONLY a JSON object.
    {{
        "top3_indices": [int, int, int],
        "ai_summary": "string (Korean summary under 40 chars)",
        "reasoning": "string (Explain in Korean: Why these 3? What is the logic?)"
    }}
    """

    try:
        response = model.generate_content(prompt)
        text_response = response.text
        if "```" in text_response:
            text_response = text_response.replace("```json", "").replace("```", "").strip()
        return json.loads(text_response)
    except Exception as e:
        st.error(f"Gemini 분석 중 오류 발생: {e}")
        return None

# --- UI 구성 ---
raw_text = st.text_area("훈련할 텍스트를 붙여넣으세요 (뉴스, 보고서 등):", height=200, key="training_text")

if raw_text:
    try:
        sentences = split_sentences(raw_text)
    except:
        sentences = raw_text.split('.')
    
    sentences = [s.strip() for s in sentences if s.strip()]

    st.divider()
    
    # [Step 1] 입력 및 선택
    if st.session_state.step == 1:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("1. 핵심 3문장 선택 (Selection)")
            if 'user_checks' not in st.session_state:
                st.session_state.user_checks = {}

            selected_indices = []
            for idx, sentence in enumerate(sentences):
                if st.checkbox(f"{idx+1}. {sentence}", key=f"s_{idx}"):
                    selected_indices.append(idx)

        with col2:
            st.subheader("2. 40자 요약 (Condensation)")
            user_summary = st.text_input("핵심 압축:", max_chars=50)
            
            # 글자 수 표시
            slen = len(user_summary.replace(" ", ""))
            st.caption(f"공백 제외: {slen} / 40자")
            
            if st.button("🚀 Gemini에게 분석 요청", use_container_width=True):
                if len(selected_indices) != 3:
                    st.warning(f"⚠️ 문장을 3개 선택해주세요. (현재 {len(selected_indices)}개)")
                elif slen < 5:
                    st.warning("⚠️ 요약을 작성해주세요.")
                else:
                    with st.spinner("Gemini가 인사이트를 추출하는 중입니다... ✨"):
                        result = get_ai_insight(raw_text, sentences)
                        
                        if result:
                            st.session_state.analyze_result = result
                            st.session_state.user_picks = selected_indices
                            st.session_state.user_summary = user_summary
                            st.session_state.sentences = sentences
                            st.session_state.step = 2
                            st.rerun()

    # [Step 2] 결과 비교 및 추론 과정 (Brevity 2.0)
    elif st.session_state.step == 2:
        st.success("분석 완료! AI 트레이너의 코칭을 확인하세요.")
        
        result = st.session_state.analyze_result
        ai_picks = result.get("top3_indices", [])
        ai_summary = result.get("ai_summary", "")
        ai_reasoning = result.get("reasoning", "추론 과정이 제공되지 않았습니다.") # 추론 가져오기
        
        my_picks = st.session_state.user_picks
        all_sentences = st.session_state.sentences

        # --- 1. Selection 비교 ---
        st.subheader("1. 핵심 3문장 선택 (Selection)")
        col1, col2 = st.columns(2)
        
        with col1:
            st.info("👤 나의 선택 (My Pick)")
            for idx in my_picks:
                st.write(f"- {all_sentences[idx]}")
                
        with col2:
            st.success("🤖 AI의 선택 (AI Pick)")
            for idx in ai_picks:
                if idx in my_picks:
                    # 일치하면 굵게 표시 + 체크 이모지
                    st.markdown(f"✅ **{all_sentences[idx]}**")
                else:
                    # 불일치하면 그냥 표시
                    st.write(f"- {all_sentences[idx]}")

        st.divider()
        
       # --- 2. Summary 비교 (다크모드 대응 완료) ---
        st.subheader("2. 40자 요약 (Condensation)")
        
        c1, c2 = st.columns(2)
        with c1:
            # color: #333333; 추가 -> 글자를 강제로 진한 회색으로 지정
            st.markdown(f"""
            <div style="background-color:#f0f2f6; color:#333333; padding:15px; border-radius:10px;">
                <strong>👤 User Summary</strong><br><br>
                {st.session_state.user_summary}
            </div>
            """, unsafe_allow_html=True)
            
        with c2:
            # color: #004020; 추가 -> 글자를 강제로 진한 녹색으로 지정
            st.markdown(f"""
            <div style="background-color:#e8fdf5; color:#004020; padding:15px; border-radius:10px;">
                <strong>🤖 AI Summary</strong><br><br>
                {ai_summary}
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        # --- 3. Reasoning (추론 과정 - NEW!) ---
        st.subheader("🧠 AI 트레이너의 추론 노트 (Insight)")
        st.info(ai_reasoning)

        st.divider()



        # --- 초기화 로직 (Callback 방식) ---
        def reset_training():
            # 1. 입력창 비우기 (위젯이 다시 그려지기 전에 값을 바꿔침)
            st.session_state["training_text"] = ""
            
            # 2. 나머지 데이터 삭제 및 단계 초기화
            keys_to_remove = ["analyze_result", "user_picks", "user_summary", "sentences"]
            for key in keys_to_remove:
                if key in st.session_state:
                    del st.session_state[key]
            st.session_state.step = 1

        # on_click 파라미터에 위에서 만든 함수를 연결합니다.
        st.button("🔄 새로운 텍스트로 훈련하기", use_container_width=True, on_click=reset_training)