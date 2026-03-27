# Welcome

This project is written in python to generate a **device fingerprint/HWID** based on the following:
- Hardware ID **(Windows Only)**
- Platform identifier
- System Descriptor
- OS Release Version

The program combines all of these into a single string and converts it to SHA256.

It verifies a fingerprint by generating a new one and comparing them. If they are the same, then the fingerprint is valid.

This is in no way secure, and is just a learning project. **Do not use this in production.** Feel free to contribute.


## Usage

```py
import Fingerprint as f

# Generate fingerprint
fingerprint = f.Fingerprint.generate()

# To verify a fingerprint
print(f.Fingerprint.verify(fingerprint))
```

## Types

```py
fingerprint.verify(fingerprint: str) -> bool
fingerprint.generate() -> str
```

