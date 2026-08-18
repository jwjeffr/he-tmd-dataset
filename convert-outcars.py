r"""
Script to search for any OUTCAR file, convert it to an xyz file, and save it in the same folder
"""

from pathlib import Path


from ase import io


def main():

    for outcar_path in Path("samples").rglob("OUTCAR"):
        
        # index=slice(None) reads in the whole trajectory
        outcar_atoms = io.read(outcar_path, format="vasp-out", index=slice(None))

        # save to the parent folder of the OUTCAR file as an xyz file
        io.write(outcar_path.parent / "outcar.xyz", outcar_atoms, format="extxyz")


if __name__ == "__main__":

    main()
