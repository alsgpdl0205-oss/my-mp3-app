import streamlit as st
import yt_dlp
from pathlib import Path

st.set_page_config(page_title="나만의 유튜브 브라우저", page_icon="🎵", layout="wide")
st.markdown("### 🎵 나만의 유튜브 브라우저 & MP3 추출기")

url = st.text_input("유튜브 영상 링크를 붙여넣으세요:", placeholder="https://youtu.be...")

if url:
    st.video(url)

    if st.button("📥 지금 보고 있는 영상 MP3로 저장하기", type="primary", use_container_width=True):
        save_path = Path("temp_mp3")
        save_path.mkdir(exist_ok=True)
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': str(save_path / '%(title)s.%(ext)s'),
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'ios', 'web']
                }
            },
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'noplaylist': True,
        }

        try:
            with st.spinner("음원을 추출하고 변환하는 중입니다..."):
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    filename = Path(ydl.prepare_filename(info)).with_suffix('.mp3')

            st.success(f"추출 완료: {filename.name}")
            
            with open(filename, "rb") as file:
                st.download_button(
                    label="⬇️ 스마트폰 파일함에 MP3 다운로드",
                    data=file,
                    file_name=filename.name,
                    mime="audio/mpeg",
                    use_container_width=True
                )
        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")
