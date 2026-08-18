from ase import io
from ase.calculators.vasp import Vasp
from dotenv import load_dotenv


def main():

    atoms = io.read("relax/OUTCAR", format="vasp-out", index=-1)

    atoms.calc = Vasp(
        directory="md",

        # Exchange-correlation and electronic structure
        xc="PBE",
        prec="Accurate",
        encut=500,             # Verify this is stress-converged
        istart=0,

        ismear=1,              # Appropriate if the system is metallic
        sigma=0.1,

        ediff=1e-6,
        nelmin=5,
        nelm=100,

        lreal=False,
        lwave=False,
        lcharg=False,

        # Molecular dynamics
        ibrion=0,
        mdalgo=3,              # Langevin thermostat + Parrinello-Rahman
        tebeg=50,
        teend=400,
        potim=1.0,             # fs; consider 0.5 fs if H is present
        nsw=5000,              # 5 ps at 1 fs/step

        # Atomic Langevin friction: one value per POTCAR species
        langevin_gamma=[10.0] * len(set(atoms.get_chemical_symbols())),   # ps^-1

        # Cell dynamics
        isif=3,
        lattice_constraints=[True, True, False],
        langevin_gamma_l=10.0,               # ps^-1
        pmass=1000.0,                         # amu

        # Target external pressure
        pstress=0.0,                          # kbar

        # MD should not impose crystal symmetry
        isym=0,

        # Surface k-point sampling
        kpts=(3, 3, 1),
        gamma=True,
    )

    with open("energy.txt", "a") as file:
        print(atoms.get_potential_energy(), file=file)


if __name__ == "__main__":

    load_dotenv()
    main()
