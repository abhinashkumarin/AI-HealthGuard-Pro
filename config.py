import os

class Config:
    SECRET_KEY = 'health_ai_secret_key'
    JWT_SECRET_KEY = 'jwt_secret_key_random'
    JWT_TOKEN_LOCATION = ['cookies']
    JWT_COOKIE_CSRF_PROTECT = False  # Development ke liye False rakha hai
    JWT_ACCESS_COOKIE_PATH = '/'