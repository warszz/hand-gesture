import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 155)

voices = engine.getProperty("voices")

engine.setProperty("voice", voices[1].id)


kalimat = {
    "hello all": "bagus.wav",
    "my name is hasniya tsakisani ashofi": "nama.wav",
    "i'm from Karawang": "karawang.wav",
    "i am an informatic engineering student": "mahasiswa.wav",
    "see u": "salam.wav"
}

for teks, file in kalimat.items():
    print(f"Merekam: {teks} -> {file}")
    engine.save_to_file(teks, file)

engine.runAndWait()
print("✅ Semua audio sudah disimpan")
