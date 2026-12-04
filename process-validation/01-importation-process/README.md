# Reproducing the dataset importation process

The basic dataset importation process including API calls and raw metadata handling is described in the [README.md](../../Mapping_files/README.md#importation-process) of the [Mapping_files directory](../../Mapping_files/).

Below are the steps to obtain one file for each of the imported reasearch dataset repositores (GOE, LEO, LUH, OSN) as input for the SDM-RDFizer.

- **Input:** directory containing json files (mapped to LDM) for each reasearch dataset repository (GOE, LEO, LEU, LUH, OSN).
- **Processing:**
    - Execute from base folder (`Nds-WiDaX/`)
    - `python3 process-validation/01-importation-process/preprocess_datasets.py GOE`
    - repeat for all other repos (LEO, LEU, LUH, OSN)
- **Output:** One file containing all preprocessed datasets for each repository.

```
preprocessed-datasets/
├ GOE.json
├ LEO.json
├ LEU.json
├ LUH.json
└ OSN.json
```
