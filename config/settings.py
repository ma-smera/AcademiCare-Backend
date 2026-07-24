from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    AWS_ACCESS_KEY_ID: str = None
    AWS_SECRET_ACCESS_KEY: str = None
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: str = None
    FIREBASE_CREDENTIALS_PATH: str = None
    SECRET_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()
