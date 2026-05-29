import static_ffmpeg

# Cette ligne magique configure automatiquement FFmpeg pour votre script
static_ffmpeg.add_paths()

# Le reste de votre code ne change pas
import whisper


def wav_to_txt_whisper(chemin_wav, chemin_txt):
    try:
        print("Chargement du modèle Whisper (cela peut prendre un moment)...")
        # Le modèle 'base' est un bon compromis entre vitesse et précision
        model = whisper.load_model("base")

        print("Transcription en cours...")
        # Whisper détecte automatiquement la langue, mais on peut la forcer
        resultat = model.transcribe(chemin_wav, language="fr")

        # Extraction du texte
        texte_transcrit = resultat["text"]

        # Enregistrement dans le fichier .txt
        with open(chemin_txt, "w", encoding="utf-8") as f:
            f.write(texte_transcrit.strip())

        print(f"Succès ! Transcription enregistrée dans : {chemin_txt}")

    except Exception as e:
        print(f"Une erreur est survenue : {e}")


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    # wav_to_txt_whisper("video1.wav", "transcription1.txt")
    wav_to_txt_whisper("video2.wav", "transcription2.txt")
    wav_to_txt_whisper("video3.wav", "transcription3.txt")
    wav_to_txt_whisper("video4.wav", "transcription4.txt")
    wav_to_txt_whisper("video5.wav", "transcription5.txt")
    wav_to_txt_whisper("video6.wav", "transcription6.txt")
    wav_to_txt_whisper("video7.wav", "transcription7.txt")