from fastapi import FastAPI
from board import router as board_router
from guest import router as guest_router

app = FastAPI()

# Nginx에서 /board, /guest로 넘어온 요청을 각각의 파일로 연결해줍니다.
app.include_router(board_router, prefix="/board")
app.include_router(guest_router, prefix="/guest")