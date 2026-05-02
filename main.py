import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
from deep_translator import GoogleTranslator


duration = 5
sample_rate = 44100

recognizer = sr.Recognizer()

translations_cache = {}

def get_translation(word):
    if word in translations_cache:
        return translations_cache[word]

    translated = GoogleTranslator(source='ru', target='en').translate(word)
    translations_cache[word] = translated.lower()
    return translated.lower()


words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "воображение", "произношение"]
}

lives = 3
score = 0

print("🎮 WORD GAME START")
print("🟢 EASY → 🟡 MEDIUM → 🔴 HARD")
def listen_voice():
    print("🎤 Говори ответ...")

    recording = sd.rec(
        int(sample_rate * duration),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
    )
    sd.wait()

    wav.write('result.wav', sample_rate, recording)

    with sr.AudioFile('result.wav') as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language='en-EN')
        print(" Ты сказал:", text)
        return text.lower()
    except:
        print("❌ Не понял")
        return ""

def play_level(level_name, words, count):
    global lives, score

    print(f"\n=== {level_name.upper()} LEVEL ===")

    random.shuffle(words)

    for i in range(min(count, len(words))):
        if lives <= 0:
            break

        ru_word = words[i]
        en_word = get_translation(ru_word)

        print(f"👉 Переведи: {ru_word}")

        recognized = listen_voice()

        recognized = recognized.lower()

        if en_word in recognized:
            print("✅ Правильно!")
            score += 10
        else:
            print(f"❌ Неправильно! Ответ: {en_word}")
            lives -= 1

        print(f"⭐ Очки: {score} | ❤️ Жизни: {lives}")


play_level("easy", words_by_level["easy"], 3)
play_level("medium", words_by_level["medium"], 3)
play_level("hard", words_by_level["hard"], 4)


print("\n💀 GAME OVER ")
print(f"🏆 Итоговый счёт: {score}")

if lives > 0:
    print("🎉 Ты прошёл игру!")
else:
    print("Попробуй ещё раз!")

print("Спасибо за игру!❤️")