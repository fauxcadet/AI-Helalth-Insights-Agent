import re


def normalize_number(value: str):
    """Convert numbers like 5,100 → 5100"""
    return float(value.replace(",", ""))


def extract_lab_values(text: str):

    patterns = {
        "Hemoglobin": r"HEMOGLOBIN\s+([\d\.]+)",
        "WBC": r"TOTAL\s+LEUKOCYTE\s+COUNT\s+([\d,]+)",
        "Neutrophils": r"NEUTROPHILS\s+([\d\.]+)",
        "Lymphocyte": r"LYMPHOCYTE.*?([\d\.]+)",
        "Monocytes": r"MONOCYTES.*?([\d\.]+)",
        "Eosinophils": r"EOSINOPHILS\s+([\d\.]+)",
        "Basophils": r"BASOPHILS\s+([\d\.]+)",
        "Platelet": r"PLATELET\s+COUNT\s+([\d\.]+)\s+lakhs",
        "RBC": r"TOTAL\s+RBC\s+COUNT\s+([\d\.]+)",
        "HCT": r"HEMATOCRIT.*?([\d\.]+)",
        "MCV": r"MCV\s+([\d\.]+)",
        "MCH": r"MCH\s+([\d\.]+)",
        "MCHC": r"MCHC.*?([\d\.]+)",
    }

    results = {}

    for name, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            val = normalize_number(match.group(1))

            # 🔥 unit normalization
            if name == "Platelet":
                val = val * 100000   # lakhs → actual count

            if name == "RBC":
                val = val * 1_000_000  # million → count

            results[name] = val

    return results
