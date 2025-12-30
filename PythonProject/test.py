import win32com.client

speaker = win32com.client.Dispatch("SAPI.SpVoice")
voices = speaker.GetVoices()

# Select female voice (Zira)
speaker.Voice = voices.Item(1)

# Names
names = ["Harish", "Sanjiv", "Patil", "Rohit", "Aditi"]

for name in names:
    text = f"Shout out to {name}!"
    print(text)
    speaker.Speak(text)
