import datetime
from src.commands import Command
from src.noteManager import NoteManager
from src.servoVocals import ServoSkullVoice

import random

import re


class Assistant:
    """Main assistant class that manages commands and user interaction."""
    def __init__(self, name="Reditus"):
        self.name = name.lower()
        self.voice = ServoSkullVoice(name = self.name)

        self.note_manager = NoteManager(voice = self.voice)
        self.commands = {}        
        self.register_default_commands()
    

    def register_default_commands(self):
        """Register core commands."""
        self.add_command("note", "Take a note", self.take_note)
        self.add_command("list", "List all notes", self.list_notes)
        self.add_command("time", "Tell current time", self.tell_time)

    def add_command(self, name, description, handler):
        self.commands[name] = Command(name, description, handler)

    def listen(self, prompt="Adeptus: "):
        """Simulates listening for input."""
        return input(prompt).lower().strip()

    def find_command(self, text):
        """Return the best matching command using substring matching."""
        for cmd_name, cmd_obj in self.commands.items():
            if cmd_name in text:
                return cmd_name
        return None
    
    # def parse_command(self, text):
    #     """Check if the assistant is invoked and extract the command."""
    #     if not text.startswith(self.name):
    #         return None, None
    #     parts = text.split(" ", 2)
    #     if len(parts) < 2:
    #         return None, None
    #     command = parts[1]
    #     argument = parts[2] if len(parts) > 2 else None
    #     return command, argument

    def execute_command(self, command, argument=None):
        """Execute a known command."""
        if command in self.commands:
            self.commands[command].execute(argument)
        else:
            self.voice.speak(f"❓ Unknown command: {command}")

    # --- Command Handlers ---
    def take_note(self, content):
        if content:
            self.note_manager.add_note(content)
        else:
            self.voice.speak(f"⚠️ Imperial log, recording.")
            self.note_manager.add_note( self.listen() )
            

    def list_notes(self, _=None):
        self.note_manager.list_notes()
        
    # Optional: export notes to CSV or DataFrame
    def export_notes(self, filePath='data/notes_historic.csv'):
        df = self.note_manager.get_notes_df()
        if filePath:
            self.voice.speak(f"💾 Transmitting imperial log.")
            df.to_csv(filePath, index=False)
        return df

    def tell_time(self, _=None):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        self.voice.speak(f"🕒 The current time is {now}.")

    def run(self):
        """Main loop."""
        """Main loop with Servo Skull Omnissiah-style greetings."""

        self.voice.greet()

        while True:
            text = self.listen()
            if text in ["exit", "quit"]:
                self.voice.speak("💀 *Vox fades* Omnissiah preserve you, Magos. Powering down...")
                break
        
            if self.name in text:
                
                self.voice.speak('Ave Mechanicus! ')                
                self.voice.speak(f"🟢 {self.name.lower()} acknowledges invocation. Awaiting your decree, magus...")

                if 'list' in text :
                    self.execute_command('list', None)
                    continue
                
                parts = text.split("note", 1)
                if 'note' in text and len(parts) > 1:
                    #parts = text.split("note", 2)
                    # print(parts[0])
                    # print(parts[1])
                    # print(parts[2])                    
                    command = parts[0]
                    argument = parts[1].strip() 
                    self.execute_command('note', argument)
                    continue
                
                # Step 2: Listen for command after wake
                command_text = self.listen(prompt="Command: ")
                command_name = self.find_command(command_text)
                
                # Step 3: Extract argument if any
                #argument = command_text.replace(command_name, "").strip() if command_name else None
                argument = re.sub(r'^.*?'+command_name, '', command_text) if command_name else None
                #print(command_name, argument)
                
                # Step 4: Execute
                if command_name:
                    self.execute_command(command_name, argument.strip())
                else:
                    self.voice.speak(f"❓ *Static bursts* Command not recognized, Magos. Recalibrating vox receiver...")
            else:
                self.voice.speak(f"(Background vox chatter: '{text}') — awaiting the sacred name '{self.name}'.")

        #     command, argument = self.parse_command(text)
        #     if command:
        #         self.execute_command(command, argument)
        #     else:
        #         print(f"(Ignored: '{text}') - say '{self.name}' to activate me.")
        
        self.export_notes()

