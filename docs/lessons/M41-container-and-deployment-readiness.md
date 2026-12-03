# M41 — Container and zero-cost deployment readiness

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M40.

### Before implementation

**Concepts**
- Docker for reproducibility (not hosting): images, layers, non-root users, no secrets in images.
- Free hosting evidence: Streamlit Community Cloud versus Hugging Face Spaces (ZeroGPU); what's verified and what isn't.
- Why live public deployment is blocked until the account-billing questions are verified; demo-first deployment.
- Failing closed in public: daily live budget, kill switch, labelled demo.

**Python**
- **Reading configuration from the environment** inside containers.
- **A health check function** and a simple `python -m` entry point.

### During implementation

- Work through the verification checklist in `docs/ARCHITECTURE.md` §7.

## Implementation task

Write a Dockerfile that runs the app in demo mode as a non-root user, and a deployment checklist from `docs/ARCHITECTURE.md` §7. Any real deployment needs `APPROVE DEPLOYMENT` and the verifications completed; none is part of this milestone by default.

## Acceptance criteria

- [ ] The image builds and runs demo mode locally.
- [ ] The image contains no secrets (checked).
- [ ] The deployment checklist is complete, with open items marked BLOCKED.
- [ ] No public deployment happens without approval.

## Learning resources

- [Docker — get started](https://docs.docker.com/get-started/)
- [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud)
- [Hugging Face Spaces — overview](https://huggingface.co/docs/hub/spaces-overview)
- [Hugging Face — ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu)
- [IBM Cloud account types](https://cloud.ibm.com/docs/account?topic=account-accounts-types)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
