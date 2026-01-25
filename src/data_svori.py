from pathlib import Path
import pandas as pd

def load_svori_placeholder(data_dir: Path) -> pd.DataFrame:
    """
    Placeholder: SVORI is restricted. Users with approved access should place files in data/svori/.
    Replace this function once you confirm file formats (SPSS .sav, Stata .dta, CSV extracts, etc.).
    """
    raise FileNotFoundError(
        "SVORI mode requires approved ICPSR access and local files in data/svori/. "
        "No SVORI data is distributed with this repo."
    )

