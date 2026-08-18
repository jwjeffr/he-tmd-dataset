r"""
Code to generate samples of transition metal dichalcogenides (TMDs) with random compositions of transition metals and chalcogens.

The generated samples are saved in the "samples" folder, with each sample in its own subfolder named after the sample index 
(e.g., "samples/0", "samples/1", etc.). Each sample is saved as an xyz file named "sample.xyz".
"""

from pathlib import Path

from ase.build import mx2
from ase.data import atomic_numbers
from ase import io
import numpy as np


NUM_SAMPLES: int = 100
RNG: np.random.Generator = np.random.default_rng(seed=0)
CHALCOGENS: list[str] = ["S", "Se", "Te"]
TRANSITION_METALS: list[str] = ["Ta", "Mo", "W"]
SAMPLES_PATH: Path = Path("samples")


def main():

    # we need the atomic numbers within each sublattice so we can set compositions later
    atomic_numbers_transition_metals = np.fromiter(
        (atomic_numbers[symbol] for symbol in TRANSITION_METALS),
        dtype=int
    )
    atomic_numbers_chalcogens = np.fromiter(
        (atomic_numbers[symbol] for symbol in CHALCOGENS),
        dtype=int
    )

    # vasp needs pbc to be true in all directions, so we need to make a relatively big vacuum layer in the z-direction 
    # to avoid interactions between periodic images
    sheet = mx2(formula="WS2", size=(4, 4, 1), vacuum=40.0)
    sheet.pbc = True

    # get the indices of the transition metals and chalcogens in the sheet so we can set their compositions later
    transition_metal_indices, _ = np.where(
        sheet.numbers[:, None] == atomic_numbers_transition_metals[None, :]
    )
    chalcogen_indices, _ = np.where(
        sheet.numbers[:, None] == atomic_numbers_chalcogens[None, :]
    )

    for sample in range(NUM_SAMPLES):

        # need to make a copy of the sheet so we don't overwrite the previous sample
        alloy = sheet.copy()

        # randomly choose a subset of transition metals and chalcogens
        num_transition_metals = RNG.integers(low=1, high=len(TRANSITION_METALS), endpoint=True)
        num_chalcogens = RNG.integers(low=1, high=len(CHALCOGENS), endpoint=True)

        transition_metals_sampled = RNG.choice(TRANSITION_METALS, replace=False, size=num_transition_metals)
        chalcogens_sampled = RNG.choice(CHALCOGENS, replace=False, size=num_chalcogens)

        # randomly assign compositions to the transition metals and chalcogens, ensuring that the compositions sum to 1
        metal_composition = RNG.uniform(low=0.0, high=1.0, size=len(transition_metals_sampled))
        metal_composition /= metal_composition.sum()
        chalcogen_composition = RNG.uniform(low=0.0, high=1.0, size=len(chalcogens_sampled))
        chalcogen_composition /= chalcogen_composition.sum()

        alloy.symbols[transition_metal_indices] = RNG.choice(
            a=transition_metals_sampled,
            p=metal_composition,
            size=len(transition_metal_indices)
        )
        alloy.symbols[chalcogen_indices] = RNG.choice(
            a=chalcogens_sampled,
            p=chalcogen_composition,
            size=len(chalcogen_indices)
        )

        # create a subfolder for the sample and save the alloy as an xyz file
        sample_dir = SAMPLES_PATH / f"{sample:0d}"
        sample_dir.mkdir(exist_ok=True, parents=True)
        
        io.write(sample_dir / "sample.xyz", alloy, format="extxyz")


if __name__ == "__main__":

    main()
