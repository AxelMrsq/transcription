import os
from moviepy import VideoFileClip


def mp4_to_wav(chemin_video, chemin_audio_sortie):
    """Convertit une vidéo MP4 en fichier audio WAV.

    :param chemin_video: Chemin complet vers le fichier MP4.
    :param chemin_audio_sortie: Chemin complet où enregistrer le fichier WAV.
    """
    try:
        # Vérifier si le fichier vidéo existe
        if not os.path.exists(chemin_video):
            print(f"Erreur : Le fichier '{chemin_video}' n'existe pas.")
            return

        print("Chargement de la vidéo...")
        # Charger le fichier vidéo
        video = VideoFileClip(chemin_video)

        print("Extraction et conversion de l'audio en cours...")
        # Extraire l'audio et l'écrire au format WAV
        # L'extension .wav indique automatiquement à moviepy d'utiliser le bon codec
        video.audio.write_audiofile(chemin_audio_sortie, codec="pcm_s16le")

        # Fermer le clip vidéo pour libérer les ressources du système
        video.close()
        print(f"Succès ! Le son a été sauvegardé ici : {chemin_audio_sortie}")

    except Exception as e:
        print(f"Une erreur est survenue lors de la conversion : {e}")


# --- EXEMPLE D'UTILISATION ---
if __name__ == "__main__":
    # Remplacez par le nom de votre fichier vidéo
    fichier_video = "video3.mp4"

    # Nom du fichier audio que vous souhaitez obtenir
    fichier_audio = "video3.wav"

    mp4_to_wav(fichier_video, fichier_audio)

    # Remplacez par le nom de votre fichier vidéo
    fichier_video = "video4.mp4"

    # Nom du fichier audio que vous souhaitez obtenir
    fichier_audio = "video4.wav"

    mp4_to_wav(fichier_video, fichier_audio)

    # Remplacez par le nom de votre fichier vidéo
    fichier_video = "video5.mp4"

    # Nom du fichier audio que vous souhaitez obtenir
    fichier_audio = "video5.wav"

    mp4_to_wav(fichier_video, fichier_audio)

    # Remplacez par le nom de votre fichier vidéo
    fichier_video = "video6.mp4"

    # Nom du fichier audio que vous souhaitez obtenir
    fichier_audio = "video6.wav"

    mp4_to_wav(fichier_video, fichier_audio)

    # Remplacez par le nom de votre fichier vidéo
    fichier_video = "video7.mp4"

    # Nom du fichier audio que vous souhaitez obtenir
    fichier_audio = "video7.wav"

    mp4_to_wav(fichier_video, fichier_audio)