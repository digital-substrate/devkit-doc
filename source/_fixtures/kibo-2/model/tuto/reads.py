# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Tuto attachments, read from whatever holds them.

Each read takes an AttachmentGetting: a Database's attachment_getting(), or a Commit state's. For
code that consumes documents without knowing the source, such as a library that applications of
either database use. Nothing here writes: a Database is written through
tuto.database_attachments, a Commit state through tuto.commit_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AttachmentBase, Option
from .. import containers
from .. import tuto

class User:
    class _Account(AttachmentBase):
        """The attachment attachment<User, Account> Tuto::account, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Account]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[tuto.Account]", self._get(getting, key))

    account = _Account(dsviper.ValueUUId.create("ddff38a1-01b4-1979-d576-ca655a092bb8"), definitions)

    class _Avatar(AttachmentBase):
        """The attachment attachment<User, Thumbnail> Tuto::avatar, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Thumbnail]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[tuto.Thumbnail]", self._get(getting, key))

    avatar = _Avatar(dsviper.ValueUUId.create("0e866bc1-5074-3f2d-ef04-ae847fb115ff"), definitions)

    class _Identity(AttachmentBase):
        """The attachment attachment<User, Identity> Tuto::identity, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Identity]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[tuto.Identity]", self._get(getting, key))

    identity = _Identity(dsviper.ValueUUId.create("cc54d554-b8de-9960-cba3-40c04dc05b3a"), definitions)

    class _Login(AttachmentBase):
        """The attachment attachment<User, Login> Tuto::login, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Login]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[tuto.Login]", self._get(getting, key))

    login = _Login(dsviper.ValueUUId.create("438491ed-5518-5d0c-9836-920ee80dd0e8"), definitions)

    class _Portrait(AttachmentBase):
        """The attachment attachment<User, Texture> Tuto::portrait, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Texture]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[tuto.Texture]", self._get(getting, key))

    portrait = _Portrait(dsviper.ValueUUId.create("f24b9e5f-f39a-98c3-7cce-ea08538b6d0b"), definitions)
