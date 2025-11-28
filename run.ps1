# PowerShell 실행 스크립트
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$env:PYTHONIOENCODING = "utf-8"

# 현재 스크립트가 있는 디렉토리로 이동
Set-Location $PSScriptRoot

# Streamlit 실행
python -m streamlit run app.py

