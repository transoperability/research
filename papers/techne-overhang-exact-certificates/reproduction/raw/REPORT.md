# Exact spinal and non-spinal overhang replay

The verified spinal sizes are 16 and 20 through 31. The interval verifier checks 309 candidate-height root brackets. At each winning height the shield and column construction satisfies the force and contact requirements, the root contains the table reaction, and the top of the spine is the rightmost block.

The 31-block case uses a nine-block spine and a thirteen-block column on the second shield. The winning overhang lies in (2.6767356106640, 2.6767356106641). The smallest certified clearance lower endpoint over the checked sizes is at 24 blocks, approximately 0.01849744856. All certified endpoints exceed 0.01849.

Rational non-spinal witnesses at 20 and 30 blocks have exact right edges 11598723851/5000000000 and 338569095931/125000000000 and exceed the checked spinal upper endpoints. They provide unrestricted single-root lower bounds.

Run from the extracted archive:

```sh
python3 -I -B -O verification/verify_overhang_20261201.py
```
