from flask_jwt_extended import create_access_token


class JWTService:
    @staticmethod
    def generate(user):
        return create_access_token(identity=user.id)
