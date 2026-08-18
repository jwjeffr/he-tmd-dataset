r"""
Thin wrapper code to run a structural relaxation using VASP. 
The simulation is run in the "relax" folder, and the potential energy of each frame is appended to "energy.txt".
"""

from ase import io
from ase.calculators.vasp import Vasp
from dotenv import load_dotenv


def main():

    # need to read in the sample created by make-samples.py, which is saved in the "samples" folder
    atoms = io.read("sample.xyz")

    # settings to run structural relaxation using the PBE functional with the c-lattice vector constrained
    # these arguments correspond to vasp parameters, which can be found in the VASP manual
    # https://vasp.at/wiki/index.php/The_VASP_Manual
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

    # Atoms.get_potential_energy() will run the structural relaxation and return the potential energy of the last frame
    with open("energy.txt", "w") as file:
        print(atoms.get_potential_energy(), file=file)


if __name__ == "__main__":

    # load in the ASE environment variables defined in .env
    load_dotenv()
    main()
