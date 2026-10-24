Attachments
===========

Attachments connect values to documents via keys. They are the fundamental
mechanism for associating typed data with document instances.

**When to use**: Use attachments to store and retrieve values associated with
document keys. The ``AttachmentGetting`` interface provides read access,
while ``CommitAttachmentMutating`` extends it with write operations.

Quick Start
-----------

>>> from dsviper import *
>>> MODEL = """
... namespace MyApp {8f14e45f-ceea-467a-9575-1c14b48f0b7e} {
...     concept User;
...     struct Profile { string city; uint16 age; };
...     attachment<User, Profile> profile;
... };
... """
>>> builder = DSMBuilder()
>>> builder.append("model.dsm", MODEL)
>>> report, dsm_defs, defs = builder.parse()
>>> report.has_error()
False
>>> defs.inject(globals())             # MyApp.User, MyApp.attachments.User.profile, …
>>> key = ValueKey.create(MyApp.User, "0d2f0e1a-1111-4222-8333-444455556666")
>>> document = Value.create(MyApp.Profile, {"city": "Paris", "age": 30})

``AttachmentGetting`` reads and ``CommitAttachmentMutating`` writes. Both are
reached from a state, never constructed directly. The second **is** the first —
``CommitAttachmentMutating`` derives from ``AttachmentGetting``, as it does in C++ — so
it is accepted wherever read access is required, and ``attachment_getting()``
hands out the read-only view of the same attachments when you want to say so:

>>> db = CommitDatabase.create_in_memory()
>>> db.extend_definitions(defs).count()
3
>>> mutable = CommitMutableState(CommitStateBuilder.initial_state(db))
>>> mutating = mutable.attachment_mutating()
>>> mutating.set(MyApp.attachments.User.profile, key, document)
>>> commit_id = db.commit_mutations("Add user", mutable)

>>> getting = CommitStateBuilder.state(db, commit_id).attachment_getting()
>>> value = getting.get(MyApp.attachments.User.profile, key)
>>> value.is_nil()
False

>>> isinstance(mutating, AttachmentGetting)
True
>>> mutating.attachment_getting().get(MyApp.attachments.User.profile, key).is_nil()
False
>>> Value.dumps(value.unwrap())
{'city': 'Paris', 'age': 30}

A key that holds nothing is not an error — the optional is simply empty:

>>> absent = ValueKey.create(MyApp.User, "ffffffff-0000-4000-8000-000000000000")
>>> getting.get(MyApp.attachments.User.profile, absent).is_nil()
True

Core Classes
------------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.Attachment

Attachment Interfaces
---------------------

These interfaces provide read (getting) and write (mutating) access to
attached values.

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.AttachmentGetting
   dsviper.CommitAttachmentMutating

Attachment Functions
--------------------

User-defined functions that operate on attached values, defined via DSM.

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.AttachmentGettingFunction
   dsviper.CommitAttachmentMutatingFunction
   dsviper.AttachmentFunctionPool
   dsviper.AttachmentFunctionPoolFunctions
