from fastapi import FastAPI, Form
from fastapi.responses import FileResponse, HTMLResponse
from pptx import Presentation
from pptx.util import Inches, Pt
from pathlib import Path
import uuid

app = FastAPI(title="엄마용 쉬운 PPT 만들기")

OUTPUT_DIR = Path("generated_ppts")
OUTPUT_DIR.mkdir(exist_ok=True)

HTML = """
<!doctype html>
<html lang="ko">
<head>
    <meta charset="utf-8">
    <title>쉬운 PPT 만들기</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f6f7fb;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 720px;
            margin: 60px auto;
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 6px 24px rgba(0,0,0,0.08);
        }
        h1 {
            font-size: 34px;
            margin-bottom: 10px;
        }
        p {
            font-size: 18px;
            color: #555;
        }
        label {
            display: block;
            margin-top: 24px;
            font-size: 20px;
            font-weight: bold;
        }
        input, select {
            width: 100%;
            padding: 16px;
            margin-top: 8px;
            font-size: 20px;
            border-radius: 12px;
            border: 1px solid #ccc;
            box-sizing: border-box;
        }
        button {
            width: 100%;
            margin-top: 32px;
            padding: 20px;
            font-size: 24px;
            font-weight: bold;
            border: 0;
            border-radius: 14px;
            background: #2563eb;
            color: white;
            cursor: pointer;
        }
        button:hover {
            background: #1d4ed8;
        }
        .note {
            margin-top: 24px;
            font-size: 16px;
            color: #777;
        }
        .example {
            background: #f1f5f9;
            padding: 16px;
            border-radius: 12px;
            margin-top: 20px;
            font-size: 17px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>쉬운 PPT 만들기</h1>
        <p>주제만 입력하면 10장짜리 발표용 PPT를 만들어줍니다.</p>

        <form method="post" action="/generate">
            <label>발표 주제</label>
            <input name="topic" placeholder="예: 치매 예방법" required>

            <label>발표 대상</label>
            <select name="audience">
                <option value="어르신">어르신</option>
                <option value="초보자">초보자</option>
                <option value="학생">학생</option>
                <option value="직장인">직장인</option>
                <option value="일반인">일반인</option>
            </select>

            <label>발표 시간</label>
            <select name="minutes">
                <option value="10">10분</option>
                <option value="20">20분</option>
                <option value="30" selected>30분</option>
                <option value="40">40분</option>
            </select>

            <button type="submit">PPT 만들기</button>
        </form>

        <div class="example">
            예시 주제: 치매 예방법, 일본 여행 준비, 스마트폰 사용법, 당뇨 관리, 노후 자산관리
        </div>

        <div class="note">
            첫 버전은 인터넷 검색 없이 기본 구조의 PPT를 만듭니다. 이후 AI 검색/요약 기능을 붙이면 더 좋아집니다.
        </div>
    </div>
</body>
</html>
"""


def make_slide(prs, title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title

    body = slide.placeholders[1].text_frame
    body.clear()

    for i, bullet in enumerate(bullets):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = bullet
        p.font.size = Pt(22)
        p.level = 0


def generate_basic_outline(topic: str, audience: str, minutes: int):
    return [
        ("발표 제목", [topic, f"대상: {audience}", f"예상 발표 시간: {minutes}분"]),
        ("오늘의 목표", [f"{topic}의 핵심 개념 이해", "중요한 배경과 필요성 파악", "실생활에서 적용할 방법 정리"]),
        (f"{topic}이란?", [f"{topic}의 기본 의미", "왜 중요한 주제인지", "누구에게 필요한 정보인지"]),
        ("배경과 필요성", ["최근 관심이 높아진 이유", "일상생활 또는 사회적 영향", "쉽게 오해하는 부분"]),
        ("핵심 내용 1", ["가장 중요한 포인트", "쉬운 예시", "기억해야 할 키워드"]),
        ("핵심 내용 2", ["두 번째 핵심 포인트", "주의해야 할 점", "실제 사례"]),
        ("실천 방법", ["오늘부터 할 수 있는 행동", "단계별 접근 방법", "지속 가능한 습관 만들기"]),
        ("주의사항", ["과장된 정보 경계", "개인 상황에 맞게 판단", "필요하면 전문가 상담"]),
        ("요약", ["핵심 메시지 3가지", "가장 먼저 실천할 것", "주변 사람과 나눌 내용"]),
        ("질문과 답변", ["궁금한 점 질문", "함께 생각해볼 문제", "마무리 인사"]),
    ]


@app.get("/", response_class=HTMLResponse)
def home():
    return HTML


@app.post("/generate")
def generate_ppt(
    topic: str = Form(...),
    audience: str = Form("어르신"),
    minutes: int = Form(30)
):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    outline = generate_basic_outline(topic, audience, minutes)

    for title, bullets in outline:
        make_slide(prs, title, bullets)

    filename = f"{topic}_발표자료_{uuid.uuid4().hex[:6]}.pptx"
    safe_filename = "".join(c if c.isalnum() or c in "._-가-힣" else "_" for c in filename)
    file_path = OUTPUT_DIR / safe_filename
    prs.save(file_path)

    return FileResponse(
        file_path,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        filename=safe_filename
    )