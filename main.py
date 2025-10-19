import os
from transcriber import SpeechToText
from dotenv import load_dotenv
from glob import glob
import asyncio

# .env 파일 로드
load_dotenv()


async def one_voice(stt: SpeechToText, audio_file: str):

    if not os.path.exists(audio_file):
        print("파일을 찾을 수 없습니다.")
        return

    text = await stt.transcribe_audio(audio_file)
    if text:
        print(f"변환된 텍스트: {text}")

        # transcription 저장 경로 설정
        trans_dir = os.path.join("text", "transcription")
        os.makedirs(trans_dir, exist_ok=True)

        filename = os.path.basename(audio_file).rsplit(".", 1)[0] + ".txt"
        trans_file = os.path.join(trans_dir, filename)

        with open(trans_file, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"텍스트가 {trans_file}에 저장되었습니다.")
    else:
        print("텍스트 변환에 실패했습니다.")


async def main():
    # input 디렉토리의 모든 .m4a 파일을 자동으로 가져옴 (프로젝트 내부 경로)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(base_dir, "input")
    voice_list = glob(os.path.join(input_dir, "*.m4a"))
    # API 키 설정
    api_key = os.getenv("OPENAI_API_KEY")

    # API 키가 없으면 직접 설정
    if not api_key:
        raise ValueError("Please set OPENAI_API_KEY environment variable")

    # Speech-to-Text 객체 생성
    stt = SpeechToText(api_key)
    tasks = []
    for voice in voice_list:
        if not os.path.exists(voice):
            print(f"파일을 찾을 수 없습니다. {voice}")
            continue  # 파일이 없으면 다음 파일로 넘어감

        tasks.append(one_voice(stt, voice))
    # 병렬 실행
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
