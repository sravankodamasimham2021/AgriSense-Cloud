@echo off
REM Starts the FastAPI gateway and the web app together. The web app then calls the models through the API.
cd /d "%~dp0"
call venv\Scripts\activate
set GEE_PROJECT=rapid-pact-468114-t9
set AGRISENSE_PASSWORD=Shyam123
set AGRISENSE_API_URL=http://127.0.0.1:8000
start "AgriSense API" cmd /k "uvicorn api:app --host 127.0.0.1 --port 8000"
echo Waiting for the API to start...
timeout /t 8 >nul
streamlit run app.py --server.port 8501
