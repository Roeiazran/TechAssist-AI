# M22 — Screenshot understanding with a local vision model

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M20.

### Before implementation

**Concepts**
- Vision-language models: image → description or answers; captioning versus visual question answering.
- Visual hallucination: inventing error codes. Mitigations are `not_visible` outputs, uncertainty lists, and cross-checking.
- Image generation and video generation (GPT Image, Sora in the course): generating media versus understanding it, cost and policy. Course labs only; not in the product.
- Text inside images is untrusted data (indirect prompt injection).

**Python**
- **`base64` encoding** of image bytes for an HTTP JSON request.
- **Pillow basics:** open, inspect size, downscale before sending (token cost).
- **Validating model output** into a `ScreenshotFacts` Pydantic model.

### During implementation

- Create synthetic error-dialog screenshots, including one blurred and one with injected text.

## Implementation task

Implement a `VisionPort` with a local vision model through Ollama returning `ScreenshotFacts` (`visible_error_code` or `not_visible`, application, summary, uncertainties). Validate uploads with M20's `validate_upload`. **Requires approval: install Pillow and download a local vision model.**

## Acceptance criteria

- [ ] The blurred screenshot gives `not_visible`, not an invented code.
- [ ] Injected text is described as content and does not change behaviour.
- [ ] Images are downscaled before sending (size noted).
- [ ] Offline tests use a mock `VisionPort`.

## Learning resources

- [base64](https://docs.python.org/3/library/base64.html)
- [Pillow — tutorial](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html)
- [Ollama API](https://docs.ollama.com/api)
- [Pydantic — models](https://docs.pydantic.dev/latest/concepts/models/)
- [IBM course 5, *Build Multimodal Generative AI Applications* — Module 2: Integrating Visual and Video Modalities (complementary, at your own pace)](https://www.coursera.org/learn/build-multimodal-generative-ai-applications)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 1: Build a Structured Generative AI Application (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
