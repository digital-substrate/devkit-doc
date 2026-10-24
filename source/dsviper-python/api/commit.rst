Commit Database
===============

The Commit Database provides transactional persistence with history tracking.
``CommitDatabase`` is the persistence layer; two stateless namespaces operate
over it, each taking a ``CommitDatabase`` as its first argument:

- ``CommitStateBuilder`` — **reconstruct** a ``CommitState`` from a chosen
  commit: ``state(db, id)``, ``initial_state(db)``.
- ``CommitDatabaseHelper`` — **reduce heads** and navigate:
  ``reduce_heads(db, anchor)``, ``forward`` / ``fast_forward``.

(``CommitDatabase`` itself answers topology queries — ``head_commit_ids``,
``last_commit_id``, ``is_ancestor`` — and holds no "current" state.) A
``CommitStore`` wraps the persistence layer and both namespaces behind a
stateful facade (undo/redo, the dispatch surface) for interactive apps. For
*why* a reconstructed state is a blind replay of the linearized trace, see
:doc:`/commit/commit_database`.

**When to use**: Use these classes to persist DSM documents **with history** —
every write is a commit, and earlier states stay reconstructible. For flat CRUD
without versioning, use :doc:`database` instead. Within this page, reach for
``CommitStore`` when an interactive application needs undo/redo and a dispatch
surface, and for the two stateless namespaces when a script or service drives
the database directly.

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

A ``CommitDatabase`` keeps every commit. Mutations are applied to a
``CommitMutableState`` built over the state you start from — a fresh
database has no commit yet, so start from the initial state:

>>> db = CommitDatabase.create_in_memory()
>>> db.extend_definitions(defs).count()
3

On disk, ``CommitDatabase.create(path)`` makes the file and
``CommitDatabase.open(path)`` reopens it; the definitions extended into it are
stored with it.

>>> last = db.last_commit_id()
>>> state = CommitStateBuilder.state(db, last) if last else CommitStateBuilder.initial_state(db)
>>> mutable = CommitMutableState(state)
>>> mutable.attachment_mutating().set(MyApp.attachments.User.profile, key, document)
>>> commit_id = db.commit_mutations("Add user", mutable)

Reading goes through the state at a commit:

>>> state = CommitStateBuilder.state(db, commit_id)
>>> Value.dumps(state.attachment_getting().get(MyApp.attachments.User.profile, key).unwrap())
{'city': 'Paris', 'age': 30}

A second commit records only what changed:

>>> mutable = CommitMutableState(CommitStateBuilder.state(db, commit_id))
>>> mutable.attachment_mutating().set(
...     MyApp.attachments.User.profile, key, Value.create(MyApp.Profile, {"city": "Lyon", "age": 31}))
>>> second = db.commit_mutations("Move to Lyon", mutable)
>>> Value.dumps(CommitStateBuilder.state(db, second)
...             .attachment_getting().get(MyApp.attachments.User.profile, key).unwrap())
{'city': 'Lyon', 'age': 31}

.. seealso::

   For detailed examples and the Dual-Layer Contract, see
   :doc:`/commit/commit_database` and :doc:`/commit/commit_contract`.

Path-Based Mutations
--------------------

Use ``Path`` with ``update()`` to modify specific fields without replacing
the entire document. This enables disjoint concurrent writes — changes to
different fields converge automatically.

.. code-block:: python

   from dsviper import CommitDatabase, CommitStateBuilder, CommitMutableState, Path

   db = CommitDatabase.open("model.cdb")
   db.definitions().inject()

   # Build a path to a nested field: document.address.city
   path_city = Path.from_field("address").field("city").const()

   # Create mutable state
   last = db.last_commit_id()
   state = CommitStateBuilder.state(db, last) if last else CommitStateBuilder.initial_state(db)
   mutable = CommitMutableState(state)
   mutating = mutable.attachment_mutating()

   # Update only the city field (not the whole document)
   mutating.update(MyApp.attachments.User.profile, user_key, path_city, "Paris")

   # Commit
   db.commit_mutations("Update city", mutable)

With ``set()``, concurrent edits to the same document silently lose one (last-writer-wins). With ``update()``,
edits to **different** fields converge without loss.

Supervised Reconciliation
-------------------------

Reconciling a merge — ``CommitMergeAnalyzer`` and friends — is an additive
supervisor over this API, documented on its own page:
:doc:`reconciliation`.

Database ↔ CommitDatabase Transfer
----------------------------------

Moving content between the flat ``Database`` and the versioned
``CommitDatabase`` — convert, materialize, faithful copy, and flatten — is a
set of converters documented on its own page: :doc:`transfer`.

Choosing the Right Class
------------------------

.. list-table::
   :header-rows: 1
   :widths: 35 25 40

   * - Use Case
     - Class
     - Example
   * - Open commit database
     - :class:`CommitDatabase`
     - ``db = CommitDatabase.open(path)``
   * - Read state at specific commit
     - :class:`CommitStateBuilder`
     - ``state = CommitStateBuilder.state(db, commit_id)``
   * - Reduce divergent heads
     - :class:`CommitDatabaseHelper`
     - ``CommitDatabaseHelper.reduce_heads(db)``
   * - Prepare mutations
     - :class:`CommitMutableState`
     - ``mutable = CommitMutableState(state)``
   * - Read documents (get, keys, has)
     - :class:`AttachmentGetting`
     - ``getting = state.attachment_getting()``
   * - Write documents (set, update)
     - :class:`CommitAttachmentMutating`
     - ``mutating = mutable.attachment_mutating()``
   * - Inspect commit metadata
     - :class:`CommitHeader`
     - ``header = db.commit_header(id)``

Core Classes
------------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.Commit
   dsviper.CommitDatabase
   dsviper.CommitDatabaseSQLite
   dsviper.CommitDatabaseRemote
   dsviper.CommitDatabaseServer
   dsviper.CommitDatabasing

State Access
------------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.CommitState
   dsviper.CommitMutableState
   dsviper.CommitStateBuilder

History & DAG
-------------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.CommitNode
   dsviper.CommitNodeGrid
   dsviper.CommitNodeGridBuilder
   dsviper.CommitHeader
   dsviper.CommitData
   dsviper.CommitEvalAction
   dsviper.CommitDatabaseHelper

Synchronization
---------------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.CommitStore
   dsviper.CommitStoreNotifying
   dsviper.CommitSynchronizer
   dsviper.CommitSynchronizerInfo
   dsviper.CommitSynchronizerInfoTransmit
   dsviper.CommitSyncData

Tracing
-------

.. autosummary::
   :toctree: generated/
   :nosignatures:

   dsviper.CommitStateTracing
   dsviper.CommitStateTrace
   dsviper.CommitStateTraceProgram
