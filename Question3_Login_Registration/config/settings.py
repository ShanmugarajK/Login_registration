import os

BASE_URL = os.getenv("FORMS_BASE_URL", "https://qapracticehub.com/#forms")
WAIT_TIMEOUT = int(os.getenv("WAIT_TIMEOUT", "15"))
HEADLESS = os.getenv("HEADLESS", "true").lower() not in {"0", "false", "no"}
