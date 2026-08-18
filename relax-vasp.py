from ase import io
from ase.calculators.vasp import Vasp
from dotenv import load_dotenv


def main():

    atoms = io.read("sample.xyz")

    atoms.calc = Vasp(
        prec="Normal",
        directory="relax",
        encut=500,
        istart=0,
        ismear=1,
        sigma=0.1,
        nsw=400,
        nelmin=5,
        nelm=100,
        ibrion=1,
        potim=0.5,
        isif=3,
        lattice_constraints=[True, True, False],
        isym=2,
        ediff=1e-5,
        ediffg=-5e-4,
        lreal=False,
        lwave=False,
        lcharg=False,
        kpts=(3, 3, 1),
        gamma=True,
        pp="PBE"
    )

    with open("energy.txt", "w") as file:
        print(atoms.get_potential_energy(), file=file)


if __name__ == "__main__":

    load_dotenv()
    main()
