import pandas as pd


# Reference ranges (CBC standard ranges)
RANGES = {
    "Hemoglobin": (13, 17),
    "WBC": (4800, 10800),
    "Neutrophils": (40, 80),
    "Lymphocyte": (20, 40),
    "Monocytes": (2, 10),
    "Eosinophils": (1, 6),
    "Basophils": (0, 2),
    "Platelet": (150000, 450000),
    "RBC": (4500000, 5500000),
    "HCT": (40, 50),
    "MCV": (80, 100),
    "MCH": (27, 33),
    "MCHC": (31.5, 34.5),
}


def create_status_table(lab_values: dict):
    """
    Convert extracted values into dataframe with status
    """

    rows = []

    for test, value in lab_values.items():

        if test not in RANGES:
            continue

        low, high = RANGES[test]

        if value < low:
            status = "Low"
        elif value > high:
            status = "High"
        else:
            status = "Normal"

        rows.append([test, value, f"{low}-{high}", status])

    df = pd.DataFrame(rows, columns=["Test", "Value", "Range", "Status"])

    return df
