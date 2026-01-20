# Step 1A: Setup Text to Speech-TTS-model with gTTS
import os
from gtts import gTTS

def text_to_speech_with_gtts_old(input_text, output_filepath):
  language = "en"

  audioobj = gTTS(
    text = input_text,
    lang = language,
    slow = False
  )
  audioobj.save(output_filepath)


input_text = "Hi this is AI with Yash!"
# text_to_speech_with_gtts_old(input_text = input_text, output_filepath="gtts_testing.mp3")

# Step 1B: Setup Text to Speech-TTS-model with ElevenLabs
import os
from dotenv import load_dotenv
from elevenlabs import save
from elevenlabs.client import ElevenLabs


load_dotenv() 

ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_elevenlabs_old(input_text, output_filepath):
    if not ELEVENLABS_API_KEY:
        print("ERROR: ELEVENLABS_API_KEY not found in environment variables!")
        return

    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    
    audio = client.text_to_speech.convert(
        text=input_text,
        voice_id="21m00Tcm4TlvDq8ikWAM",
        output_format="mp3_22050_32",
        model_id="eleven_turbo_v2"
    )
    save(audio, output_filepath)

input_text = "Hi this is AI with Yash!"
# text_to_speech_with_elevenlabs_old(input_text=input_text, output_filepath="elevenlabs_testing.mp3")


# Step 2: Use Model for Text output to Voice
import subprocess
import platform
import os
import time
from gtts import gTTS
from elevenlabs import save
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_gtts(input_text, output_filepath):
    language = "en"
    audioobj = gTTS(text=input_text, lang=language, slow=False)
    audioobj.save(output_filepath)
    
    os_name = platform.system()
    try:
        if os_name == "Darwin":
            subprocess.run(["afplay", output_filepath])
        elif os_name == "Windows":
            full_path = os.path.abspath(output_filepath)
            # Use a more direct MediaPlayer command with a forced .Play() signal
            powershell_command = f"""
            Add-Type -AssemblyName presentationCore;
            $player = New-Object system.windows.media.mediaplayer;
            $player.Open('{full_path}');
            $player.Play();
            while ($player.NaturalDuration.HasTimeSpan -eq $false) {{ Start-Sleep -Milliseconds 100 }};
            Start-Sleep -Seconds $player.NaturalDuration.TimeSpan.TotalSeconds;
            """
            subprocess.run(["powershell", "-Command", powershell_command])
        elif os_name == "Linux":
            subprocess.run(["aplay", output_filepath])
    except Exception as e:
        print(f"An error occurred: {e}")

def text_to_speech_with_elevenlabs(input_text, output_filepath):
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    audio = client.text_to_speech.convert(
        text=input_text,
        voice_id="21m00Tcm4TlvDq8ikWAM",
        output_format="mp3_22050_32",
        model_id="eleven_turbo_v2"
    )
    save(audio, output_filepath)
    
    os_name = platform.system()
    try:
        if os_name == "Darwin":
            subprocess.run(["afplay", output_filepath])
        elif os_name == "Windows":
            full_path = os.path.abspath(output_filepath)
            powershell_command = f"""
            Add-Type -AssemblyName presentationCore;
            $player = New-Object system.windows.media.mediaplayer;
            $player.Open('{full_path}');
            $player.Play();
            while ($player.NaturalDuration.HasTimeSpan -eq $false) {{ Start-Sleep -Milliseconds 100 }};
            Start-Sleep -Seconds $player.NaturalDuration.TimeSpan.TotalSeconds;
            """
            subprocess.run(["powershell", "-Command", powershell_command])
        elif os_name == "Linux":
            subprocess.run(["aplay", output_filepath])
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    input_text = "Hi this is AI with Yash, autoplay testing!"/

    print("Testing gTTS playback...")

    text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing_autoplay.mp3")

    # text_to_speech_with_elevenlabs(input_text=input_text, output_filepath="elevenlabs_testing_autoplay.mp3")