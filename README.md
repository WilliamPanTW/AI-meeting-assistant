# AI-meeting-assistant



AI meeting assistant that transcribes and interprets English meetings in real time, so project manager, engineers, and managers can follow decisions without the friction of language barriers or missed context.

## 

## The problem

Cross-border teams lose time and make slower decisions when meetings happen in a second language. Real-time speech is hard to follow, engineering jargon gets misheard, and important decisions slip through. CheeseMind removes that gap by transcribing, summarizing, and explaining meetings as they happen.

## 

## What it does

* Transcribes English meetings live using Whisper.
* Understands project-management flow (EVT, HVT, task assignment) and recognizes domain terms like PCB design and module testing, so summaries read like they were written by someone who was in the room.
* Generates running summaries and context on the fly, so participants can catch up mid-meeting instead of scrubbing back through audio.
* Answers questions about the meeting through a RAG-backed knowledge base that remembers past topics, decisions, and tasks.
* Sends summaries out over email when the meeting ends.

## Who it's for

Project engineers, R\&D staff, and managers at multinational companies — anyone who regularly meets with overseas colleagues or clients.

## How it works

The pipeline runs voice through local processing first, then reasons over it and reaches out to cloud services only where it makes sense.

* **Voice detection + Whisper** — captures the audio stream and produces the transcript.
* **Local LLM** — does the parsing, summarization, and question answering on-device, so recordings and transcripts never leave the machine.
* **Agent layer (Google ADK)** — you write a tool, and the agent decides when to call it. This keeps integration cost and complexity low as new capabilities are added.
* **RAG / vector retrieval** — meeting history is embedded and stored so the system can search across past meetings and keep accumulating knowledge.
* **Google Cloud (Vertex AI, GCS, IAM)** — enterprise-grade storage, identity, and encryption for anything that does go to the cloud.

## Why the design matters

* **Hybrid AI, data stays local.** Sensitive audio and transcripts are handled by the local LLM. Confidential information doesn't leave the device, which is the whole point for enterprise use.
* **Tools as a service.** Google ADK auto-dispatches to whichever tool fits the request, so adding features is mostly a matter of writing new tools.
* **Knowledge that compounds.** RAG history turns every meeting into searchable, reusable context — decisions and tasks are remembered, not lost.
* **Enterprise security.** GCS, IAM, encryption, authentication, and access control are built in.

## Reported benefits

* Up to **97% time saved** versus handling meeting notes manually.
* Higher productivity and lower cost than manual note-taking.
* Strong data privacy, and a growing organizational knowledge base.

In the team's own scoring against a manual baseline, CheeseMind led on cost-efficiency, productivity, speed, and data privacy, and traded slightly on raw transcription accuracy.



