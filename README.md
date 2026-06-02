# 엄마용 쉬운 PPT 만들기 - PC 버전

이 버전은 Android 앱 없이 컴퓨터 브라우저에서 바로 실행합니다.

## Windows에서 실행

1. ZIP 압축을 풉니다.
2. 폴더 안의 `run_windows.bat`를 더블클릭합니다.
3. 자동으로 브라우저가 열립니다.
4. 주제를 입력하고 `PPT 만들기`를 누릅니다.
5. PPT 파일이 다운로드됩니다.

## WSL 또는 Mac에서 실행

```bash
cd pc_ppt_maker_mvp
chmod +x run_wsl_or_mac.sh
./run_wsl_or_mac.sh
```

그 다음 브라우저에서 엽니다.

```text
http://localhost:8000
```

## 주의

첫 실행 시 Python 패키지를 설치하므로 시간이 조금 걸릴 수 있습니다.

이 첫 버전은 인터넷 검색/AI API 없이 10장짜리 기본 PPT 구조를 생성합니다.
다음 단계에서는 OpenAI API를 붙여서 주제별 실제 내용을 생성하게 만들 수 있습니다.