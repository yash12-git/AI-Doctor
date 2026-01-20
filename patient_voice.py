# # Step 1: Setup Audio Recorder(ffmpeg & portaudio)
# import logging
# import speech_recognition as sr
# from pydub import AudioSegment
# from io import BytesIO

# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# def record_audio(file_path, timeout=20, phrase_time_limit=None):
#     recognizer = sr.Recognizer()
    
#     try:
#         # Let's try device_index=1 (the first Realtek one) as it's usually more stable
#         with sr.Microphone(device_index=12) as source:
#             logging.info("Adjusting for ambient noise...")
#             recognizer.adjust_for_ambient_noise(source, duration=1)
            
#             # Sensitivity setting
#             recognizer.pause_threshold = 1.0 
            
#             logging.info("Start speaking now...")
            
#             # ONLY ONE listen command here
#             audio_data = recognizer.listen(source, timeout=20, phrase_time_limit=10)
#             logging.info("Recording complete.")
            
#             # Process the audio
#             wav_data = audio_data.get_wav_data()
#             audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
#             audio_segment.export(file_path, format="mp3", bitrate="128k", parameters=["-ar", "16000"])
            
#             logging.info(f"Audio saved to {file_path}")

#     except Exception as e:
#         logging.error(f"An error occurred: {e}")

# audio_filepath="patient_voice_test_for_patient.mp3"
# record_audio(file_path=audio_filepath)

# # Step 2: Setup Speech to text-STT-model for transcription
# import os
# from groq import Groq

# GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
# client = Groq(api_key = GROQ_API_KEY)
# stt_model = "whisper-large-v3"
# audio_file = open(audio_filepath, "rb")
# transcription = client.audio.transcriptions.create(
#     model = stt_model,
#     file = audio_file,
#     language = "en"
# )

# print(transcription.text)



# Step 1: Setup Audio Recorder(ffmpeg & portaudio)
import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            recognizer.pause_threshold = 1.0 
            logging.info("Start speaking now...")
            
            # Record the audio
            audio_data = recognizer.listen(source, timeout=20, phrase_time_limit=10)
            logging.info("Recording complete.")
            
            # Process the audio
            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            audio_segment.export(file_path, format="mp3", bitrate="128k")
            
            logging.info(f"Audio saved to {file_path}")
            return True # Successfully recorded

    except Exception as e:
        logging.error(f"An error occurred: {e}")
        return False # Failed to record

audio_filepath="patient_voice_test_for_patient.mp3"
# We only run Step 2 if Step 1 actually works!
if record_audio(file_path=audio_filepath):

    # Step 2: Setup Speech to text-STT-model for transcription
    from groq import Groq
    from dotenv import load_dotenv
    load_dotenv()

    GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
    stt_model = "whisper-large-v3"


    def transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY):
        client = Groq(api_key=GROQ_API_KEY)
        
        with open(audio_filepath, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model=stt_model,
                file=audio_file,
                language="en"
            )

        print("\n--- WHAT YOU SAID ---")
        print(transcription.text)
        print("---------------------\n")
        
        return transcription.text

    speech_to_text_res = transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY)

else:
    print("Recording failed. Please check your microphone permissions in Windows settings.")