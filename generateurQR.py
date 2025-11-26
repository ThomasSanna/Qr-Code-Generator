import qrcode
import argparse
import sys

def creer_qr_code(url: str, nom_fichier: str):
    """
    Génère un QR code à partir d'une URL et le sauvegarde dans un fichier image.

    Args:
        url (str): L'URL à encoder dans le QR code.
        nom_fichier (str): Le nom du fichier image de sortie (ex: mon_qr_code.png).
    """
    try:
        # Configuration de l'objet QR Code
        #   - version: Contrôle la taille du QR Code (1-40). None pour un ajustement automatique.
        #   - error_correction: Niveau de correction d'erreur.
        #     qrcode.constants.ERROR_CORRECT_L: ~7% de correction
        #     qrcode.constants.ERROR_CORRECT_M: ~15% de correction (défaut)
        #     qrcode.constants.ERROR_CORRECT_Q: ~25% de correction
        #     qrcode.constants.ERROR_CORRECT_H: ~30% de correction
        #   - box_size: Taille en pixels de chaque "boîte" du QR code.
        #   - border: Épaisseur de la bordure (en nombre de boîtes).
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )

        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        img.save(nom_fichier)
        
        print(f"qr code généré OK : {nom_fichier}")

    except Exception as e:
        print(f"Erreur : {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Génère un QR code à partir d'un lien (URL : http://... ou https://...) et le sauvegarde dans un fichier image."
    )
    
    parser.add_argument(
        "url", 
        type=str, 
        help="Le lien (URL) à convertir en QR code."
    )
    
    parser.add_argument(
        "-o", "--output", 
        type=str, 
        default="qrcode.png", 
        help="Nom du fichier de sortie pour l'image du QR code (par défaut: qrcode.png)."
    )

    args = parser.parse_args()

    creer_qr_code(args.url, args.output)
