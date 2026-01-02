import os
from argparse import ArgumentParser

import numpy as np
import pandas as pd
import pyreadstat

INTEGER_COLS = [
    "id_persona",
    "regCom",
    "Edad",
    "Año_diag",
    "Morfologia",
    "Comportamiento",
    "Base_diagnostico",
]
INVALID_REG_CODES = [14201, 14202, 14203, 14204]
CANCER_CODES = [
    "C16 Tumor maligno del estómago",
    "C18 Tumor maligno del colon",
    "C34 Tumor maligno de los bronquios y del pulmón",
    "C50 Tumor maligno de la mama",
    "C53 Tumor maligno del cuello del útero",
    "C67 Tumor maligno de la vejiga urinaria",
]


def mkdir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def main(args) -> None:
    # check if input file is available
    if not os.path.isfile(args.input):
        raise FileNotFoundError(f"Input file {args.input} not found.")

    # if output contains a directory, create it if it doesn't exist
    output_dir = os.path.dirname(args.output)
    if output_dir:
        mkdir(output_dir)

    # read .sav file
    df, meta = pyreadstat.read_sav(
        args.input,
        dates_as_pandas_datetime=True,
        user_missing=True,
        apply_value_formats=True,
        formats_as_category=True,
    )

    # set integer columns to int type
    df[INTEGER_COLS] = df[INTEGER_COLS].astype(int)

    # convert RPC codes to province names
    df["RPC"] = (
        df["RPC"]
        .astype("category")
        .cat.rename_categories(
            {
                1.0: "Antofagasta",
                2.0: "Concepcion",
                3.0: "BioBio",
                4.0: "Los Rios",
                5.0: "Arica y Parinacota",
                6.0: "Maule",
            }
        )
    )

    # convert sex to labels
    df["Sexo"] = (
        df["Sexo"]
        .astype("category")
        .cat.rename_categories({1.0: "Male", 2.0: "Female"})
    )

    # quinquennial age groups
    quinquennial_cat = {
        float(i): f"{v:d}-{v + 4:d}" for i, v in enumerate(np.arange(0, 80, 5), start=1)
    }
    quinquennial_cat[17.0] = "80 +"

    df["Quinquenios_edad"] = (
        df["Quinquenios_edad"]
        .astype("category")
        .cat.rename_categories(quinquennial_cat)
    )

    # Age groups
    df["Grupo_edad_1"] = (
        df["Grupo_edad_1"]
        .astype("category")
        .cat.rename_categories(
            {
                1.0: "0-14",
                2.0: "15-29",
                3.0: "30-49",
                4.0: "50-69",
                5.0: "70 +",
            }
        )
    )

    # Vital Status
    df["VM"] = (
        df["VM"]
        .astype("category")
        .cat.rename_categories({1.0: "Alive", 2.0: "Deceased"})
    )

    # Filtering outliers and other unwanted data
    df_filtered = df.drop(index=df[df["Comportamiento"] > 3].index).drop(
        index=df[df["regCom"].isin(INVALID_REG_CODES)].index
    )
    df_filtered = df_filtered[df_filtered["Nombre_Cancer"].isin(CANCER_CODES)]

    # Finally, we export to csv
    df_filtered.to_csv(args.output, index=False)
    print("Filtered data saved to", args.output)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument(
        "--input",
        "-i",
        type=str,
        default="data/BBDD_RPC_1998-2019_ID.sav",
        help="Path to the input .sav file",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=str,
        default="data/FilteredData.csv",
    )

    args = parser.parse_args()
    main(args)
