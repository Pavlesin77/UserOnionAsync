from app.domain.entities.user import User
from app.domain.repositories.user_repo import UserRepository
from app.infrastructure.db.models import User as UserModel
from app.extensions import db
from datetime import datetime


class SQLAlchemyUserRepository(UserRepository):

    @staticmethod
    def _map_domain_to_model(user: User) -> UserModel:
        return UserModel(
            id=user.id,
            username=user.username,
            email=user.email,
            password_hash=user.password_hash,
            is_admin=user.is_admin,
            is_superadmin=user.is_superadmin,
            is_active=user.is_active
        )

    # privatna metoda za mapiranje u obrnutom smeru
    @staticmethod
    def _map_model_to_domain(model: UserModel) -> User:
        return User(
            id=model.id,
            username=model.username,
            email=model.email,
            password_hash=model.password_hash,
            is_active=model.is_active,
            is_admin=model.is_admin,
            is_superadmin=model.is_superadmin
        )

    def get_by_username_or_email(self, username: str, email: str) -> User | None:
        model = UserModel.query.filter(
            (UserModel.username == username) | (UserModel.email == email)
        ).first()

        if not model:
            return None
        return self._map_model_to_domain(model)

    def count(self) -> int:
        return UserModel.query.count()

    def add(self, user: User):
        model = self._map_domain_to_model(user)
        db.session.add(model)
        db.session.commit()

    def get_inactive_users(self, cutoff_date: datetime, batch_size: int):
        # 1. Dohvati ORM modele iz baze
        orm_users = (
            UserModel.query
            .filter(
                UserModel.is_active.is_(True),
                UserModel.last_login_at < cutoff_date
            )
            .limit(batch_size)
            .all()
        )

        # 2. Mapiranje ORM modela u domain entitete
        return [self._map_model_to_domain(u) for u in orm_users]

    def get_by_id(self, user_id: int) -> User | None:
        model = UserModel.query.get(user_id)
        if not model:
            return None
        return self._map_model_to_domain(model)

    def update(self, user: User) -> None:
        # Dohvati ORM model iz baze po id
        model = db.session.get(UserModel, user.id)

        if not model:
            return  # Ako korisnik ne postoji, ništa se ne radi

        # Ažuriraj polja ORM modela iz domain entiteta
        model.username = user.username
        model.email = user.email
        model.password_hash = user.password_hash
        model.is_admin = user.is_admin
        model.is_superadmin = user.is_superadmin
        model.is_active = user.is_active

        # Commit-uj promene
        db.session.commit()

    def get_by_active_status(self, is_active: bool) -> list[User]:
        orm_users = UserModel.query.filter_by(is_active=is_active).all()
        return [self._map_model_to_domain(u) for u in orm_users]
