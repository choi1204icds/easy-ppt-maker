@echo off
chcp 65001 > nul
title 쉬운 PPT 만들기

echo ==========================================
echo 쉬운 PPT 만들기 프로그램을 시작합니다.
echo 처음 실행이면 필요한 파일을 설치합니다.
echo ==========================================

if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo 브라우저에서 아래 주소를 여세요:
echo http://localhost:8000
echo.
echo 종료하려면 이 창에서 Ctrl + C 를 누르세요.
echo.

start http://localhost:8000
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

pause