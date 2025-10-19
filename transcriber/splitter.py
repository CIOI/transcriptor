from pydub import AudioSegment
import math


def audio_splitter(audio_file, chunk_duration=20 * 60 * 1000):  # 20분을 밀리초로 변환
    """오디오 파일을 20분 단위로 분할"""
    # m4a 파일 직접 로드
    audio = AudioSegment.from_file(audio_file, format="m4a")

    # 청크 개수 계산
    duration = len(audio)
    chunks = math.ceil(duration / chunk_duration)

    chunk_files = []

    # 청크별로 분할하여 저장
    for i in range(chunks):
        start = i * chunk_duration
        end = min((i + 1) * chunk_duration, duration)

        chunk = audio[start:end]
        chunk_path = f"{audio_file.rsplit('.', 1)[0]}_chunk_{i}.m4a"

        # m4a 형식 그대로 저장
        chunk.export(
            chunk_path,
            format="mp4",  # m4a는 mp4 컨테이너를 사용합니다
            parameters=["-acodec", "aac"],  # AAC 코덱 사용
        )
        chunk_files.append(chunk_path)

    return chunk_files


def text_splitter(text, chunk_size=1500):
    """텍스트를 1500단어 단위로 분할"""
    # 텍스트를 단어로 분할
    words = text.split()

    # chunk_size 단위로 단어들을 분할
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i : i + chunk_size])  # Noqa: E203
        chunks.append(chunk)

    return chunks
