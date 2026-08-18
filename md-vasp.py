r"""
Thin wrapper code to run a molecular dynamics simulation using VASP on the last frame of a relaxation calculation. 
The simulation is run in the "md" folder, and the potential energy of each frame is appended to "energy.txt".
"""

from ase import io
from ase.calculators.vasp import Vasp
from dotenv import load_dotenv


def main():

    # need to read in the last frame of the corresponding relaxation calculation, which is saved in the "relax" folder
    atoms = io.read("relax/OUTCAR", format="vasp-out", index=-1)

    # settings to run NPT MD using the PBE functional with the c-lattice vector constrained
    # these arguments correspond to vasp parameters, which can be found in the VASP manual
    # https://vasp.at/wiki/index.php/The_VASP_Manual
    atoms.calc = Vasp(
        directory="md",
        xc="PBE",
        prec="Accurate",
        encut=500,
        istart=0,
        ismear=1,
        sigma=0.1,
        ediff=1e-6,
        nelmin=5,
        nelm=100,
        lreal=False,
        lwave=False,
        lcharg=False,
        ibrion=0,
        mdalgo=3,
        tebeg=50,
        teend=400,
        potim=1.0,
        nsw=5000,
        langevin_gamma=[10.0] * len(set(atoms.get_chemical_symbols())),   # ps^-1
        isif=3,
        lattice_constraints=[True, True, False],
        langevin_gamma_l=10.0,
        pmass=1000.0,
        pstress=0.0,
        isym=0,
        kpts=(3, 3, 1),
        gamma=True,
    )

    # Atoms.get_potential_energy() will run the MD simulation and return the potential energy of the last frame
    with open("energy.txt", "a") as file:
        print(atoms.get_potential_energy(), file=file)


if __name__ == "__main__":

    # load in the ASE environment variables defined in .env
    load_dotenv()
    main()
