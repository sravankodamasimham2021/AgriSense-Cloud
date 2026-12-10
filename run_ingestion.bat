@echo off
REM Fetches the latest NDVI for every registered field. Schedule this file with Windows Task Scheduler.
cd /d "%~dp0"
set GEE_PROJECT=rapid-pact-468114-t9
call venv\Scripts\activate
python ingest_satellite.py >> ingestion_log.txt 2>&1
