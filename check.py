import google.generativeai as genai
import toml # toml 라이브러리가 없으면 pip install toml 필요하지만, streamlit 깔면서 깔렸을 수도 있음

# secrets.toml 파일 위치를 수동으로 읽거나, 그냥 여기에 키를 잠시 넣어보세요
# (가장 확실한 테스트를 위해 방금 발급받은 키를 직접 넣으세요)
api_key = "AIzaSyAUk8__UeQgHy6QRV4A9pzlCvL5A3i2Fkg"

genai.configure(api_key=api_key)

print("=== 사용 가능한 모델 목록 ===")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"에러 발생: {e}")