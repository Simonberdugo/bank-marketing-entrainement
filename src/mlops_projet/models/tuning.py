import argparse

from sklearn.model_selection import GridSearchCV, StratifiedKFold

from src.mlops_projet.data.split import charger_et_decouper
from src.mlops_projet.models.pipeline import MODELES, SCALERS, build_pipeline

GRILLES = {
    "logreg": {
        "modele__C": [0.01, 0.1, 1.0],
    },
    "hgb": {
        "modele__learning_rate": [0.05, 0.1],
        "modele__max_depth": [3, None],
    },
    "rf": {
        "modele__max_depth": [10, None],
        "modele__min_samples_leaf": [1, 5],
    },
    "knn": {
        "modele__n_neighbors": [25, 50, 100],
    },
}


def rechercher(model: str, scaler: str, X, y) -> GridSearchCV:
    """Lance une recherche par grille avec validation croisée stratifiée à 3 plis."""
    if model not in GRILLES:
        raise ValueError(f"Modèle inconnu : {model}")

    cv = StratifiedKFold(3, shuffle=True, random_state=42)
    recherche = GridSearchCV(
        estimator=build_pipeline(model, scaler),
        param_grid=GRILLES[model],
        scoring="average_precision",
        cv=cv,
        n_jobs=-1,
    )
    recherche.fit(X, y)
    return recherche


def main() -> None:
    parser = argparse.ArgumentParser(description="Recherche d'hyperparamètres (GridSearchCV)")
    parser.add_argument("--model", choices=MODELES, default="logreg", help="Modèle à optimiser")
    parser.add_argument(
        "--scaler", choices=list(SCALERS.keys()), default="standard", help="Normalisation"
    )
    args = parser.parse_args()

    X_train, _, _, y_train, _, _ = charger_et_decouper()
    recherche = rechercher(args.model, args.scaler, X_train, y_train)

    print(f"=== {args.model} | scaler={args.scaler} ===")
    for params, mean_score, std_score in zip(
        recherche.cv_results_["params"],
        recherche.cv_results_["mean_test_score"],
        recherche.cv_results_["std_test_score"],
        strict=False,
    ):
        print(f"  {params} -> PR AUC = {mean_score:.3f} (+/- {std_score:.3f})")

    print(f"Meilleurs paramètres : {recherche.best_params_}")
    print(f"PR AUC (CV) = {recherche.best_score_:.3f}")


if __name__ == "__main__":
    main()
