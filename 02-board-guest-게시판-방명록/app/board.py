from fastapi import APIRouter
from fastapi.responses import HTMLResponse
import time
import os
import pymysql

router = APIRouter()

# 실제 DB 연결 로직
def connect_to_db():
    try:
        # .env 파일에서 정보 가져오기
        host = os.getenv("DB_HOST")
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        database = os.getenv("DB_NAME")
        port = int(os.getenv("DB_PORT", 3306))

        # DB 연결 시도
        connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            connect_timeout=5 # 5초 안에 연결 안 되면 에러 발생시키기
        )
        
        # 연결이 잘 되었는지 확인만 하는 용도이므로 바로 닫습니다.
        connection.close()
        print("✅ DB 연결 성공!")
        return True

    except Exception as e:
        # 연결 실패 시 터미널에 에러 원인 출력
        print(f"❌ DB Error: {e}")
        return False

# 1. 화면을 그려주는 엔드포인트 (도메인/board 접속 시)
@router.get("", response_class=HTMLResponse)
def get_board_page():
    html_content = """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>게시판 서비스 (클러스터 A)</title>
        <style>
            body { font-family: sans-serif; text-align: center; padding: 50px; }
            button { padding: 10px 20px; font-size: 16px; cursor: pointer; background-color: #007bff; color: white; border: none; border-radius: 5px; }
            button:hover { background-color: #0056b3; }
            #result { margin-top: 20px; font-size: 24px; font-weight: bold; }
            .ok { color: green; }
            .fail { color: red; }
        </style>
    </head>
    <body>
        <h2>📋 게시판 서비스에 오신 것을 환영합니다</h2>
        <p>현재 클러스터 A의 FastAPI 서버에서 응답하고 있습니다.</p>
        
        <button onclick="checkDB()">DB 연결 상태 확인하기</button>
        <div id="result">결과 대기 중...</div>

        <br><br>
        <a href="/">⬅️ 메인으로 돌아가기</a>

        <script>
            // 버튼 클릭 시 실행되는 자바스크립트 함수
            async function checkDB() {
                const resultDiv = document.getElementById("result");
                resultDiv.innerHTML = "DB 연결 시도 중... ⏳";
                resultDiv.className = ""; // 색상 초기화

                try {
                    // FastAPI의 다른 엔드포인트를 호출
                    const response = await fetch('/board/api/check-db');
                    const data = await response.json();

                    if (data.status === "OK") {
                        resultDiv.innerHTML = "✅ DB 연결 성공 (OK)";
                        resultDiv.className = "ok";
                    } else {
                        resultDiv.innerHTML = "❌ DB 연결 실패";
                        resultDiv.className = "fail";
                    }
                } catch (error) {
                    resultDiv.innerHTML = "❌ 서버 통신 에러";
                    resultDiv.className = "fail";
                }
            }
        </script>
    </body>
    </html>
    """
    return html_content

# 2. 버튼을 누르면 호출되는 "순수 데이터" API 엔드포인트
@router.get("/api/check-db")
def api_check_db():
    if connect_to_db():
        return {"status": "OK"}
    else:
        return {"status": "FAILED"}