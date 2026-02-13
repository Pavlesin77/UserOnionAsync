from flask.views import MethodView
from flask_smorest import Blueprint, abort
from app.presentation.http.schemas.user_schema import (UserCreateSchema, UserRegisterResponseSchema,
                                                       UserLoginSchema, UserLoginResponseSchema)
from app.application.use_cases.register_user import register_user, UserAlreadyExistsError
from app.application.use_cases.login_user import (login_user, UserNotFoundError,
                                                  InvalidPasswordError, InactiveUserError)
from app.infrastructure.db.user_repo_impl import SQLAlchemyUserRepository

blp = Blueprint("Users", __name__, url_prefix="/users")

user_repo = SQLAlchemyUserRepository()  # konkretna implementacija interfejsa


@blp.route("/register")
class UserRegister(MethodView):

    @blp.arguments(UserCreateSchema)
    @blp.response(201, UserRegisterResponseSchema)
    def post(self, user_data):
        try:
            # Prosleđuje se interfejs implementacija funkciji
            new_user = register_user(user_data, user_repo)
            return {
                "message": f"Korisnik {new_user.username} je uspešno registrovan.",
                "user": {
                    "username": new_user.username,
                    "email": new_user.email,
                    "is_admin": new_user.is_admin,
                    "is_superadmin": new_user.is_superadmin
                }
            }, 201

        except UserAlreadyExistsError as e:
            return {"message": str(e)}, 400


@blp.route("/login")
class UserLogin(MethodView):

    @blp.arguments(UserLoginSchema)
    @blp.response(200, UserLoginResponseSchema)
    def post(self, login_data):
        try:
            result = login_user(login_data, user_repo)
            return result, 200

        except UserNotFoundError:
            abort(401, message="Proverite da li ste pravilno uneli email/username i lozinku.")
        except InvalidPasswordError:
            abort(401, message="Proverite da li ste pravilno uneli email/username i lozinku.")
        except InactiveUserError:
            abort(403, message="Nalog je deaktiviran.")
