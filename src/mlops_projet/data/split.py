import pandas as pd
from sklearn.model_selection import train_test_split

from src.mlops_projet.data.load import load_bank_data
from src.mlops_projet.features.build import build_features, build_target

SEED = 42  # graine : le même découpage à chaque lancement
TEST_SIZE = 0.2  # 20 % du fichier pour le test
VAL_SIZE = 0.25  # 25 % du reste (80 %) = 20 % du fichier pour la validation


def charger_et_decouper() -> tuple[
    pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, pd.Series
]:
    df = load_bank_data()  # charge les 45 211 clients
    X = build_features(df)  # les 19 colonnes d'entrée
    y = build_target(df)  # la cible : 1 si le client a souscrit, 0 sinon
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=SEED, stratify=y
    )
    # 2e découpage : temp (80 %) → train (60 % du fichier) + validation (20 %)
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=VAL_SIZE, random_state=SEED, stratify=y_temp
    )
    return X_train, X_val, X_test, y_train, y_val, y_test
