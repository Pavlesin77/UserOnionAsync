from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import current_app
from app.application.use_cases.deactivate_inactive_users import (
    deactivate_inactive_users,
    UserNotFoundError,
    NotSuperAdminError,
    NoUsersToDeactivate
)
from app.infrastructure.db.user_repo_impl import SQLAlchemyUserRepository

blp = Blueprint("UserAdmin", __name__, url_prefix="/admin")
user_repo = SQLAlchemyUserRepository()


@blp.route("/deactivate-inactive-users")
class DeactivateInactiveUsers(MethodView):

    @jwt_required()
    @blp.response(202)
    def post(self):
        current_user_id = get_jwt_identity()

        try:
            current_app.queue.enqueue(deactivate_inactive_users,
                                      # type: ignore
                                      user_repo=user_repo,
                                      requesting_user_id=current_user_id
                                      )
            return {"message": "Zadatak za deaktivaciju neaktivnih korisnika je prihvaćen."}, 202

        except UserNotFoundError:
            abort(401, message="Neautorizovan korisnik")
        except NotSuperAdminError:
            abort(403, message="Samo superadmin korisnici mogu da izvrše ovu operaciju")
        except NoUsersToDeactivate:
            abort(400, message="Nema korisnika za deaktivaciju")
        except Exception as e:
            abort(500, message=f"Greška pri izvršavanju zadatka: {str(e)}")

# from flask.views import MethodView
# from flask_smorest import Blueprint, abort
# from flask_jwt_extended import jwt_required, get_jwt_identity
# from flask import current_app
# from app.application.use_cases.deactivate_inactive_users import deactivate_inactive_users
# from app.infrastructure.db.user_repo_impl import SQLAlchemyUserRepository
#
# # Blueprint sa prefiksom /admin
# blp = Blueprint("UserAdmin", __name__, url_prefix="/admin")
#
# user_repo = SQLAlchemyUserRepository()
#
#
# @blp.route("/deactivate-inactive-users")
# class DeactivateInactiveUsers(MethodView):
#
#     @jwt_required()
#     @blp.response(202)
#     def post(self):
#         # Dohvati trenutno prijavljenog korisnika iz JWT
#         current_user_id = get_jwt_identity()
#         current_user = user_repo.get_by_id(current_user_id)
#
#         # Provera da li je superadmin
#         if not current_user or not current_user.is_superadmin:
#             abort(403, message="Samo superadmin korisnici mogu da pokreću ovu operaciju.")
#
#         # Enqueue zadatak u worker preko current_app.queue
#         try:
#             current_app.queue.enqueue(deactivate_inactive_users, user_repo=user_repo)  # type: ignore
#         except Exception as e:
#             abort(500, message=f"Greška pri enqueue-u zadatka: {str(e)}")
#
#         return {
#             "message": "Zadatak za deaktivaciju neaktivnih korisnika je prihvaćen i izvršiće se asinhrono."
#         }
