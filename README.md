# Générateur de QR Code à partir d'un lien (URL)

## Principe

Ce script Python permet de générer, à partir d'un lien, un QR code et de le sauvegarder sous forme d'image. Il utilise la bibliothèque `qrcode` pour créer le QR code.

## Utilisation

Prérequis :

Mettre en place l'environnement Python et installer requirements :

```bash
python -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate

pip install -r requirements.txt
```

Pour exécuter le script, utilisez la ligne de commande suivante :

```bash
python generateurQR.py "http://exemple.com" -o "mon_qr_code.png"
```
- `"http://exemple.com"` : Remplacez par le lien que vous souhaitez convertir en QR code.
- `"-o"` : Option pour spécifier le nom du fichier de sortie. (optionnel)
- `"mon_qr_code.png"` : Remplacez par le nom que vous souhaitez donner au fichier de sortie.

Le fichier image sera sauvegardé dans le répertoire courant avec le nom spécifié ou `qrcode.png` par défaut.