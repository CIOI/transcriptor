from openai import AsyncOpenAI
from transcriber.splitter import audio_splitter
import os
from dotenv import load_dotenv

load_dotenv()


class SpeechToText:
    def __init__(self, api_key):
        self.client = AsyncOpenAI(api_key=api_key)

    async def transcribe_audio(self, audio_file):
        """오디오 파일을 텍스트로 변환"""
        try:
            # 오디오 파일을 20분 단위로 분할
            audio_chunks = audio_splitter(audio_file)
            print(audio_chunks)
            full_transcription = ""

            # 각 청크별로 텍스트 변환

            async def transcribe_chunk(chunk):
                print(f"{chunk} 청크 변환 중")
                try:
                    with open(chunk, "rb") as file:
                        transcription = await self.client.audio.transcriptions.create(
                            model="gpt-4o-transcribe",
                            file=file,
                            language="fr",
                            prompt="""
                            La conversation suivante est un cours sur l'Union européenne
                            """,
                        )
                    print(f"{chunk} 청크 변환 완료")
                    return transcription.text
                except Exception as e:
                    print(f"{chunk} 청크 변환 실패: {e}")
                    raise
                finally:
                    try:
                        os.remove(chunk)
                        print(f"{chunk} 청크 삭제 완료")
                    except Exception as e:
                        print(f"{chunk} 청크 삭제 실패: {e}")

            # 병렬로 모든 청크 변환
            import asyncio

            tasks = [transcribe_chunk(chunk) for chunk in audio_chunks]
            results = await asyncio.gather(*tasks)
            for result in results:
                print(f"result chunk: {len(result)}")
            full_transcription = " ".join(results)
            return full_transcription.strip()

        except Exception as e:
            print(f"Error during transcription: {e}")
            return None
