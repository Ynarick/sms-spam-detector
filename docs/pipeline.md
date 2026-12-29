Explication du pipeline 
1. Données : SMS en anglais du jeu SMS Spam Collection (UCI). 
2. Nettoyage : les messages en double sont supprimés. 
3. Séparation : 80 % pour l'entraînement, 20 % pour le test. 
4. TF-IDF : chaque message devient une liste de nombres selon l'importance des mots. 
5. Réseau de neurones : une couche cachée de 32 neurones classe le message. 
6. Sauvegarde : le modèle est enregistré dans model/model.joblib. 
7. API : FastAPI, hébergée sur Render, reçoit le message et renvoie le résultat. 
8. Interface : la page sur Hugging Face appelle l'API.
