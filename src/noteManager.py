import datetime
import pandas as pd

class NoteManager:
    """Handles storing and listing notes."""
    def __init__(self, voice):
        self.voice = voice
        self.notes = self.load_notes()


    def add_note(self, content):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_note = pd.DataFrame([{"timestamp": timestamp, "content": content}])
        self.notes = pd.concat([self.notes, new_note], ignore_index=True)
        self.voice.speak(f"📝 Imperial log recorded: {content} at {timestamp}")

    def list_notes(self):
        if self.notes.empty:
            self.voice.speak("No imperial log found.")
            return
        # Pretty print
        for _, row in self.notes.iterrows():
            #try:
            #    ts_str = row["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
            #    print(f"{ts_str}: {row['content']}")
            #except Exception as e:
            self.voice.speak(f"{row["timestamp"]}: {row['content']}" )

    def get_notes_df(self):
        """Return the DataFrame directly for analysis."""
        return self.notes.copy()
    
    def load_notes(self, filePath='data/notes_historic.csv'):
        try:
            notes_df = pd.read_csv(filePath) 
            notes_df["timestamp"] = pd.to_datetime(notes_df["timestamp"])
            return notes_df  
        except Exception as e:
            self.voice.speak("Imperial log transmission found.")
            return  pd.DataFrame(columns=["timestamp", "content"])
            

