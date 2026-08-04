from decouple import config


class Config:

    SECRET_KEY = config("SECRET_KEY")

    JWT_SECRET_KEY = config("JWT_SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = config("DATABASE_URL")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    
    # PAYSTACK
    PAYSTACK_SECRET_KEY = config("PAYSTACK_SECRET_KEY")
    PAYSTACK_PUBLIC_KEY = config("PAYSTACK_PUBLIC_KEY")
    MAIL_SERVER = config("MAIL_SERVER")
    MAIL_PORT = config("MAIL_PORT", cast=int)
    MAIL_USE_TLS = config("MAIL_USE_TLS", cast=bool)
    MAIL_USE_SSL = config("MAIL_USE_SSL", cast=bool)
    MAIL_USERNAME = config("MAIL_USERNAME")
    MAIL_PASSWORD = config("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = config("MAIL_DEFAULT_SENDER")


class DevelopmentConfig(Config):

    DEBUG = True


class ProductionConfig(Config):

    DEBUG = False