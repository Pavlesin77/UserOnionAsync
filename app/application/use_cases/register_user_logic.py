from werkzeug.security import generate_password_hash
from app.domain.entities.user import User


class UserAlreadyExistsError(Exception):
    pass


def register_user_logic(user_data: dict, existing_users: list):
    """
    Registracija korisnika bez baze.
    - user_data: dict sa 'username', 'email', 'password'
    - existing_users: lista postojećih User entiteta
    """

    # 1. Provera duplikata
    for u in existing_users:
        if u.username == user_data["username"] or u.email == user_data["email"]:
            raise UserAlreadyExistsError("Korisnik sa tim username-om ili email-om već postoji.")

    # 2. Prvi korisnik → superadmin
    is_first_user = len(existing_users) == 0

    # 3. Kreiranje entiteta korisnika (domain)
    new_user = User(
        id=None,
        username=user_data["username"],
        email=user_data["email"],
        password_hash=generate_password_hash(user_data["password"]),
        is_admin=is_first_user,
        is_superadmin=is_first_user
    )

    # 4. Vraća kreiran entitet
    return new_user
