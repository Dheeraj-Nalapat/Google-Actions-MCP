import os

from dotenv import load_dotenv

load_dotenv()

google_auth_config = {
    "GOOGLE_APPLICATION_CREDENTIALS_PATH": os.getenv("GOOGLE_APPLICATION_CREDENTIALS_PATH"),
    "GOOGLE_APPLICATION_CREDENTIALS": os.getenv("GOOGLE_APPLICATION_CREDENTIALS"),
    "GOOGLE_CLOUD_PROJECT": os.getenv("GOOGLE_CLOUD_PROJECT"),
    "GOOGLE_CLOUD_LOCATION": os.getenv("GOOGLE_CLOUD_LOCATION"),
    "GOOGLE_API_KEY": os.getenv("GOOGLE_API_KEY"),
}
