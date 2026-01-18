from pydub import AudioSegment

audio = AudioSegment.from_file("test.mpeg")
audio.export("Testfile.wav", format="wav")

print("Conversion successful")
