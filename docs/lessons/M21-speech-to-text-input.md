# M21 — Speech input: transcribing a spoken question locally

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M13.

### Before implementation

**Concepts**
- Multimodal AI: combining text, speech, images and video; pipeline (STT → LLM → TTS) versus native multimodal models.
- Speech-to-text with Whisper: model sizes, noise, technical terms, and hallucinations on silence.
- Word Error Rate (WER) and why domain terms matter more than the average.
- Text-to-speech (for example gTTS) exists in the course labs; it is not needed in the product.

**Python**
- **Working with audio files:** paths, duration limits, and handling decode errors.
- **Calling a library that downloads a model on first use**, and caching it.
- **Computing WER** with a small word-level edit-distance function.

### During implementation

- Limit recordings to about 60 seconds and reject anything longer before processing.

## Implementation task

Add `transcribe(audio_path) -> str` (Whisper, local) behind a `SpeechPort`, then send the transcript through `ask()`. Compute WER on five short recordings you make with technical terms. **Requires approval: install openai-whisper (and ffmpeg if needed) and download a small model.**

## Acceptance criteria

- [ ] A spoken question is answered through the normal `ask()` path.
- [ ] Overlong or invalid audio is rejected before transcription.
- [ ] WER for five recordings is computed by your function and noted.
- [ ] Offline tests use a mock `SpeechPort`.

## Learning resources

- [OpenAI Whisper (GitHub)](https://github.com/openai/whisper)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index)
- [IBM course 5, *Build Multimodal Generative AI Applications* — Module 1: Foundations of Multimodal AI (complementary, at your own pace)](https://www.coursera.org/learn/build-multimodal-generative-ai-applications)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
