"""Entry point: uvicorn mailpilot.main:app --reload"""

from mailpilot.api.app import create_app

app = create_app()
