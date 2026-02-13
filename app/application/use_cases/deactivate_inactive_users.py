from datetime import datetime, timezone, timedelta
from app.infrastructure.services.audit_logger import create_audit_log
from app.extensions import db


class UserNotFoundError(Exception):
    pass


class NotSuperAdminError(Exception):
    pass


class NoUsersToDeactivate(Exception):
    pass


def deactivate_inactive_users(user_repo, requesting_user_id: int, days_inactive: int = 30,
                              batch_size: int = 1000,
                              max_retries: int = 3
                              ):
    """
    Deaktivacija korisnika koji nisu bili aktivni poslednjih `days_inactive` dana.
    Batch po batch, sa rollback-om i retry mehanizmom.
    """

    # 1. Dohvati korisnika koji pokreće operaciju
    requesting_user = user_repo.get_by_id(requesting_user_id)
    if not requesting_user:
        raise UserNotFoundError("Korisnik koji pokreće operaciju ne postoji")

    # 2. Provera da li je superadmin
    if not requesting_user.is_superadmin:
        raise NotSuperAdminError("Samo superadmin korisnici mogu da izvrše ovu operaciju")

    # 3. Definiši cutoff date
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_inactive)
    total_deactivated = 0

    while True:
        users_to_deactivate = user_repo.get_inactive_users(cutoff_date, batch_size)
        if not users_to_deactivate:
            break

        for user in users_to_deactivate:
            attempt = 0
            while attempt < max_retries:
                try:
                    with db.session.begin():
                        user.is_active = False
                        user_repo.update(user)
                        create_audit_log(
                            actor_id=requesting_user.username,
                            target_id=user.id,
                            action=f"Korisnik '{user.username}' je deaktiviran zbog neaktivnosti"
                        )
                    total_deactivated += 1
                    break
                except Exception as e:
                    attempt += 1
                    if attempt >= max_retries:
                        create_audit_log(
                            actor_id="system",
                            target_id=user.id,
                            action=f"Greška prilikom deaktivacije korisnika '{user.username}': {str(e)}"
                        )

    if total_deactivated == 0:
        raise NoUsersToDeactivate("Nema korisnika za deaktivaciju")

    return f"Deaktivirano korisnika: {total_deactivated}"

# from datetime import datetime, timezone, timedelta
# from app.infrastructure.services.audit_logger import create_audit_log
# from app.extensions import db
#
#
# class NoUsersToDeactivate(Exception):
#     pass
#
#
# def deactivate_inactive_users(user_repo, days_inactive: int = 30, batch_size: int = 1000, max_retries: int = 3):
#     """
#     Deaktivacija korisnika koji nisu bili aktivni poslednjih `days_inactive` dana.
#     Batch po batch, sa rollback-om i retry mehanizmom.
#     """
#     cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_inactive)
#     total_deactivated = 0
#
#     while True:
#         users_to_deactivate = user_repo.get_inactive_users(cutoff_date, batch_size)
#
#         if not users_to_deactivate:
#             break  # Nema više korisnika za deaktivaciju
#
#         for user in users_to_deactivate:
#             attempt = 0
#             while attempt < max_retries:
#                 try:
#                     # Start transakcije za batch
#                     with db.session.begin():
#                         user.is_active = False
#                         user_repo.update(user)
#                         create_audit_log(
#                             actor_id="system",
#                             target_id=user.id,
#                             action=f"Korisnik '{user.username}' je deaktiviran zbog neaktivnosti"
#                         )
#                     total_deactivated += 1
#                     break  # Batch uspešno obrađen, izlaz iz retry petlje
#                 except Exception as e:
#                     attempt += 1
#                     if attempt >= max_retries:
#                         # Log grešku, preskače ovog korisnika, ostatak batch-a nastavlja
#                         create_audit_log(
#                             actor_id="system",
#                             target_id=user.id,
#                             action=f"Greška prilikom deaktivacije korisnika '{user.username}': {str(e)}"
#                         )
#
#     if total_deactivated == 0:
#         raise NoUsersToDeactivate("Nema korisnika za deaktivaciju")
#
#     return f"Deaktivirano korisnika: {total_deactivated}"
#
# # def deactivate_inactive_users(user_repo, days_inactive: int = 30, batch_size: int = 1000):
# #     cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_inactive)
# #     total_deactivated = 0
# #
# #     while True:
# #         users_to_deactivate = user_repo.get_inactive_users(cutoff_date, batch_size)
# #         if not users_to_deactivate:
# #             break
# #
# #         for user in users_to_deactivate:
# #             user.is_active = False
# #             user_repo.update(user)
# #             create_audit_log("system", user.id, f"Korisnik '{user.username}'"
# #                                                 f" deaktiviran zbog neaktivnosti"
# #                              )
# #             total_deactivated += 1
# #
# #     if total_deactivated == 0:
# #         raise NoUsersToDeactivate("Nema korisnika za deaktivaciju")
# #     return f"Deaktivirano korisnika: {total_deactivated}"
