import pytest
from app.application.use_cases.register_user_logic import register_user_logic, UserAlreadyExistsError


def test_register_first_user():
    existing_users = []

    user_data = {
        "username": "igor123",
        "email": "igor@example.com",
        "password": "tajna123"
    }

    # prvi korisnik
    new_user = register_user_logic(user_data, existing_users)
    existing_users.append(new_user)

    # provera atributa prvog korisnika
    assert new_user.username == "igor123"
    assert new_user.is_admin is True
    assert new_user.is_superadmin is True


def test_register_next_user():
    existing_users = []

    # prvi korisnik
    first_user_data = {
        "username": "igor123",
        "email": "igor@example.com",
        "password": "tajna123"
    }
    first_user = register_user_logic(first_user_data, existing_users)
    existing_users.append(first_user)

    # drugi korisnik
    second_user_data = {
        "username": "ana456",
        "email": "ana@example.com",
        "password": "lozinka456"
    }
    second_user = register_user_logic(second_user_data, existing_users)
    existing_users.append(second_user)

    # provera atributa drugog korisnika
    assert second_user.username == "ana456"
    assert second_user.is_admin is False
    assert second_user.is_superadmin is False
    assert len(existing_users) == 2  # lista sada sadrži oba korisnika


def test_register_duplicate_user():
    existing_users = []

    user_data = {
        "username": "igor123",
        "email": "igor@example.com",
        "password": "tajna123"
    }

    # prvi korisnik
    first_user = register_user_logic(user_data, existing_users)
    existing_users.append(first_user)

    # pokušaj registracije istog korisnika (duplikat)
    with pytest.raises(UserAlreadyExistsError):
        register_user_logic(user_data, existing_users)

# from app.application.use_cases.register_user_logic import register_user_logic, UserAlreadyExistsError
#
# # Lista postojećih korisnika (simulira DB)
# existing_users = []
#
# # Prvi korisnik
# user_data = {
#     "username": "igor123",
#     "email": "igor@example.com",
#     "password": "tajna123"
# }
#
# # Registracija prvog korisnika
# try:
#     new_user = register_user_logic(user_data, existing_users)
#     existing_users.append(new_user)
#     print(f"Korisnik {new_user.username} uspešno registrovan!")
# except UserAlreadyExistsError as e:
#     print(str(e))
#
# # Pokušaj registracije istog korisnika ponovo (treba da izazove grešku)
# try:
#     duplicate_user = register_user_logic(user_data, existing_users)
#     existing_users.append(duplicate_user)
#     print(f"Korisnik {duplicate_user.username} uspešno registrovan!")
# except UserAlreadyExistsError as e:
#     print("Duplikat test:", str(e))
#
# # Štampa trenutnih korisnika
# print("\nTrenutni korisnici:")
# for user in existing_users:
#     print(user.__dict__)


# from app.application.use_cases.register_user_logic import (register_user_logic,
#                                                            UserAlreadyExistsError)
#
# # Lista postojećih korisnika (simulira DB)
# existing_users = []
#
# # Novi korisnik koji pokušava da se registruje
# user_data = {
#     "username": "igor123",
#     "email": "igor@example.com",
#     "password": "tajna123"
# }
#
# try:
#     new_user = register_user_logic(user_data, existing_users)
#     # Dodajemo ga u "postojeće" korisnike
#     existing_users.append(new_user)
#     print(f"Korisnik {new_user.username} uspešno registrovan!")
# except UserAlreadyExistsError as e:
#     print(str(e))
#
# # Štampa sve podatke za sve korisnike u listi
# print("\nTrenutni korisnici:")
# for user in existing_users:
#     print(user.__dict__)
