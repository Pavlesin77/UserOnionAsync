from app.infrastructure.services.audit_logger import create_audit_log


class UserNotFoundError(Exception):
    pass


class NotSuperAdminError(Exception):
    pass


def get_active_users(user_repo, requesting_user_id: int):
    """
    Dohvata sve aktivne korisnike (is_active=True).
    Samo superadmin može da izvrši ovu operaciju.
    """

    requesting_user = user_repo.get_by_id(requesting_user_id)
    if not requesting_user:
        create_audit_log(
            actor_id=requesting_user_id,
            target_id="users",
            action="Neuspešan pokušaj dohvatanja aktivnih korisnika: korisnik ne postoji"
        )
        raise UserNotFoundError("Korisnik koji pokreće operaciju ne postoji")

    if not requesting_user.is_superadmin:
        create_audit_log(
            actor_id=requesting_user.id,
            target_id="users",
            action="Neuspešan pokušaj dohvatanja aktivnih korisnika: nema superadmin privilegiju"
        )
        raise NotSuperAdminError("Samo superadmin može da vidi aktivne korisnike")

    users = user_repo.get_by_active_status(is_active=True)

    create_audit_log(
        actor_id=requesting_user.id,
        target_id="users",
        action=f"Uspešno dohvaćeni aktivni korisnici (count={len(users)})"
    )

    return users
