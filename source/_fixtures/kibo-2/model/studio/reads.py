# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Studio attachments, read from whatever holds them.

Each read takes an AttachmentGetting: a Database's attachment_getting(), or a Commit state's. For
code that consumes documents without knowing the source, such as a library that applications of
either database use. Nothing here writes: a Database is written through
studio.database_attachments, a Commit state through studio.commit_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AttachmentBase, Option
from .. import containers
from .. import studio

class Member:
    class _Profile(AttachmentBase):
        """The attachment attachment<Member, Profile> Studio::profile, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Studio_MemberKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Studio_MemberKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: studio.MemberKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: studio.MemberKey) -> Option[studio.Profile]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[studio.Profile]", self._get(getting, key))

    profile = _Profile(dsviper.ValueUUId.create("f95c9ae2-1f1f-1725-9408-8d7c63579401"), definitions)

class Principal:
    class _Credentials(AttachmentBase):
        """The attachment attachment<Principal, Credentials> Studio::credentials, read."""

        def keys(self, getting: dsviper.AttachmentGetting) -> containers.Set_of_Studio_PrincipalKey:
            """Return the keys that hold a document. The set is taken now: a later write does
            not reach it."""
            return typing.cast("containers.Set_of_Studio_PrincipalKey", self._keys(getting))

        def has(self, getting: dsviper.AttachmentGetting, key: studio.PrincipalKey) -> bool:
            """Return True if a document is stored at key."""
            return self._has(getting, key)

        def get(self, getting: dsviper.AttachmentGetting, key: studio.PrincipalKey) -> Option[studio.Credentials]:
            """Return the stored document in an Option, empty when none is stored: unwrap()
            opens it, is_nil() tells it is empty. It is a copy: changing it does not change what
            is stored."""
            return typing.cast("Option[studio.Credentials]", self._get(getting, key))

    credentials = _Credentials(dsviper.ValueUUId.create("06c78884-fffc-4275-5fdb-76580f1d8594"), definitions)
