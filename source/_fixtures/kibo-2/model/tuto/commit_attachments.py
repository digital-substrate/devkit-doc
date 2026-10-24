# Generated from model.dsm.json by kibo-2.1.0.jar. Do not edit by hand.
# Templates: kibo-template-viper 2.1.0 (MIT), Template Model 2.
# Runtime: this file imports `dsviper` >=1.2.31 <1.3.0,
# distributed under LicenseRef-DigitalSubstrate-Commercial-1.2.
# Commercial use requires a Commercial Licence from Digital Substrate.

"""The Tuto attachments in a Commit database: read a state, write by mutations.

A read takes an AttachmentGetting: a CommitState's or a mutable state's attachment_getting().
A write takes a CommitAttachmentMutating, which a CommitMutableState gives (attachment_mutating()):
dsviper.CommitMutableState(dsviper.CommitStateBuilder.initial_state(db)) for the first commit,
CommitStateBuilder.state(db, commit_id) to carry on from the last one. The database needs the
model first: db.extend_definitions(definitions()). Nothing is stored until the state is
committed: db.commit_mutations(label, state), or a CommitStore's dispatch. A Database is the
other usage: tuto.database_attachments."""

from __future__ import annotations

import dsviper

from .. import definitions
import typing

from .._codegen import AnyConceptKey, AnyValue, AttachmentBase, Option
from .. import containers
from .. import tuto
from . import paths as _tuto_paths

class User:
    class _Account(AttachmentBase):
        """The attachment attachment<User, Account> Tuto::account, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Account]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[tuto.Account]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[tuto.UserKey, tuto.Account]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Account]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Account) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Account, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_state(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Status) -> None:
            """Write value in the field state. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Account.state, value)

    account = _Account(dsviper.ValueUUId.create("ddff38a1-01b4-1979-d576-ca655a092bb8"), definitions)

    class _Avatar(AttachmentBase):
        """The attachment attachment<User, Thumbnail> Tuto::avatar, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Thumbnail]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[tuto.Thumbnail]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[tuto.UserKey, tuto.Thumbnail]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Thumbnail]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Thumbnail) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Thumbnail, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_width(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: int) -> None:
            """Write value in the field width. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Thumbnail.width, value)

        def set_height(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: int) -> None:
            """Write value in the field height. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Thumbnail.height, value)

        def set_data(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: dsviper.ValueBlob) -> None:
            """Write value in the field data. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Thumbnail.data, value)

    avatar = _Avatar(dsviper.ValueUUId.create("0e866bc1-5074-3f2d-ef04-ae847fb115ff"), definitions)

    class _Identity(AttachmentBase):
        """The attachment attachment<User, Identity> Tuto::identity, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Identity]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[tuto.Identity]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[tuto.UserKey, tuto.Identity]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Identity]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Identity) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Identity, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_firstname(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: str) -> None:
            """Write value in the field firstname. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Identity.firstname, value)

        def set_lastname(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: str) -> None:
            """Write value in the field lastname. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Identity.lastname, value)

    identity = _Identity(dsviper.ValueUUId.create("cc54d554-b8de-9960-cba3-40c04dc05b3a"), definitions)

    class _Login(AttachmentBase):
        """The attachment attachment<User, Login> Tuto::login, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Login]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[tuto.Login]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[tuto.UserKey, tuto.Login]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Login]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Login) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Login, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_nickname(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: str) -> None:
            """Write value in the field nickname. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Login.nickname, value)

        def set_password(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: str) -> None:
            """Write value in the field password. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Login.password, value)

    login = _Login(dsviper.ValueUUId.create("438491ed-5518-5d0c-9836-920ee80dd0e8"), definitions)

    class _Portrait(AttachmentBase):
        """The attachment attachment<User, Texture> Tuto::portrait, in a Commit database."""

        def keys(self, state: dsviper.AttachmentGetting) -> containers.Set_of_Tuto_UserKey:
            """Return the keys that hold a document in this state. The set is taken now: a later
            mutation does not reach it."""
            return typing.cast("containers.Set_of_Tuto_UserKey", self._keys(state))

        def has(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> bool:
            """Return True if a document is stored at key in this state."""
            return self._has(state, key)

        def get(self, state: dsviper.AttachmentGetting, key: tuto.UserKey) -> Option[tuto.Texture]:
            """Return the document in an Option, empty when none is stored: unwrap() opens it,
            is_nil() tells it is empty. It is a copy: changing it changes nothing; write it back
            with set, or mutate a field."""
            return typing.cast("Option[tuto.Texture]", self._get(state, key))

        def enumerate(self, state: dsviper.AttachmentGetting) -> list[tuple[tuto.UserKey, tuto.Texture]]:
            """Return every (key, document) pair of this state. Each document is a copy, as get
            returns it."""
            return typing.cast("list[tuple[tuto.UserKey, tuto.Texture]]", self._enumerate(state))

        def diff_keys(self, current: dsviper.AttachmentGetting, other: dsviper.AttachmentGetting
                      ) -> tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]:
            """Return (added, removed, different, same), from current, the reference, to other:
            the keys other holds and current does not, those current holds and other does not,
            those whose documents differ, those whose documents are equal. For what changed since
            the last load, pass the last loaded state first."""
            return typing.cast("tuple[containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey, containers.Set_of_Tuto_UserKey]", self._diff_keys(current, other))

        def set(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Texture) -> None:
            """Set the document: one mutation, stored when the state is committed. The document is
            copied in: changing it afterwards does not reach what was written."""
            self._set_in_state(state, key, value)

        def diff(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: tuto.Texture, *, recursive: bool = False) -> None:
            """Write only what differs between value and the stored document. recursive computes
            the difference field by field inside a structure, instead of replacing it whole."""
            self._diff(state, key, value, recursive)

        def set_width(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: int) -> None:
            """Write value in the field width. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Texture.width, value)

        def set_height(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: int) -> None:
            """Write value in the field height. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Texture.height, value)

        def set_pixels(self, state: dsviper.CommitAttachmentMutating, key: tuto.UserKey, value: dsviper.ValueBlobId) -> None:
            """Write value in the field pixels. A key that holds no document is left as it
            is, without a word: set the document first."""
            self._update(state, key, _tuto_paths.Texture.pixels, value)

    portrait = _Portrait(dsviper.ValueUUId.create("f24b9e5f-f39a-98c3-7cce-ea08538b6d0b"), definitions)
