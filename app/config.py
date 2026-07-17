from decouple import config


class Config:

    SECRET_KEY = config("SECRET_KEY")

    JWT_SECRET_KEY = config("JWT_SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = config("DATABASE_URL")

    SQLALCHEMY_TRACK_MODIFICATIONS = False



class DevelopmentConfig(Config):

    DEBUG = True



class ProductionConfig(Config):

    DEBUG = False