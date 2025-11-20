from gtts import gTTS
import os

# Lyrics for the song
# lyrics = """
# तेरी यादों का चाँद, रातों में चमकता है,
# दिल की हर धड़कन में, नाम तेरा बस्ता है।
# तेरे बिना अधूरी है, मेरी हर एक ख़ुशी,
# तू जो आए पास, हर ग़म भी डरता है।

# तेरे प्यार में खोया, मेरा जहाँ सारा,
# तू ही मेरा सपना, तू ही सहारा।
# सूरज सा जलूँ मैं, तेरे लिए सारा,
# ओ मेरी जान, तू ही सितारा  |
# """

def text_to_song(lyrics):
    # Convert text to speech
    tts = gTTS(text=lyrics, lang='hi', slow=False)

    # Save the audio file
    audio_file = "hindi_song.mp3"
    tts.save(audio_file)

# Play the audio file (optional)
# os.system(f"start {audio_file}")  # For Windows
    os.system(f"open {audio_file}")  # For macOS
# os.system(f"xdg-open {audio_file}")  # For Linux

# print(f"Audio file '{audio_file}' has been created!")
