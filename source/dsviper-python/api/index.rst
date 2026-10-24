dsviper for Python API
======================

This reference documents all public classes in the ``dsviper`` module, organized
by functional domain.

.. toctree::
   :maxdepth: 1
   :caption: Domains

   types
   values
   attachments
   database
   commit
   reconciliation
   transfer
   services
   blobs
   serialization
   dsm
   web
   core

Overview
--------

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Domain
     - Description
   * - :doc:`types`
     - Type system (``Type``, ``TypeVector``, ``TypeMap``, etc.)
   * - :doc:`values`
     - Value instances (``Value``, ``ValueString``, ``ValueVector``, etc.)
   * - :doc:`attachments`
     - Attachments (``Attachment``, ``AttachmentGetting``, ``CommitAttachmentMutating``, etc.)
   * - :doc:`database`
     - Persistence (``Database``, ``DatabaseSQLite``, etc.)
   * - :doc:`commit`
     - Versioned persistence (``CommitDatabase``, ``CommitState``, ``CommitAttachmentMutating``, etc.)
   * - :doc:`reconciliation`
     - Merge reconciliation (``CommitMergeAnalyzer``, ``CommitMergeConflict``, etc.)
   * - :doc:`transfer`
     - Database ↔ CommitDatabase transfer (``DatabaseCopier``, ``CommitDatabaseFlattener``, etc.)
   * - :doc:`services`
     - Service client surface (``ServiceRemote``, dynamic introspection, typed-proxy entry)
   * - :doc:`blobs`
     - Binary data (``BlobArray``, ``BlobPack``, ``BlobLayout``, etc.)
   * - :doc:`serialization`
     - Encoding/decoding (``Codec``, ``StreamEncoder``, etc.)
   * - :doc:`dsm`
     - Model introspection (``DSMBuilder``, ``DSMDefinitions``, etc.)
   * - :doc:`web`
     - HTML rendering (``DocumentNode``, ``Html``, etc.)
   * - :doc:`core`
     - Core utilities (``Definitions``, ``NameSpace``, ``Path``, etc.)

Working examples
----------------

To see this API in action, the two GUI editors shipped with
``dsviper-tools`` exercise complementary parts of the surface:

- ``cdbe.py`` (Commit Database Editor) — covers the **Commit Database**
  side: ``CommitDatabase``, ``CommitMutableState``, ``CommitStore``,
  ``CommitSynchronizer``, undo/redo, and sync.
- ``dbe.py`` (Database Editor, plain CRUD) — covers the non-versioned
  ``Database`` side and the read/inspection surface (definitions,
  blobs, HTML rendering).

Between them they cover the table below:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Capability
     - API Used
   * - **Type System**
     - ``Type``, ``TypeVector``, ``TypeMap`` for schema definition and validation
   * - **Value Handling**
     - ``Value``, ``ValueStructure``, ``ValueKey`` for typed data manipulation
   * - **Versioned Persistence**
     - ``CommitDatabase``, ``CommitState`` for DAG-based history
   * - **Mutation Context**
     - ``CommitMutableState``, ``CommitAttachmentMutating`` for isolated evaluation
   * - **Path-Based Mutations**
     - ``Path``, ``CommitAttachmentMutating.update()`` for field-level writes that converge when disjoint
   * - **Undo/Redo**
     - ``CommitStore`` for application-level undo with full state restoration
   * - **Synchronization**
     - ``CommitSynchronizer`` for fetch/push/sync with remote servers
   * - **Change Notification**
     - ``CommitStoreNotifying`` to observe state changes (including after sync)
   * - **Binary Assets**
     - ``BlobGetting``, ``ValueBlobId`` for large binary data management
   * - **Schema Introspection**
     - ``DSMDefinitions``, ``Definitions`` for runtime type discovery
   * - **HTML Rendering**
     - ``Html.dsm_definitions()``, ``Html.value()`` for visual inspection
   * - **Error Handling**
     - ``ViperError``, ``Error.parse()`` for structured error reporting
   * - **Logging**
     - ``Logging``, ``LoggerConsole`` for operation tracing
