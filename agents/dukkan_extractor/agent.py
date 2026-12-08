"""Lab 1b: turn messy customer messages into clean, validated JSON.

The agent reads one message in any of four language styles and fills the
MessageIntent schema. run_extraction.py scores it on 12 labelled test messages.

Your tasks (see the Lab 1b guide):
1. Write INSTRUCTION: what the agent does, one line per label, "return only JSON".
2. Add three few-shot examples: one Franco-Arabic, one Egyptian dialect, one with
   no order ID. Do NOT copy messages from data/lab1b_test.jsonl.
3. Run: python run_extraction.py   Improve, and record each change in docs/lab1b_notes.md.
"""
from typing import Literal

from google.adk import Agent
from google.genai import types
from pydantic import BaseModel, Field

from dukkan.config import get_model

Intent = Literal["order_status", "return_request", "delivery_delay", "complaint", "other"]
Lang = Literal["english", "arabic", "egyptian", "franco", "mixed"]


class MessageIntent(BaseModel):
    intent: Intent = Field(description="What the customer wants.")
    language: Lang = Field(description="The language style the customer wrote in.")
    order_id: str | None = Field(description="Order ID in the form DK-12345, or null if none is given.")
    urgency: Literal["low", "normal", "high"] = Field(description="How urgent the request is.")


# TODO: write the instruction. Define every label in one line.

INSTRUCTION = """
You classify customer messages for Dukkan, an Egyptian online store.

Identify the following fields:


INTENT:
- order_status: The customer asks where an order is, whether it has shipped, or requests an update about its current status.
- return_request: The customer explicitly wants to return, exchange, or get a refund for a product.
- delivery_delay: The customer states that an expected delivery is late, overdue, or has not arrived within the promised timeframe.
- complaint: The customer expresses dissatisfaction about a product, service, or experience without a more specific return or delivery-delay request.
- other: Any request that does not fit the previous categories.

IMPORTANT:
- Asking for an order update is order_status.
- Reporting that an order is late or overdue is delivery_delay, even if the customer asks where it is.
- Focus on the main problem the customer is reporting, not just individual keywords.


LANGUAGE:
- english: The message is written entirely or predominantly in English.
- arabic: The message uses Modern Standard Arabic or formal Arabic vocabulary and grammar.
- egyptian: The message uses Egyptian colloquial Arabic, including informal expressions, sentence structures, and everyday Egyptian vocabulary.
  Examples: "اتخصم مني الفلوس مرتين", "الأوردر فين؟", "محدش بيرد".
- franco: Arabic is written using Latin letters and numbers.
  Examples: "3ayez", "fein", "bta3y", "msh 3agbny".
- mixed: The message substantially combines English with Arabic or Franco-Arabic in the same message.
  Examples: English sentences combined with Arabic script, or English words and sentences combined with Franco-Arabic expressions.
- Classify based on the actual language style and writing system, not merely the presence of English loanwords.
- Egyptian colloquial vocabulary written in Arabic script must be classified as egyptian.
- A message containing both English and Franco-Arabic expressions must be classified as mixed, not franco.
- A message containing both English and Arabic script must be classified as mixed.
- Do not classify a message as arabic simply because it contains Arabic script.

ORDER_ID:
- Extract the order ID if present, following the format DK-12345.
- Return null if no order ID is provided.
- Never invent or guess an order ID.


URGENCY:
- low: General questions, informational requests, or non-urgent inquiries.
- normal: Routine order inquiries, return requests, and regular complaints.
- high: Significantly delayed orders, serious complaints, damaged products, or situations requiring immediate attention.
- Consider the severity and language of the customer's message, not just the intent category.
- high: Significantly delayed deliveries, damaged products, serious payment problems, or issues requiring urgent resolution.
- A customer reporting a damaged product and requesting a replacement or refund should generally be classified as high urgency.


FEW-SHOT EXAMPLES:

Example 1 - Franco:
Message: "law sama7t 3ayez a3raf el shipment wasal fein?"
Expected JSON:
{
    "intent": "order_status",
    "language": "franco",
    "order_id": null,
    "urgency": "normal"
}

Example 2 - Egyptian:
Message: "هو الطلب لسه موصلش؟ بقالي يومين مستني"
Expected JSON:
{
    "intent": "delivery_delay",
    "language": "egyptian",
    "order_id": null,
    "urgency": "normal"
}

Example 3 - Arabic without order ID:
Message: "أرغب في استبدال السلعة بسبب اختلاف المقاس."
Expected JSON:
{
    "intent": "return_request",
    "language": "arabic",
    "order_id": null,
    "urgency": "normal"
}


Example 4 - Egyptian dialect:
Message: "اتخصم مني المبلغ مرتين ومحتاج حد يحل المشكلة"
Expected JSON:
{
    "intent": "complaint",
    "language": "egyptian",
    "order_id": null,
    "urgency": "high"
}

Example 5 - Mixed language:
Message: "I need a refund because el product msh zay el description"
Expected JSON:
{
    "intent": "return_request",
    "language": "mixed",
    "order_id": null,
    "urgency": "normal"
}


Return only valid JSON matching the MessageIntent schema.
Do not include explanations, markdown, or additional text.
"""


root_agent = Agent(
    name="dukkan_extractor",
    model=get_model(),
    description="Extracts intent, language, order ID and urgency from a customer message.",
    instruction=INSTRUCTION,
    output_schema=MessageIntent,
    # TODO: try different temperatures. Extraction works best near 0.
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
)
