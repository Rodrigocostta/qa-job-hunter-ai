$projectRoot = $PSScriptRoot

$python = "$projectRoot\.venv\Scripts\python.exe"

$env:PYTHONPATH = "$projectRoot\src"

& $python -m qa_job_hunter_ai.main