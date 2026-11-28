"""DD-CLASS 启动入口（供 PyInstaller 打包使用）"""
import uvicorn
from app.main import app

if __name__ == "__main__":
    print("=" * 50)
    print("  DD-CLASS 班级管理系统")
    print("  正在启动服务...")
    print("=" * 50)
    print("  管理后台: http://localhost:8003/")
    print("  家长门户: http://localhost:8003/parent/")
    print("  API 文档: http://localhost:8003/docs")
    print("=" * 50)

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8003,
        log_level="info",
    )
