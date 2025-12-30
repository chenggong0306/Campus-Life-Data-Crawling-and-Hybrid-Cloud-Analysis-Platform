from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.dashboard import router as dashboard_router
from api.books import router as books_router
from api.prediction import router as prediction_router

app = FastAPI(
    title="图书馆数据分析平台",
    description="提供图书馆借阅数据分析API",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost",
        "http://127.0.0.1",
        "http://localhost:80",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(dashboard_router, prefix="/api")
app.include_router(books_router, prefix="/api")
app.include_router(prediction_router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "📚 图书馆数据分析平台 API", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

