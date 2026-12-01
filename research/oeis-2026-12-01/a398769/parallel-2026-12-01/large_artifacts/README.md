# Lossless certificate archive

Some exact certificate JSON files are large. They are stored as concatenated
XZ parts to keep each repository write small. This packaging does not change
the original certificate bytes or any recorded audit hash.

From the parent continuation directory run:

```sh
python restore_large_artifacts.py
```

The standard-library-only script checks each compressed part, decompresses
the ordered concatenation, checks the exact original byte count and SHA-256,
and writes the original path. Existing matching files are left alone;
different existing files are never overwritten.

`manifest.json` records every original path and hash and every compressed
part. After restoration all reproduction commands in the research notes
operate on their original filenames. The generators can also independently
recreate the certificates.
