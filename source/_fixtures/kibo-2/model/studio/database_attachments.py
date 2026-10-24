# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Studio attachments in a Database: read, write and delete whole documents.

A Database needs the model first: db.extend_definitions(definitions()). A write goes inside a
transaction. A Commit database is the other usage: studio.commit_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AnyConceptKey, AnyValue, AttachmentBase, Option
from .. import containers
from .. import studio

class Member:
    class _Profile(AttachmentBase):
        """The attachment attachment<Member, Profile> Studio::profile, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Studio_MemberKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Studio_MemberKey", self._keys(database))

        def has(self, database: dsviper.Database, key: studio.MemberKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: studio.MemberKey) -> Option[studio.Profile]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[studio.Profile]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[studio.MemberKey, studio.Profile]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[studio.MemberKey, studio.Profile]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: studio.MemberKey, value: studio.Profile) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: studio.MemberKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    profile = _Profile(dsviper.ValueUUId.create("f95c9ae2-1f1f-1725-9408-8d7c63579401"), definitions)

class Principal:
    class _Credentials(AttachmentBase):
        """The attachment attachment<Principal, Credentials> Studio::credentials, in a Database."""

        def keys(self, database: dsviper.Database) -> containers.Set_of_Studio_PrincipalKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Studio_PrincipalKey", self._keys(database))

        def has(self, database: dsviper.Database, key: studio.PrincipalKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(database, key)

        def get(self, database: dsviper.Database, key: studio.PrincipalKey) -> Option[studio.Credentials]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored; write it back with set."""
            return typing.cast("Option[studio.Credentials]", self._get(database, key))

        def enumerate(self, database: dsviper.Database) -> list[tuple[studio.PrincipalKey, studio.Credentials]]:
            """Return every (key, document) pair stored. Each document is a copy, as get returns
            it."""
            return typing.cast("list[tuple[studio.PrincipalKey, studio.Credentials]]", self._enumerate(database.attachment_getting()))

        def set(self, database: dsviper.Database, key: studio.PrincipalKey, value: studio.Credentials) -> bool:
            """Write the document, inside a transaction; True once written, a refusal raises.
            The document is copied in: changing it afterwards does not reach what was written."""
            return self._set_in_database(database, key, value)

        def delete(self, database: dsviper.Database, key: studio.PrincipalKey) -> bool:
            """Delete the document at key, inside a transaction; True if one was there."""
            return self._delete(database, key)

    credentials = _Credentials(dsviper.ValueUUId.create("06c78884-fffc-4275-5fdb-76580f1d8594"), definitions)
