from werkzeug.security import check_password_hash
from datetime import datetime, timezone
from app.infrastructure.services.jwt_service import JWTService
from app.infrastructure.services.audit_logger import create_audit_log


class UserNotFoundError(Exception):
    pass


class InvalidPasswordError(Exception):
    pass


class InactiveUserError(Exception):
    pass


def login_user(user_data: dict, user_repo):
    """
    Login use-case.
    user_data: dict sa 'login' (username ili email) i 'password'
    user_repo: implementacija UserRepository interfejsa
    """

    login_value = user_data.get("login")
    password = user_data.get("password")

    # 1. Dohvati korisnika po email-u ili username-u
    if "@" in login_value:
        user = user_repo.get_by_username_or_email(None, login_value)
    else:
        user = user_repo.get_by_username_or_email(login_value, None)

    if not user:
        create_audit_log(
            actor_id=login_value,
            target_id="self",
            action="Neuspešan login: korisnik ne postoji"
        )
        raise UserNotFoundError("Korisnik sa tim login-om ne postoji.")

    # 2. Provera lozinke
    if not check_password_hash(user.password_hash, password):
        create_audit_log(
            actor_id=user.id,
            target_id="self",
            action="Neuspešan login: pogrešna lozinka"
        )
        raise InvalidPasswordError("Lozinka nije ispravna.")

    # 3. Provera da li je nalog aktivan
    if not user.is_active:
        create_audit_log(
            actor_id=user.id,
            target_id="self",
            action="Neuspešan login: nalog deaktiviran"
        )
        raise InactiveUserError("Nalog je deaktiviran.")

    # 4. Ažuriranje last_login_at
    user.last_login_at = datetime.now(timezone.utc)
    user_repo.update(user)  # repository implementira commit

    # 5. Audit log za uspešan login
    create_audit_log(
        actor_id=user.id,
        target_id=user.id,
        action=f"Uspešan login"
    )

    # 6. Generisanje JWT tokena preko servisa
    token = JWTService.generate(user)

    # 7. Vraćanje tokena i poruke
    return {
        "message": f"Uspešna prijava. Dobrodošao {user.username}.",
        "access_token": token,
        "user_id": user.id
    }
