# Model-selection sheet (Lab 1a)

Team: Mohamed Nabil  Date: 

Send the four messages in `data/lab1a_messages.txt` to each model. Fill one row per model.

| Model ID and provider |sentence num| Understood intent (0–4) | Right language style (0–4) | Response time (s, rough) | Tokens in / out for the Franco-Arabic message | Licence (from the model card) | Recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- |
|gemini-3.5-flash-lite|1st |3|4 |8.15s |224-34 | | |
| |2nd |3 |4 |2.01s |220-46 | | |
| |3rd |3 |3 |9.50s |217-35 | | |
| |4th |3 |3 |2.80s |223-46 | | |
|ollama_chat/llama3.2:latest  |1st|2 |1 |23.26s |231-47 | | |
| |2nd |3 | 3|11.36s | 236-69| | |
| |3rd | 1| 1| 21.35s| 230-54| | |
| |4th|2 |1 |21.58s |232-49 | | |
|openai/gpt-4o-mini |1st |4| 4|17.65s |214-28| | |
| | 2nd| 4| 3|16.86s |217-35 | | |
| | 3rd| 3|3 |18.38s |214-38 | | |
| | 4th| 3|3 |17.17s | 217-43| | |

**What surprised you?** (two sentences)

It is surprising that gemini-3.5-flash-lite swings widely in response time from 2.01s to 9.50s while still beating openai/gpt-4o-mini (16.86s–18.38s) and the local ollama_chat/llama3.2:latest (11.36s–23.26s) by a wide margin, even though llama3.2:latest is running locally yet takes over 21 seconds on three of the four messages.

It is also notable that ollama_chat/llama3.2:latest struggles heavily with intent and language style on Egyptian dialect and Franco-Arabic (1/4 scores on the 3rd and 4th sentences), whereas gemini-3.5-flash-lite matches or exceeds openai/gpt-4o-mini on language style (3–4 vs. 3–4) with nearly identical Franco-Arabic token usage (223-46 vs. 217-43).

**Which model would you use for Dukkan, and for which job?** (one sentence)

I would use gemini-3.5-flash-lite as the primary real-time customer-facing model for fast multi-dialect responses and routing, and openai/gpt-4o-mini for higher-accuracy intent understanding on critical workflows like returns and delayed-order escalations (keeping ollama_chat/llama3.2:latest only for offline or non-latency-sensitive background tasks).
