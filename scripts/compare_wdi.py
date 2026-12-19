"""Compare local World Bank bulk ZIPs with the frozen Singapore report."""
import argparse
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
CODES = {
    "inflation": "FP.CPI.TOTL.ZG",
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "trade": "NE.TRD.GNFS.ZS",
    "private_credit": "FS.AST.PRVT.GD.ZS",
    "fdi_usd_million": "BX.KLT.DINV.CD.WD",
    "fdi_gdp": "BX.KLT.DINV.WD.GD.ZS",
}


def compare(folder):
    report = pd.read_csv(ROOT / "data/source/singapore_1975_2020.csv", index_col="year")
    wdi = pd.DataFrame(index=report.index)
    differences = []
    for name, code in CODES.items():
        with ZipFile(folder / code) as archive:
            (filename,) = [n for n in archive.namelist() if n.startswith("API_")]
            with archive.open(filename) as stream:
                print(code, stream.readline().decode("utf-8-sig").strip())
                stream.readline()
                print(stream.readline().decode().strip())
            with archive.open(filename) as stream:
                data = pd.read_csv(stream, skiprows=4, index_col="Country Code")
        values = data.loc["SGP", report.index.astype(str)].astype(float).to_numpy()
        wdi[name] = values / (1e6 if name == "fdi_usd_million" else 1)
        if wdi[name].isna().any():
            raise ValueError(f"Missing observations for {code}")
        for year, delta in (wdi[name] - report[name]).items():
            if abs(delta) >= 0.005:
                differences.append([year, code, report.at[year, name], wdi.at[year, name], delta])
    fields = ["year", "indicator", "report", "wdi", "wdi_minus_report"]
    print(pd.DataFrame(differences, columns=fields).to_csv(index=False, float_format="%.8f", lineterminator="\n"))
    for label, frame in [("report", report), ("wdi", wdi)]:
        x = frame[["gdp_growth", "trade", "inflation", "private_credit"]]
        fit = sm.OLS(frame.fdi_gdp, sm.add_constant(x)).fit(
            cov_type="HAC", cov_kwds={"maxlags": 2, "use_correction": True}, use_t=True
        )
        print(label, pd.DataFrame({"slope": fit.params, "p": fit.pvalues}), sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="ZIP files named by indicator code")
    compare(parser.parse_args().folder)
