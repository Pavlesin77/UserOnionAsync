from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.application.use_cases.get_deactivated_users import (
    get_deactivated_users,
    UserNotFoundError,
    NotSuperAdminError,
)
from app.application.use_cases.get_active_users import (
    get_active_users,
    UserNotFoundError,
    NotSuperAdminError,
)
from app.infrastructure.db.user_repo_impl import SQLAlchemyUserRepository

blp = Blueprint("UserQuery", __name__, url_prefix="/admin")
user_repo = SQLAlchemyUserRepository()


@blp.route("/deactivated-users")
class DeactivatedUsers(MethodView):

    @jwt_required()
    @blp.response(200)
    def get(self):
        requesting_user_id = get_jwt_identity()

        try:
            users = get_deactivated_users(
                user_repo=user_repo,
                requesting_user_id=requesting_user_id
            )
            return [
                {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "last_login_at": user.last_login_at,
                }
                for user in users
            ]

        except UserNotFoundError:
            abort(401, message="Neautorizovan korisnik")
        except NotSuperAdminError:
            abort(403, message="Samo superadmin korisnici mogu da pristupe")
        except Exception as e:
            abort(500, message=f"Greška: {str(e)}")


@blp.route("/active-users")
class ActiveUsers(MethodView):

    @jwt_required()
    @blp.response(200)
    def get(self):
        requesting_user_id = get_jwt_identity()

        try:
            users = get_active_users(
                user_repo=user_repo,
                requesting_user_id=requesting_user_id
            )
            return [
                {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "last_login_at": user.last_login_at,
                }
                for user in users
            ]

        except UserNotFoundError:
            abort(401, message="Neautorizovan korisnik")
        except NotSuperAdminError:
            abort(403, message="Samo superadmin korisnici mogu da pristupe")

# from flask.views import MethodView
# from flask_smorest import Blueprint, abort
# from flask_jwt_extended import jwt_required, get_jwt_identity
# from app.application.use_cases.get_deactivated_users import get_deactivated_users, NotSuperAdminError
# from app.infrastructure.db.user_repo_impl import SQLAlchemyUserRepository
#
# blp = Blueprint("UserDeactivated", __name__, url_prefix="/admin")
# user_repo = SQLAlchemyUserRepository()
#
#
# @blp.route("/deactivated-users")
# class DeactivatedUsers(MethodView):
#
#     @jwt_required()
#     @blp.response(200)
#     def get(self):
#         # Dohvati trenutno prijavljenog korisnika iz JWT
#         current_user_id = get_jwt_identity()
#         current_user = user_repo.get_by_id(current_user_id)
#
#         if not current_user:
#             abort(401, message="Neautorizovan pristup")
#
#         # Provera da li je superadmin
#         if not current_user.is_superadmin:
#             abort(403, message="Pristup zabranjen: samo superadmin korisnici mogu da pristupe")
#
#         # Poziv use-case-a
#         users = get_deactivated_users(user_repo, current_user)
#
#         # Formatiranje rezultata
#         result = [
#             {
#                 "id": user.id,
#                 "username": user.username,
#                 "email": user.email,
#                 "last_login_at": user.last_login_at
#             }
#             for user in users
#         ]
#
#         return result
