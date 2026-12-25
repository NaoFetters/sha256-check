# sha256-check

A small Python CLI to compute and verify SHA-256 checksums of files.

## Features

- Compute SHA-256 digests for one or more files
- Write checksum lists compatible with the classic `sha256sum` format
- Verify files against a saved checksum list
- Streams files in chunks, so large files work with constant memory

## Requirements

Python 3.9+ (standard library only)

## Usage

```bash
# Print checksums
python sha256_check.py file1.bin file2.bin

# Save checksums to a file
python sha256_check.py -o checksums.txt file1.bin file2.bin

# Verify files against a checksum list
python sha256_check.py --check checksums.txt
```

Example output:

```
$ python sha256_check.py --check checksums.txt
file1.bin: OK
file2.bin: OK
```

The command exits with a non-zero status if any file is missing or does not match.

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT
