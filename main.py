from src.assistant import Assistant

def main():
    bot = Assistant(name="Reditus")
    bot.run()  # or bot.listen() if you prefer a one-shot mode

if __name__ == "__main__":
    main()

