# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Studio attachments in a Commit database: read a state, write by mutations.

A read takes an AttachmentGetting: a CommitState's or a mutable state's attachment_getting().
A write takes a CommitAttachmentMutating, which a CommitMutableState gives (attachment_mutating()):
dsviper.CommitMutableState(dsviper.CommitStateBuilder.initial_state(db)) for the first commit,
CommitStateBuilder.state(db, commit_id) to carry on from the last one. The database needs the
model first: db.extend_definitions(definitions()). Nothing is stored until the state is
committed: db.commit_mutations(label, state), or a CommitStore's dispatch. A Database is the
other usage: studio.database_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AnyConceptKey, AnyValue, AttachmentBase, Option
from .. import containers
from .. import studio
from . import paths as _studio_paths

class Member:
    class _Profile(AttachmentBase):
        """The attachment attachment<Member, Profile> Studio::profile, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Studio_MemberKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Studio_MemberKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: studio.MemberKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: studio.MemberKey) -> Option[studio.Profile]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[studio.Profile]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[studio.MemberKey, studio.Profile]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[studio.MemberKey, studio.Profile]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey, containers.Set_of_Studio_MemberKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: studio.Profile) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: studio.Profile, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_name(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: studio.Name) -> None:
            """Write value in the field name. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.name, value)

        def set_tags(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Vector_of_string | typing.Sequence[str]) -> None:
            """Write value in the field tags. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.tags, value)

        def set_roles(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Set_of_string | typing.Iterable[str]) -> None:
            """Write value in the field roles. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.roles, value)

        def union_roles(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Set_of_string | typing.Iterable[str]) -> None:
            """Add the elements of value to the set."""
            self._union_in_set(state, key, _studio_paths.Profile.roles, value)

        def subtract_roles(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Set_of_string | typing.Iterable[str]) -> None:
            """Remove the elements of value from the set."""
            self._subtract_in_set(state, key, _studio_paths.Profile.roles, value)

        def set_settings(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Map_of_string_to_string | dict[str, str]) -> None:
            """Write value in the field settings. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.settings, value)

        def union_settings(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Map_of_string_to_string | dict[str, str]) -> None:
            """Add the entries of value to the map, replacing the map keys already there."""
            self._union_in_map(state, key, _studio_paths.Profile.settings, value)

        def subtract_settings(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Set_of_string | typing.Iterable[str]) -> None:
            """Remove the entries whose map key is in value."""
            self._subtract_in_map(state, key, _studio_paths.Profile.settings, value)

        def update_settings(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Map_of_string_to_string | dict[str, str]) -> None:
            """Update the entries of the map from those of value. Only map keys already there are
            written; a map key only value carries is ignored: union inserts it."""
            self._update_in_map(state, key, _studio_paths.Profile.settings, value)

        def set_motto(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: containers.Optional_of_string | str | None) -> None:
            """Write value in the field motto. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.motto, value)

        def set_level(self, state: dsviper.CommitAttachmentMutating, key: studio.MemberKey, value: int) -> None:
            """Write value in the field level. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Profile.level, value)

    profile = _Profile(dsviper.ValueUUId.create("f95c9ae2-1f1f-1725-9408-8d7c63579401"), definitions)

class Principal:
    class _Credentials(AttachmentBase):
        """The attachment attachment<Principal, Credentials> Studio::credentials, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Studio_PrincipalKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Studio_PrincipalKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: studio.PrincipalKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: studio.PrincipalKey) -> Option[studio.Credentials]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[studio.Credentials]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[studio.PrincipalKey, studio.Credentials]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[studio.PrincipalKey, studio.Credentials]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey, containers.Set_of_Studio_PrincipalKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: studio.PrincipalKey, value: studio.Credentials) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: studio.PrincipalKey, value: studio.Credentials, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_login(self, state: dsviper.CommitAttachmentMutating, key: studio.PrincipalKey, value: str) -> None:
            """Write value in the field login. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _studio_paths.Credentials.login, value)

    credentials = _Credentials(dsviper.ValueUUId.create("06c78884-fffc-4275-5fdb-76580f1d8594"), definitions)
