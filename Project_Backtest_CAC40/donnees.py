import yfinance as yf

tickers = [
    "AC.PA", "AI.PA", "AIR.PA", "MT.AS", "CS.PA", "BNP.PA", "EN.PA", "BVI.PA",
    "CAP.PA", "CA.PA", "ACA.PA", "BN.PA", "DSY.PA", "FGR.PA", "ENGI.PA", "EL.PA",
    "ERF.PA", "ENX.PA", "RMS.PA", "KER.PA", "OR.PA", "LR.PA", "MC.PA", "ML.PA",
    "ORA.PA", "RI.PA", "PUB.PA", "RNO.PA", "SAF.PA", "SGO.PA", "SAN.PA", "SU.PA",
    "GLE.PA", "STLAP.PA", "STMPA.PA", "HO.PA", "TTE.PA", "VIE.PA", "DG.PA",
]

prix = yf.download(
    tickers,start= "2014-01-01", end="2026-01-01"
)["Close"]

print(prix.head())
print(prix.tail())
print(prix.isna().sum())  # valeurs manquantes par action

prix.to_csv("prix.csv")
