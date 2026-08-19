r"""
Script to search for any vasprun.xml file, convert it to an xyz file, and save it in the same folder
"""

from pathlib import Path

from ase import io


def main():

    for xml_path in Path("samples").rglob("vasprun.xml"):
        
        # index=slice(None) reads in the whole trajectory
        atoms_xml = io.read(xmp_path, format="vasp-xml", index=slice(None))

        # save to the parent folder of the OUTCAR file as an xyz file
        io.write(xml_path.parent / "outcar.xyz", atoms_xml, format="extxyz")


if __name__ == "__main__":

    main()
