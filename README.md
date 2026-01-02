# Cancer Population Registries Dataset

This repository provides the dataset used in the study **"Regional Disparities in Cancer Incidence and Survival in Chile: A 20-year Population-Based Analysis"** authored by Orietta Nicolis, Diego Mellado, Denisse de los Angeles, Fabrizio Ruggeri, and Carla Taramasco.

## Original Data Source

The original data are publicly available from the Chilean Ministry of Health (MINSAL) at the [following link](https://epi.minsal.cl/wp-content/uploads/2023/08/BD_RPC_1998-2019_ID.zip).

Access to the official source is restricted by geolocation.
Users may require a VPN configured to a Chilean location in order to download the data.
The compressed file from the link contains the following elements:

- The full dataset `BBDD_RPC_1998-2019_ID.sav` in SPSS format
- A Codebook in `pdf` format containing the original field descriptions (in Spanish).

## Pre-processing

The script `preprocess.py` implements the preprocessing stages described in the associated paper.
It generates a filtered dataset in `csv` format corresponding to the data used in our analyses.
This file is available [in the `data/` folder](data/FilteredData.csv) of this repository.

### Requirements

The preprocessing script depends on the following Python packages:

- `numpy`
- `pandas`
- `pyreadstat`

### Execution

We recommend using [`uv`](https://github.com/astral-sh/uv) to manage dependencies and execute the script.
The following command will run the preprocessing pipeline and generate the output file from the original `.sav` file, provided the path.

```bash
uv run preprocess.py -i path/to/BBDD_RPC_1998-2019-ID.sav
```

By default, the output path is written to `data/FilteredData.csv`.
This location can be modified using the `-o`, or `--output` command-line arguments.
