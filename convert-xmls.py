r"""
Script to search for any vasprun.xml file, convert it to an xyz file, and save it in the same folder
"""

from pathlib import Path

from ase import io


def main():

    for xml_path in Path("samples").rglob("vasprun.xml"):
    
        print(f"dir found: {xml_path.parent}")
        
        # index=slice(None) reads in the whole trajectory
        atoms_xml = io.read(xml_path, format="vasp-xml", index=slice(None))

        # save to the parent folder of the xml file as an xyz file
        io.write(xml_path.parent / "trajectory.xyz", atoms_xml, format="extxyz")


if __name__ == "__main__":

    main()
