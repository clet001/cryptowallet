"""Define project-specific database models here.

The framework-provided User model is included in the first migration
automatically. Subclass it here to add columns to the same user table; the
migration command detects those added columns.
"""

# Uncomment this example to extend the framework User table:
# from sqlalchemy import false
#
# from lenapi import model
# from lenapi.models import User as BaseUser
#
# class User(BaseUser):
#     bio = model.TextField(default="", nullable=True)
#     is_verified = model.BooleanField(
#         default=False, nullable=False, server_default=false()
#     )

# Define other project models below as needed.

from lenapi import model


class Wallet(model.Model):
    wallet_id = model.StringField(max_length=36, unique=True, nullable=False)
    label = model.StringField(max_length=120, nullable=True)