import os

API_KEY_ENV = "XAI_API_KEY"


def load_api_key(environ=None):
    environ = os.environ if environ is None else environ
    key = environ.get(API_KEY_ENV, "").strip()
    if not key:
        raise RuntimeError(f"{API_KEY_ENV} is not set. Copy .env.example to .env and export it in your shell.")
    return key
