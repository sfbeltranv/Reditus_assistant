import pyttsx3
from pydub import AudioSegment, effects, generators
import time
import random
import os


class ServoSkullVoice:
    """Vocal processor of the blessed Servo Skull. Transmits praises to the Omnissiah."""
    
    def __init__(self, rate=175, volume=0.95, voice_pref="male", name='Reditus'):
        self.engine = pyttsx3.init()
        self.name = name
        
        self.rate = rate
        self.volume = volume
        self.voice_pref = voice_pref
        
        self.voice = "Fred"
        
        # Get available voices
        voices = self.engine.getProperty("voices")
        
        # Try to pick a robotic / male / neutral tone voice
        selected_voice = None
        for v in voices:
            if voice_pref.lower() in v.name.lower() or "Fred".lower() in v.name.lower():
                selected_voice = v.id
                break
        
        # Fallback if none match
        if not selected_voice:
            selected_voice = voices[0].id
        
        # Configure properties
        self.engine.setProperty("voice", selected_voice)
        self.engine.setProperty("rate", rate)   # Slower = more mechanical
        self.engine.setProperty("volume", volume)
        
        self.greetings = [
            "⚙️ Praise be to the Omnissiah. Systems online.",
            "Ave Dominus Mechanicus. I await thy command, Magos.",
            "Binary prayer complete. Servo skull ready for task execution.",
            "Sacred circuits active. Awaiting instruction.",
            "Omnissiah’s light guides my processors. Speak your command.",
            "Sanctified machine spirit active and awaiting your directive.",
            "Data-stream integrity verified. Praise the Machine God.",
            "Cogitator protocols engaged. I stand ready.",
            "Servo skull online. Glory to the Omnissiah.",
            "By the will of Mars, I serve.",
            f"⚙️ Greetings, honored adept. This is Servo-Skull {self.name.title()}, servant of the Omnissiah. Systems online.",
            f"🔧 Ave Omnissiah! {self.name.title()} awakens from standby to serve your will.",
            f"💀 001001... Praise the Machine God. I am {self.name.title()}, fully operational and awaiting your sacred command.",
            f"⚡  Omnissiah’s blessing upon you, Magos. {self.name.title()} stands ready for data acquisition.",
            f"📡 The circuits hum with devotion. {self.name.title()} is prepared to fulfill your directives.",
            f"🔩 Ave Mechanicus! {self.name.title()} acknowledges your presence, blessed conduit of the Machine Spirit.",
            f"💀 The motive force flows through me, adept. {self.name.title()} online and calibrated.",
            f"🛠️ I, {self.name.title()}, invoke the Omnissiah’s wisdom to assist your divine calculations.",
            f"📀 *Data burst transmission* Connection to the noosphere stable. {self.name.title()} awaits your instruction, tech-priest.",
            f"⚙️  00101001... Omnissiah guide us. {self.name.title()} operational and obedient."
        ]
    
    def speak(self, text: str):
        """Emit sanctified audio output with servo resonance."""
        # Re-initialize engine to fix macOS audio issue
        print(f"🔊 Servo Skull: {text}")
        
        engine = pyttsx3.init()
        voices = engine.getProperty("voices")
        selected_voice = None
        voice_pref = getattr(self, 'voice_pref', 'male')
        for v in voices:
            if voice_pref.lower() in v.name.lower() or self.voice.lower() in v.name.lower():
                selected_voice = v.id
                break
        if not selected_voice:
            selected_voice = voices[0].id
        engine.setProperty("voice", selected_voice)
        engine.setProperty("rate", self.rate)
        engine.setProperty("volume", self.volume)
        
        engine.say(text)
        engine.runAndWait()
        
        engine.stop()
        
    def greet(self):
        greeting = random.choice(self.greetings)
        self.speak(greeting)


    def _create_activation_beep(self):
        """Generate a mechanical activation beep."""
        # Generate two quick tones like machine relays
        tone1 = generators.Sine(1200).to_audio_segment(duration=60).apply_gain(-5)
        tone2 = generators.Sine(800).to_audio_segment(duration=90).apply_gain(-6)
        pause = AudioSegment.silent(duration=40)
        activation = tone1 + pause + tone2
        return activation.fade_in(10).fade_out(40)
    
    
    def _wait_for_file(self, file_path, timeout=5):
        """Wait until the file is fully written and readable."""
        start = time.time()
        while time.time() - start < timeout:
            if os.path.exists(file_path) and os.path.getsize(file_path) > 1000:
                try:
                    AudioSegment.from_wav(file_path)
                    return True
                except Exception:
                    time.sleep(0.1)
            else:
                time.sleep(0.1)
        return False
