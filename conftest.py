from dotenv import load_dotenv

# Carga variables de .env antes de correr los tests.
# Los fixtures `page`, `browser`, etc. los provee pytest-playwright.
load_dotenv()
