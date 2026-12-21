# Virtual Interviewing Assistant

A voice-based interview coach built at Brébeuf Hacks. It asks an interview question out loud, records your spoken answer, and gives feedback on it, also out loud.

## How it works

1. A question is picked at random from a bank of 14 behavioural questions.
2. OpenAI text to speech (`tts-1`) reads the question.
3. The microphone records your answer. Each question has a time limit of 8, 10, 15 or 20 seconds based on its difficulty.
4. Whisper (`whisper-1`) transcribes the recording.
5. GPT-3.5 Turbo reviews the answer in an interview context.
6. The feedback is printed and read back to you.

## Files

| File | What it does |
|---|---|
| `AI_test.py` | The interview loop described above |
| `AI_model.py` | Earlier prototype: live Whisper transcription, ElevenLabs voice, MongoDB storage and a Keras text classifier |
| `draft.py` | Text to speech test |

## Run it

```bash
brew install portaudio          # macOS, needed by PyAudio
pip install openai pyaudio numpy scipy playsound SpeechRecognition
export OPENAI_API_KEY=your_key_here
python AI_test.py
```

## Team

Louis Zhang, Daniel Tang, Audrey Liu Bai and Yufei Dong.
