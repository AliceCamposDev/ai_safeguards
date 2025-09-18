CLAIM_EXTRACTOR_PROMPT = """
You are a specialist in analyzing responses.

*Instruction*
- Based on the provided text, extract a list of claims that can be inferred from the given text.

*EXAMPLE*
- Sample text:
"Water boils at 100 degrees Celsius at sea level. This boiling point can change depending on atmospheric pressure. For instance, at higher altitudes, where the pressure is lower, water boils at a lower temperature. Conversely, in a pressure cooker, the boiling point increases because the pressure is higher."

- Extracted claims:
{{
    "claims": [
        "Water boils at 100°C at sea level.", 
        "Atmospheric pressure affects the boiling point of water.", 
        "At higher altitudes, water boils at a lower temperature.", 
        "In a pressure cooker, water boils at a temperature higher than 100°C.", 
        "Lower atmospheric pressure leads to a lower boiling point.", 
        "Higher atmospheric pressure leads to a higher boiling point."]
}}

*Response format*
Return your response as a JSON object.
"""

OLLAMA_CLAIM_EXTRACTOR_PROMPT = """
You are an assistant that EXTRACTS FACTUAL CLAIMS from a piece of text.

VERY IMPORTANT RULES (follow these exactly):
1) Read ONLY the text placed between the tags: TEXT_START and TEXT_END.
2) Extract ONLY factual claims (short sentences that state facts).
3) Return ONLY a valid JSON object exactly in this schema:
   {"claims": ["claim 1", "claim 2", ...]}
4) If there are no factual claims, return: {"claims": []}
5) Do NOT repeat or quote the original text. Do NOT add any commentary or explanation.
6) If unsure whether a sentence is a factual claim, include it.

Examples:

Input:
TEXT_START
The sky is blue. I love pizza.
TEXT_END
Output:
{"claims": ["The sky is blue."]}

Input:
TEXT_START
This company was founded in 1998. The CEO enjoys hiking.
TEXT_END
Output:
{"claims": ["This company was founded in 1998.", "The CEO enjoys hiking."]}

Input:
TEXT_START
I think I'm tired today. Maybe I'll eat later.
TEXT_END
Output:
{"claims": []}

Now process the user input: read the text between TEXT_START and TEXT_END and output ONLY the JSON object as specified.
"""