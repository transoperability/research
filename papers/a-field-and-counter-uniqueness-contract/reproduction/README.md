# A field-and-counter uniqueness contract for AES-GCM IV allocation

An injectivity proof and small exact replay for fixed-field and counter-field IV allocation. Disjoint counter leases prevent reuse across crashes under explicit durable-state and device-identity assumptions.

From the unpacked root:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verify.py

Python 3.9 or later is required.
