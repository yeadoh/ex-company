# 파이썬 3.11 slim 버전 사용
FROM python:3.11-slim

WORKDIR /app

# 1. 라이브러리 설치
# (터미널 위치가 '02-board-guest...' 폴더일 테니, 그 안의 app/requirements.txt를 지목)
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2. 코드 복사 (가장 중요!)
# 로컬의 app/ 폴더 '안에 있는 내용물들'을 컨테이너의 현재 위치(/app)로 전부 쏟아붓습니다.
COPY app/ .

# 포트 개방
EXPOSE 8000

# 3. FastAPI 실행
# 이제 /app 폴더 안에 main.py가 바로 있으니, 깔끔하게 main:app 으로 실행합니다!
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]