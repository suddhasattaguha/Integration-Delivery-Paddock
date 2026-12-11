# Integration Delivery Paddock

Where does control sit when integration delivery goes agentic?

**Integration Delivery Paddock** is the ecosystem: where people and tools work together to take integrations from idea to design, delivery and operations.
**Pitflow** is the concept it runs on. Delivery happens in loops (flow → pit → flow): the machine runs fast, and it stops only where a named person must decide.

> Control is designed in from the start, not reviewed in at the end.

Status: **concept**. Nothing here is a product yet.

## What's here
| Path | What |
|---|---|
| `index.html` + `media/` | One-page site with the awareness film (GitHub Pages) |
| `concept/` | Concept documents 01–06: control thesis, deterministic delivery, brief, journey, story handover, problem statement |
| `source/` | Scripts that render the films (Python, cairo, ffmpeg) |

## GitHub Pages
Settings → Pages → Deploy from branch → `main` / `(root)`.

## Rebuilding a film
```bash
pip install cairocffi numpy scipy soundfile kokoro-onnx
cd source/race-team-story && python film.py render && python audio.py
```
The awareness-film voice-over uses the Kokoro model files (`kokoro-v1.0.int8.onnx`, `voices-v1.0.bin`) from the kokoro-onnx GitHub releases. They are not included here. Paths in the scripts point to the original workspace, so adjust them before running.
