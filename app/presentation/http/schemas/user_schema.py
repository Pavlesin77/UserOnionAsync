from marshmallow import Schema, fields, validate


class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str()
    email = fields.Email()
    is_admin = fields.Bool()
    is_superadmin = fields.Bool()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


# User registration scheme
class UserCreateSchema(Schema):
    username = fields.Str(
        required=True,
        validate=validate.Length(min=3, max=80)
    )
    email = fields.Email(required=True)
    password = fields.Str(
        required=True,
        load_only=True,
        validate=validate.Length(min=6)
    )


# Serialization scheme (response)
class UserRegisterResponseSchema(Schema):
    message = fields.Str(required=True)
    user = fields.Nested(UserSchema, required=True)


# Schema za prijavu registrovanog korisnika
class UserLoginSchema(Schema):
    login = fields.Str(required=True)  # username ili email
    password = fields.Str(required=True, load_only=True)


# Schema za odgovor klijentu nakon uspesne prijave
class UserLoginResponseSchema(Schema):
    message = fields.Str(required=True)
    access_token = fields.Str(required=True)
    user_id = fields.Int(required=True)
