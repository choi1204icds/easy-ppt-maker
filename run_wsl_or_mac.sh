#!/usr/bin/env bash
echo "쉬운 PPT 만들기 프로그램을 시작합니다."

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "브라우저에서 아래 주소를 여세요:"
echo "http://localhost:8000"
echo ""

uvicorn main:app --host 127.0.0.1 --port 8000 --reload