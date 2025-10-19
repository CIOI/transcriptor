#!/bin/bash
# macOS double-clickable launcher to run main.py with python3

# Move to the directory containing this script (the project root)
cd "$(dirname "$0")" || exit 1

# Activate virtual environment if present
if [ -f ".venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  source ".venv/bin/activate"
else
  echo ".venv 가상환경을 찾지 못했습니다. 필요시 생성: python3 -m venv .venv"
fi

# Ensure python3 is available
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 가 설치되어 있지 않습니다. python.org 에서 설치한 뒤 다시 시도하세요."
  echo
  read -n 1 -s -r -p "계속하려면 아무 키나 누르세요..."
  echo
  exit 1
fi

# Preview input files and confirm before running
input_dir="$PWD/input"
files=()
for f in "$input_dir"/*.m4a; do
  [ -e "$f" ] || break
  files+=("$f")
done

count=${#files[@]}
echo "" 
echo "처리 대상 파일 목록 (${count}개):"
if [ "$count" -eq 0 ]; then
  echo " - (없음) input 폴더에 .m4a 파일이 없습니다."
else
  for f in "${files[@]}"; do
    echo " - $(basename "$f")"
  done
fi
echo ""
 
# Detect already-converted outputs to avoid token waste
text_dir="$PWD/text/transcription"
dups=()
if [ -d "$text_dir" ] && [ "$count" -gt 0 ]; then
  for f in "${files[@]}"; do
    base="$(basename "$f")"
    name_no_ext="${base%.*}"
    out="$text_dir/$name_no_ext.txt"
    if [ -f "$out" ]; then
      dups+=("$base")
    fi
  done
fi

if [ "${#dups[@]}" -gt 0 ]; then
  echo "이미 변환된 파일이 포함되어 있습니다 (${#dups[@]}개):"
  for d in "${dups[@]}"; do
    echo " - $d -> text/transcription/${d%.*}.txt 존재"
  done
  echo ""
  echo "토큰 낭비를 방지하기 위해 변환된 파일을 삭제한 후 다시 실행해 주세요."
  read -n 1 -s -r -p "Enter 를 누르면 종료합니다..." _
  echo
  exit 1
fi

read -r -p "위 목록이 맞다면 Enter 를 누르세요. 취소는 Ctrl+C: " _

# Run the application
python3 "main.py"
exit_code=$?

if [ "$exit_code" -ne 0 ]; then
  echo ""
  echo "api 토큰이 부족합니다 HO 에게 연락해 주세요"
fi

echo
echo "작업이 종료되었습니다. 종료 코드: ${exit_code}"
read -n 1 -s -r -p "창을 닫으려면 아무 키나 누르세요..."
echo

exit "$exit_code"


