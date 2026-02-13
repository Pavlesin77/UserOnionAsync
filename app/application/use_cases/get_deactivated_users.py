from app.infrastructure.services.audit_logger import create_audit_log


class UserNotFoundError(Exception):
    pass


class NotSuperAdminError(Exception):
    pass


def get_deactivated_users(user_repo, requesting_user_id: int):
    """
    Dohvata sve deaktivirane korisnike (is_active=False).
    Samo superadmin može da izvrši ovu operaciju.
    """

    # 1. Dohvati korisnika koji pokreće operaciju
    requesting_user = user_repo.get_by_id(requesting_user_id)
    if not requesting_user:
        create_audit_log(
            actor_id=requesting_user_id,
            target_id="users",
            action="Neuspešan pokušaj dohvatanja deaktiviranih korisnika: korisnik ne postoji"
        )
        raise UserNotFoundError("Korisnik koji pokreće operaciju ne postoji")

    # 2. Provera superadmin privilegije
    if not requesting_user.is_superadmin:
        create_audit_log(
            actor_id=requesting_user.id,
            target_id="users",
            action="Neuspešan pokušaj dohvatanja deaktiviranih korisnika: nema superadmin privilegije"
        )
        raise NotSuperAdminError("Samo superadmin može da vidi deaktivirane korisnike")

    # 3. Dohvatanje deaktiviranih korisnika
    users = user_repo.get_by_active_status(is_active=False)

    # 4. Audit log za uspešnu akciju
    create_audit_log(
        actor_id=requesting_user.id,
        target_id="users",
        action=f"Uspešno dohvaćeni deaktivirani korisnici (count={len(users)})"
    )

    return users

# class NotSuperAdminError(Exception):
#     pass
#
#
# def get_deactivated_users(user_repo, requesting_user):
#     """
#     Dohvata sve deaktivirane korisnike.
#     Proverava da li je korisnik superadmin.
#     """
#     if not requesting_user.is_superadmin:
#         raise NotSuperAdminError("Pristup zabranjen: samo superadmin može da vidi deaktivirane korisnike")
#
#     return user_repo.get_by_active_status(is_active=False)
