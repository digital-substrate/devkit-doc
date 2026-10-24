# Binary Data (Blobs)

Blobs store raw binary payloads — images, meshes, buffers — under a typed
{js:class}`BlobLayout` that records the element data type (`float`, `int`,
`uchar`, ...) and its component count. A blob's bytes live in a
{js:class}`ValueBlob`; storing one in a database yields a content-addressable
{js:class}`ValueBlobId` (the SHA-1 of layout + bytes), so identical payloads
deduplicate automatically.

**When to use**: reach for blobs when a value is best expressed as a packed
byte buffer rather than a structured Viper value. {js:class}`BlobLayout`
describes the element shape; {js:class}`BlobEncoder` packs typed elements into a
{js:class}`ValueBlob`; {js:class}`BlobArray` and {js:class}`BlobView`
reinterpret those bytes as a sequence of typed elements; and the database blob
API (`createBlob`, `blob`, `blobInfo`) persists and retrieves them by id.

## Quick Start

```js
const {
  BlobLayout, BlobEncoder, BlobArray, BlobArrayBuilder, ValueBlob, ValueBlobId,
  Database,
} = require('@digitalsubstrate/dsviper');

// A layout: 3-component float elements (e.g. vec3 positions).
const layout = new BlobLayout('float', 3);
layout.representation();   // 'float-3'
layout.components();       // 3
layout.byteCount();        // 12  (3 * 4 bytes)

// Layouts also parse from their string form.
BlobLayout.parse('uchar-1').representation();   // 'uchar-1'

// Pack typed elements into a blob with an encoder, element by element. The Node
// BlobArray is a read-only view, so the bytes are built first, then reinterpreted.
const enc = new BlobEncoder(layout);
enc.write([1.0, 2.0, 3.0]);   // one 3-component element
enc.write([4.0, 5.0, 6.0]);
const blob = enc.endEncoding();   // -> ValueBlob

// Reinterpret the bytes as a typed array; iterate to read elements back.
const array = new BlobArray(layout, blob);
const elems = [...array];     // ValueVec rows of 3 components
elems[0].at(0);               // 1.0

// Or write the bytes whole, on a builder that owns them until build() seals
// them: layout and count are fixed at construction, so there is no resize.
const builder = new BlobArrayBuilder(layout, 2);            // 2 * 3 floats = 24 bytes
builder.copy(Buffer.from(new Float32Array([1, 2, 3, 4, 5, 6]).buffer));
const sealed = builder.build();   // -> ValueBlob; the builder is spent
builder.isBuilt();                // true

// Raw bytes round-trip through ValueBlob directly.
const raw = new ValueBlob(Buffer.from([1, 2, 3, 4]));
raw.size();                   // 4
raw.sha1();                   // hex digest of the bytes

// Persist to a database: createBlob returns a content-addressable id.
const db = Database.createInMemory();
db.beginTransaction();
const blobId = db.createBlob(layout, blob);
db.commit();

const info = db.blobInfo(blobId);
Number(info.size());                  // byte count (BlobInfo.size() is a BigInt)
info.blobLayout().representation();   // 'float-3'
db.blob(blobId).equals(blob);         // true
db.close();
```

**Content-addressable storage**: `createBlob` hashes layout plus bytes,
so writing the same payload twice yields the same {js:class}`ValueBlobId` and is
stored once. A different layout over the same bytes is a different id.

## Choosing the right class

| Need | Class | Example |
|------|-------|---------|
| Raw byte payload | {js:class}`ValueBlob` | `new ValueBlob(Buffer.from([...]))` |
| Element shape (data type + components) | {js:class}`BlobLayout` | `new BlobLayout('float', 3)` |
| Pack typed elements into bytes | {js:class}`BlobEncoder` | `enc.write(...)`, `enc.endEncoding()` |
| Fill the bytes of a blob, before it is a value | {js:class}`BlobArrayBuilder` / {js:class}`BlobPackBuilder` | `new BlobArrayBuilder(layout, count)`, `build()` |
| Read bytes back as typed elements | {js:class}`BlobArray` / {js:class}`BlobView` | `new BlobArray(layout, blob)` |
| Database reference (content-addressed) | {js:class}`ValueBlobId` | `new ValueBlobId(layout, blob)` |
| Stored-blob metadata and stats | {js:class}`BlobInfo` / {js:class}`BlobStatistics` | `db.blobInfo(id)` |
| Stream a large blob in chunks | {js:class}`BlobStream` | `db.blobStreamCreate(layout, size)` |
| Read a large blob back in pieces | {js:class}`BlobReader` | `db.blobReaderOpen(blobId)`, `blobReaderRead` |

{tip}
The full database blob surface — `createBlob`, `createBlobFromBuffer`,
`blobIds`, `blob`, `readBlob`, `blobInfo`, `blobInfos`, `blobStatistics`, and
the `blobStreamCreate`/`blobStreamAppend`/`blobStreamClose` streaming API — is
documented on {doc}`database`. The Python counterpart of this page is
{doc}`../../dsviper-python/api/blobs`.
{/tip}

Generated from the `@digitalsubstrate/dsviper` TypeScript declarations (`index.d.ts`) by TypeDoc.

## Core Classes

```{js-summary}
BlobLayout
BlobArray
BlobArrayBuilder
BlobPack
BlobPackBuilder
BlobPackDescriptor
BlobPackRegion
```

## Blob I/O

```{js-summary}
BlobStream
BlobReader
BlobEncoder
BlobEncoderLayout
BlobView
BlobData
```

## Database Integration

```{js-summary}
BlobGetting
BlobInfo
BlobStatistics
```

## Reference

```{js:autoclass} BlobLayout
:members:
```

```{js:autoclass} BlobArray
:members:
```

```{js:autoclass} BlobArrayBuilder
:members:
```

```{js:autoclass} BlobPack
:members:
```

```{js:autoclass} BlobPackBuilder
:members:
```

```{js:autoclass} BlobPackDescriptor
:members:
```

```{js:autoclass} BlobPackRegion
:members:
```

```{js:autoclass} BlobStream
:members:
```

```{js:autoclass} BlobReader
:members:
```

```{js:autoclass} BlobEncoder
:members:
```

```{js:autoclass} BlobEncoderLayout
:members:
```

```{js:autoclass} BlobView
:members:
```
```{js:autoclass} BlobData
:members:
```

```{js:autoclass} BlobGetting
:members:
```

```{js:autoclass} BlobInfo
:members:
```

```{js:autoclass} BlobStatistics
:members:
```
