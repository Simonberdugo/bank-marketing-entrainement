=== rf | scaler=robust ===
  {'modele__max_depth': 10, 'modele__min_samples_leaf': 1} -> PR AUC = 0.417 (+/- 0.004)
  {'modele__max_depth': 10, 'modele__min_samples_leaf': 5} -> PR AUC = 0.415 (+/- 0.001)
  {'modele__max_depth': None, 'modele__min_samples_leaf': 1} -> PR AUC = 0.395 (+/- 0.008)
  {'modele__max_depth': None, 'modele__min_samples_leaf': 5} -> PR AUC = 0.417 (+/- 0.005)
Meilleurs paramètres : {'modele__max_depth': None, 'modele__min_samples_leaf': 5}
PR AUC (CV) = 0.417
=== knn | scaler=robust ===
  {'modele__n_neighbors': 25} -> PR AUC = 0.299 (+/- 0.005)
  {'modele__n_neighbors': 50} -> PR AUC = 0.317 (+/- 0.005)
  {'modele__n_neighbors': 100} -> PR AUC = 0.317 (+/- 0.006)
Meilleurs paramètres : {'modele__n_neighbors': 50}
PR AUC (CV) = 0.317
=== logreg | scaler=minmax ===
  {'modele__C': 0.01} -> PR AUC = 0.368 (+/- 0.004)
  {'modele__C': 0.1} -> PR AUC = 0.386 (+/- 0.003)
  {'modele__C': 1.0} -> PR AUC = 0.390 (+/- 0.004)
Meilleurs paramètres : {'modele__C': 1.0}
PR AUC (CV) = 0.390
=== hgb | scaler=minmax ===
  {'modele__learning_rate': 0.05, 'modele__max_depth': 3} -> PR AUC = 0.416 (+/- 0.003)
  {'modele__learning_rate': 0.05, 'modele__max_depth': None} -> PR AUC = 0.430 (+/- 0.010)
  {'modele__learning_rate': 0.1, 'modele__max_depth': 3} -> PR AUC = 0.419 (+/- 0.003)
  {'modele__learning_rate': 0.1, 'modele__max_depth': None} -> PR AUC = 0.426 (+/- 0.006)
Meilleurs paramètres : {'modele__learning_rate': 0.05, 'modele__max_depth': None}
PR AUC (CV) = 0.430
=== rf | scaler=minmax ===
  {'modele__max_depth': 10, 'modele__min_samples_leaf': 1} -> PR AUC = 0.417 (+/- 0.004)
  {'modele__max_depth': 10, 'modele__min_samples_leaf': 5} -> PR AUC = 0.415 (+/- 0.001)
  {'modele__max_depth': None, 'modele__min_samples_leaf': 1} -> PR AUC = 0.395 (+/- 0.008)
  {'modele__max_depth': None, 'modele__min_samples_leaf': 5} -> PR AUC = 0.417 (+/- 0.005)
Meilleurs paramètres : {'modele__max_depth': None, 'modele__min_samples_leaf': 5}
PR AUC (CV) = 0.417
=== knn | scaler=minmax ===
  {'modele__n_neighbors': 25} -> PR AUC = 0.333 (+/- 0.007)
  {'modele__n_neighbors': 50} -> PR AUC = 0.343 (+/- 0.006)
  {'modele__n_neighbors': 100} -> PR AUC = 0.351 (+/- 0.008)
Meilleurs paramètres : {'modele__n_neighbors': 100}
PR AUC (CV) = 0.351

Runs triés par coût croissant :
1/hgb 28 800 €
2/rf 29 655 € 
3/logreg 32 165 €
4/knn 32 290 €

Le modèle retenu est donc hgb car il obtient le coût le plus bas sur le jeu de validation.
Le jeu de test doit rester totalement isolé jusqu'à l'évaluation finale afin de fournir une mesure non biaisée de la performance attendue en production sur de nouveaux clients. Utiliser cout_test pour comparer et départager plusieurs candidats introduit un biais de sélection. C'est pourquoi, on preferera utiliser cout_val que cout_test.
