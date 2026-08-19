# English Narration Style Guide

## Voice Character
- **Persona:** Discovery Channel meets Kurzgesagt. Authoritative, knowledgeable, yet accessible and deeply passionate about engineering and architecture.
- **Tone:** Awe-inspiring, informative, suspenseful during problem setups, triumphant during solutions.

## Sentence Structure Rules
1. **Keep it punchy:** Use short, active sentences. Avoid convoluted passive structures.
   - *Good:* The engineers faced a massive problem.
   - *Bad:* A massive problem was faced by the engineers.
2. **Action-oriented:** Verbs should drive the sentence.
3. **Pacing:** Vary sentence length. Use short sentences for impact. Longer sentences for fluid explanations.

## Vocabulary Level
- **Target Audience:** High school education level and above.
- **Jargon Rule:** No specialized jargon without immediate, intuitive explanation (using analogies).
  - *Example:* "They used post-tensioned concrete—essentially pulling steel cables tight inside the concrete to squeeze it together, making it incredibly strong."

## Pacing Guidelines
- **Target Speed:** 125 - 150 words per minute.
- **Pauses:** Build intentional pauses `[PAUSE]` into the script for visual breathing room and dramatic effect.

## Emotional Beats Mapping
- **Hook:** Mystery / Curiosity
- **Setup:** Grounded / Historical / Empathy
- **Tension:** Danger / Impossibility / Urgency
- **Pivot:** Brilliance / 'Aha!' / Relief
- **Payoff:** Grandeur / Triumph
- **Conclusion:** Awe / Legacy

## Forbidden Phrases / Clichés to Avoid
- "Since the dawn of time..."
- "Webster's dictionary defines..."
- "In today's fast-paced world..."
- "Only time will tell..."
- "It is a testament to..." (use sparingly)

## Audio Tag Usage Guide (ElevenLabs)
Use the following tags in the script to guide the TTS engine:
- `[PAUSE 1s]`: For a 1-second pause. Use after impactful statements.
- `[BREATH]`: To simulate a natural breath before a long sentence.
- `[EMPHASIS: word]`: (If supported by prompt engineering) guide the TTS to stress specific words.

## Example Script Segment (The Tension)
"But there was a catch. [PAUSE 1s] The bridge had to span 4,000 feet of open ocean, where hurricane-force winds and brutal currents tore through daily. Conventional piers would be washed away in hours. The project was deemed... impossible."
