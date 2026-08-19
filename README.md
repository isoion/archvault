# ArchVault

**AI Architecture Documentary Factory**

ArchVault is an automated, AI-driven content production pipeline that researches, writes, fact-checks, and generates documentary-style videos about architecture and engineering marvels. It leverages specialized AI agents to produce high-quality, engaging content structured after the "신비한 건축사전" format, adapted for international audiences (English and Spanish).

## Architecture

```text
User Input / Topic Planner
       │
       ▼
┌─────────────────────────────────┐
│     Agent Orchestrator          │
├─────────────────────────────────┤
│                                 │
│ 1. Research Agent               │
│ 2. Script Writer Agent          │
│ 3. Fact Checker Agent           │
│ 4. Video Prompt Designer Agent  │
│                                 │
└─────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│    Media Generation Pipeline    │
├─────────────────────────────────┤
│                                 │
│ - ElevenLabs TTS (Voiceover)    │
│ - Image/Video Gen (Kling/Veo)   │
│ - BGM / SFX Assembly            │
│                                 │
└─────────────────────────────────┘
       │
       ▼
  Final Video Export
```

## Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+ (npm)
- Docker & Docker Compose
- API Keys (OpenAI, Anthropic, ElevenLabs, Video AI provider)

### Local Setup

1. **Clone & Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your real API keys
   ```

2. **Backend (Python)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Dashboard (React/Vite)**
   ```bash
   cd dashboard
   npm install
   ```

### Docker Setup
To run everything via Docker:
```bash
docker-compose up --build
```

## Environment Variables
See `.env.example` for a complete list of required environment variables.

## How to Run

**1. Run the Backend API only**
```bash
uvicorn api.main:app --reload --port 8000
```

**2. Run the Dashboard only**
```bash
cd dashboard
npm run dev
```

**3. Run the Full Pipeline**
```bash
docker-compose up
```

## Agent Descriptions
- **Topic Planner:** Selects compelling topics based on regional relevance, viral potential, and complexity.
- **Research Agent:** Gathers deep technical, historical, and cultural information about the subject.
- **Script Writer Agent:** Structures the research into an engaging narrative following the ArchVault documentary format (Hook, Setup, Tension, Pivot, Payoff, Conclusion).
- **Fact Checker Agent:** Verifies claims made in the script against research and external knowledge to ensure accuracy.
- **Video Prompt Designer Agent:** Translates script visual directions into optimal prompts for AI video generators (e.g., Veo 3.1, Kling 3.0).

## Contributing Guide
1. Create a feature branch (`git checkout -b feature/my-feature`)
2. Commit your changes following conventional commits (`git commit -m 'feat: added new agent'`)
3. Write/update tests in the `tests/` directory
4. Ensure all tests pass (`pytest`)
5. Open a Pull Request
