# 💎 Brevity: Insight Training

**Brevity**는 긴 글을 읽고 핵심을 파악하는 능력을 기르기 위한 **AI 기반 문해력 훈련 도구**입니다.
사용자가 핵심 문장을 찾고 요약하면, Google Gemini AI가 트레이너가 되어 1:1 피드백과 추론 과정을 제공합니다.

## 🚀 주요 기능 (Features)

1.  **Selection (선별):** - 긴 텍스트에서 논리적 흐름(Context-Problem-Solution)을 관통하는 핵심 3문장을 찾습니다.
    - AI의 선택과 비교하여 나의 선별력을 점검합니다.
    
2.  **Condensation (압축):**
    - 전체 내용을 40자 이내의 한 문장으로 압축하는 훈련을 합니다.
    - AI의 요약문과 나란히 비교하며 더 나은 표현을 배웁니다.

3.  **Reasoning (추론):**
    - 단순히 정답만 알려주는 것이 아니라, AI가 *왜* 그 문장을 선택했는지 논리적 추론 과정을 설명해 줍니다.

## 🛠️ 기술 스택 (Tech Stack)

* **Language:** Python 3.12
* **Framework:** Streamlit (Web UI)
* **AI Model:** Google Gemini 2.0 Flash / Pro
* **NLP:** kss (Korean Sentence Splitter)

## 📸 실행 화면
(여기에 나중에 실행 화면 캡처 이미지를 넣으시면 좋습니다)

## 👨‍💻 개발자 노트
이 프로젝트는 개인의 문해력 향상을 위해 개발되었습니다. 
Gemini API를 활용하여 비용 효율적이고 빠르며, 반응형 웹으로 PC와 모바일 모두에서 훈련 가능합니다.