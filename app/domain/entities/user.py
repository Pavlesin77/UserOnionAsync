class User:
    def __init__(self, id: int | None,
                 username: str,
                 email: str,
                 password_hash: str,
                 is_active=True,
                 is_admin=False,
                 is_superadmin=False):

        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.is_active = is_active
        self.is_admin = is_admin
        self.is_superadmin = is_superadmin
