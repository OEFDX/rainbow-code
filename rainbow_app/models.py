import uuid

from django.db import models

class ModelBase(models.Model):
    """Base class for this app's models.

    This base class uses a UUIDField for the id field instead of the
    BigAutoField (autoincrementing integer) that is usually the default.
    This is done to prevent users from guessing IDs, which could present
    a security risk (unlikely in this specific app).
    """

    # TODO: I think I would rather have the database provide a default.
    # The docs imply this is not possible.
    # https://docs.djangoproject.com/en/5.2/ref/models/fields/#uuidfield
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)


class Colour(ModelBase):
    name = models.CharField(max_length=128)

    def __str__(self):
        return str(self.name)


class Noun(ModelBase):
    name = models.CharField(max_length=128)

    def __str__(self):
        return str(self.name)
