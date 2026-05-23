@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo 正在启动 yao_2 主工具箱...
echo 固定地址：http://localhost:8501
echo 如果浏览器没有自动打开，请复制上面的地址到浏览器。
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -m streamlit run hello.py --server.port 8501 --server.address localhost
) else (
    python -m streamlit run hello.py --server.port 8501 --server.address localhost
)

pause
