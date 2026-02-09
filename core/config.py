import os
from dotenv import load_dotenv

load_dotenv()

def get_fdc_key() -> str:
    key = os.getenv("FDC_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "Missing FDC_API_KEY. Add it in GitHub Codespaces Secrets (recommended) "
            "or create a local .env file (do NOT commit it)."
        )
    return key
''
