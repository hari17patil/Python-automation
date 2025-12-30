import win32com.client

# Create SAPI voice object
speaker = win32com.client.Dispatch("SAPI.SpVoice")
voices = speaker.GetVoices()

# Get list of available voices
voices = speaker.GetVoices()
print(voices[0])
print(voices[1])
# Example: Choose 1 for female voice (Zira)

speaker.Voice = voices.Item(1)

# List of names
names = ["Harish", "Sanjiv", "Patil", "Rohit", "Aditi"]

# Voice shoutout
for name in names:
    text = f"Shout out to {name}!"
    print(text)
    speaker.Speak(text)