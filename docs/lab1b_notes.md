
# Lab 1b notes

One line per change you made to the prompt or settings, and the score after it.

| Run | What I changed | Passed (out of 12) |
| --- | --- | --- |
| 1 | Baseline: Initial test run with the original prompt and temperature 0.7. | 8/12 |
| 2 | Added detailed definitions for all intent labels, language styles, order ID extraction, and urgency levels. Added three few-shot examples covering Franco-Arabic, Egyptian Arabic, and a message without an order ID. Reduced temperature from 0.7 to 0.0. | 9/12 |
| 3 | Clarified language classification rules to distinguish formal Arabic, Egyptian dialect, Franco-Arabic, and mixed language. Added language-specific examples and refined urgency rules for damaged products. | 10/12 |
| 4 | Added targeted language classification rules and two few-shot examples for Egyptian colloquial Arabic and mixed English-Franco messages. | 11/12 |
| 5 | Added rules for short Egyptian colloquial questions to improve language classification. M26 improved, but M34 regressed and M08 urgency became incorrect. | 11/12 |
