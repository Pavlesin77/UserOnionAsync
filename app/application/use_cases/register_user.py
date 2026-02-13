from werkzeug.security import generate_password_hash
from app.domain.entities.user import User
# from app.infrastructure.db.models import User as UserModel
from app.infrastructure.services.audit_logger import create_audit_log


class UserAlreadyExistsError(Exception):
    pass


def register_user(user_data: dict, user_repo):
    """
    Registruje novog korisnika.
    user_repo je interfejs koji zna samo šta treba da radi, ne i kako.
    """

    # 1. Provera duplikata
    if user_repo.get_by_username_or_email(user_data["username"], user_data["email"]):
        raise UserAlreadyExistsError("Korisnik sa tim username-om ili email-om već postoji.")

    # 2. Prvi korisnik → superadmin
    is_first_user = user_repo.count() == 0

    # 3. Kreiranje SQLAlchemy model instance
    new_user = User(
        username=user_data["username"],
        email=user_data["email"],
        password_hash=generate_password_hash(user_data["password"]),
        is_active=True,
        is_admin=is_first_user,
        is_superadmin=is_first_user
    )
    # 4. Čuvanje korisnika kroz interfejs
    user_repo.add(new_user)

    # 5. Audit log
    create_audit_log(
        actor_id=new_user.username,
        target_id=new_user.username,
        action=f"Korisnik '{new_user.username}' je registrovan."
    )

    return new_user
