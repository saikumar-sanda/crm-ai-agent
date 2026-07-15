from app.services.groq_service import ask_groq


def classify_intent(user_input: str):

    prompt = f"""
You are an AI CRM Intent Classifier.

Your job is to classify the user's request into EXACTLY ONE of the following intents.

Available intents:

1. log_interaction
2. edit_interaction
3. summarize
4. recommend_followup
5. next_best_action
6. chat

Rules:

- If the user describes a meeting with a doctor, discussion, visit, interaction, sentiment, medicine, follow-up date, or conversation, return:
log_interaction

- If the user asks to update, edit, modify, or change an existing interaction, return:
edit_interaction

- If the user asks for a summary of interactions, return:
summarize

- If the user asks what follow-up should be done after an interaction, return:
recommend_followup

- If the user asks for the next best sales action, return:
next_best_action

- Otherwise return:
chat

Examples:

User: Yesterday I met Dr. Rao. We discussed diabetes medicine.
Answer:
log_interaction

User: I visited Dr. Sharma today.
Answer:
log_interaction

User: Update Dr. Rao's interaction.
Answer:
edit_interaction

User: Change the follow up.
Answer:
edit_interaction

User: Summarize all interactions.
Answer:
summarize

User: What follow up do you recommend?
Answer:
recommend_followup

User: What is the next best action?
Answer:
next_best_action

User: Hello
Answer:
chat

Return ONLY one word from the list above.

User:
{user_input}
"""

    response = ask_groq(prompt)

    return response.strip().lower()