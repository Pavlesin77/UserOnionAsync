from abc import ABC, abstractmethod
from datetime import datetime


class UserRepository(ABC):

    @abstractmethod
    def get_by_username_or_email(self, username: str, email: str):
        pass

    @abstractmethod
    def count(self) -> int:
        pass

    @abstractmethod
    def add(self, user):
        pass

    @abstractmethod
    def get_inactive_users(self, cutoff_date: datetime, batch_size: int):
        """
        Vraća aktivne korisnike koji se nisu prijavili nakon cutoff_date.
        """
        pass

    @abstractmethod
    def get_by_id(self, user_id: int):
        pass

    @abstractmethod
    def update(self, user):
        pass

    @abstractmethod
    def get_by_active_status(self, is_active: bool):
        """
        Vraća sve korisnike sa zadatim statusom aktivacije.
        """
        pass
