from pathlib import Path
from ase import io


def main():

    for outcar_path in Path("samples").rglob("OUTCAR"):

        try:
            outcar_atoms = io.read(outcar_path, format="vasp-out", index=slice(None))
        except AssertionError:
            print(f"skipping {outcar_path} for now")
            continue

        xyz_path = outcar_path.parent / "outcar.xyz"
        io.write(xyz_path, outcar_atoms, format="extxyz")


if __name__ == "__main__":

    main()
