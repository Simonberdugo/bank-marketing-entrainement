import pytest
from src.mlops_projet.models.pipeline import MODELES, build_pipeline
from src.mlops_projet.models.tuning import GRILLES, rechercher


@pytest.mark.parametrize("model", MODELES)
def test_noms_grille_acceptes(model):
    params = {nom: valeurs[0] for nom, valeurs in GRILLES[model].items()}
    pipe = build_pipeline(model).set_params(**params)
    assert pipe is not None


def test_rechercher_logreg(jeu):
    X, y = jeu
    recherche = rechercher("logreg", "standard", X, y)
    assert recherche.best_params_["modele__C"] in GRILLES["logreg"]["modele__C"]
