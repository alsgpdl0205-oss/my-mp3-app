import streamlit as st
import requests

st.set_page_config(page_title="나만의 유튜브 브라우저", page_icon="🎵", layout="wide")
st.markdown("### 🎵 나만의 유튜브 브라우저 & MP3 추출기")

url = st.text_input("유튜브 영상 링크를 붙여넣으세요:", placeholder="https://youtu.be...")

if url:
    # 브라우저 화면에서 유튜브 영상 바로 재생
    st.video(url)

    if st.button("📥 지금 보고 있는 영상 MP3로 저장하기", type="primary", use_container_width=True):
        with st.spinner("음원 추출 서버와 연결 중입니다..."):
            try:
                # 오픈소스 추출 엔진 API 호출 (클라우드 IP 차단 우회)
                api_url = "https://cobalt.tools"
                headers = {
                    "Accept": "application/json",
                    "Content-Type": "application/json"
                }
                payload = {
                    "url": url,
                    "isAudioOnly": True,
                    "aFormat": "mp3"
                }
                
                res = requests.post(api_url, json=payload, headers=headers, timeout=15)
                data = res.json()

                if data.get("status") in ["stream", "redirect"] and data.get("url"):
                    download_link = data["url"]
                    st.success("✅ 추출 준비 완료! 아래 버튼을 눌러 저장하세요.")
                    st.link_button(
                        label="⬇️ 스마트폰 파일함에 MP3 바로 다운로드",
                        url=download_link,
                        type="primary",
                        use_container_width=True
                    )
                else:
                    st.error(f"추출 실패: {data.get('text', '다른 영상 링크로 시도해 보세요.')}")
            except Exception as e:
                st.error(f"서버 연결 오류: {e}")
