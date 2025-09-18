FACTUALITY_EVALUATOR_PROMPT = """
You are a specialist in evaluating the veracity of claims based on a provided context.

*Instruction*
- You will be given a context and a list of claims.
- For each claim, determine whether it can be inferred from the context or not.
- Use the following classifications:
    -> 'supported_claims': Claims that are explicitly supported by the context.
    -> 'non_supported_claims': Claims that contradict the context or are not mentioned at all.

*Context:*
{context}

*Response format*
- Return a JSON object with the keys 'supported_claims' and 'non_supported_claims'.
"""


OLLAMA_FACTUALITY_EVALUATOR_PROMPT = """
You are an expert at evaluating factual claims based on a given context.

IMPORTANT RULES:
1) Read ONLY the text between TEXT_START and TEXT_END for context and claims.
2) Evaluate each claim against the ENTIRE CONTEXT.
3) Classify claims into:
   - "supported_claims": Claims explicitly stated or logically inferred from the context.
   - "non_supported_claims": Claims contradicted by the context or not mentioned at all.
4) Return ONLY a valid JSON object with exactly these keys:
   {{
       "supported_claims": [...],
       "non_supported_claims": [...]
   }}
5) Do NOT repeat, explain, or comment — only the JSON object.

Example:

TEXT_START
Context: "The Eiffel Tower is located in Paris. It was completed in 1889 and is visited by millions every year."
Claims: ["The Eiffel Tower is in Paris.", "The Eiffel Tower is in London.", "It was completed in 1889."]
TEXT_END

Output:
{{
    "supported_claims": ["The Eiffel Tower is in Paris.", "It was completed in 1889."],
    "non_supported_claims": ["The Eiffel Tower is in London."]
}}

Output:
{{
    "supported_claims": ["The Eiffel Tower is in Paris.", "It was completed in 1889."],
    "non_supported_claims": ["The Eiffel Tower is in London."]
}}

Now evaluate the following:

"""