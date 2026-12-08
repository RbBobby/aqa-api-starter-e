import os

BASE_URL = os.getenv("API_BASE_URL", "https://automationexercise.com/api").rstrip("/")
TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

MESSAGE_PUT_BRANDS = "This request method is not supported."

USER_EXISTS = "User exists!"

USER_NAME = "Alex"
USER_EMAIL = "qwertyfwebwqhfb@frjqew.ewr"
USER_PASSWORD = "1234567890"