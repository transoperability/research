from pathlib import Path
import runpy

folder = Path(__file__).resolve().parent
runpy.run_path(str(folder / "spectral.py"), run_name="__main__")
tree = runpy.run_path(str(folder / "tree_certificates.py"))
pairs, orbits = tree["build_orbits_6"]()
multiplicities = {mask: size for mask, size, _ in orbits}
certificates = tree["T2_CERTIFICATES"]
if set(certificates) != {5873, 5950}:
    raise SystemExit("Incorrect tree certificate identities")
for mask, expected in ((5873, 120), (5950, 180)):
    matrix = tree["mask_to_M"](mask, pairs)
    if multiplicities[mask] != expected:
        raise SystemExit("Incorrect multiplicity")
    if not tree["verify_class_T2_certificate"](matrix, *certificates[mask]):
        raise SystemExit("Tree certificate failed")
controls = tree["run_negative_controls"](pairs)
print(f"TREE_CERTIFICATES_PASS certified=2/2 labels=300 controls={controls}/3")
