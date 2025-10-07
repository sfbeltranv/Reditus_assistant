from src.assistant.core import Assistant

def test_take_note():
    bot = Assistant()
    bot.take_note("Test note")
    assert "Test note" in bot.notes