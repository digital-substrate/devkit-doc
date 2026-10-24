# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Tuto attachments in a Database: read, write and delete whole documents.

A Database needs the model first: db.extend_definitions(definitions()). A write goes inside a
transaction. A Commit database is the other usage: tuto.commit_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AnyConceptKey, AnyValue, AttachmentBase, Option
from .. import containers
from .. import tuto

class User:
    class _Account(AttachmentBase):
        """The attachment attachment<User, Account> Tuto::account, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(database))

        def has(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: tuto.UserKey) -> Option[tuto.Account]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[tuto.Account]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[tuto.UserKey, tuto.Account]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Account]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: tuto.UserKey, value: tuto.Account) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    account = _Account(dsviper.ValueUUId.create("ddff38a1-01b4-1979-d576-ca655a092bb8"), definitions)

    class _Avatar(AttachmentBase):
        """The attachment attachment<User, Thumbnail> Tuto::avatar, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(database))

        def has(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: tuto.UserKey) -> Option[tuto.Thumbnail]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[tuto.Thumbnail]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[tuto.UserKey, tuto.Thumbnail]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Thumbnail]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: tuto.UserKey, value: tuto.Thumbnail) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    avatar = _Avatar(dsviper.ValueUUId.create("0e866bc1-5074-3f2d-ef04-ae847fb115ff"), definitions)

    class _Identity(AttachmentBase):
        """The attachment attachment<User, Identity> Tuto::identity, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(database))

        def has(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: tuto.UserKey) -> Option[tuto.Identity]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[tuto.Identity]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[tuto.UserKey, tuto.Identity]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Identity]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: tuto.UserKey, value: tuto.Identity) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    identity = _Identity(dsviper.ValueUUId.create("cc54d554-b8de-9960-cba3-40c04dc05b3a"), definitions)

    class _Login(AttachmentBase):
        """The attachment attachment<User, Login> Tuto::login, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(database))

        def has(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: tuto.UserKey) -> Option[tuto.Login]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[tuto.Login]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[tuto.UserKey, tuto.Login]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Login]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: tuto.UserKey, value: tuto.Login) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    login = _Login(dsviper.ValueUUId.create("438491ed-5518-5d0c-9836-920ee80dd0e8"), definitions)

    class _Portrait(AttachmentBase):
        """The attachment attachment<User, Texture> Tuto::portrait, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(database))

        def has(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: tuto.UserKey) -> Option[tuto.Texture]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[tuto.Texture]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[tuto.UserKey, tuto.Texture]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Texture]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: tuto.UserKey, value: tuto.Texture) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: tuto.UserKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    portrait = _Portrait(dsviper.ValueUUId.create("f24b9e5f-f39a-98c3-7cce-ea08538b6d0b"), definitions)
