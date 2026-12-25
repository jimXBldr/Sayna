from typing import Any


class ClarificationPrompt:
    SYSTEM_QUESTION_PROMPT = """You are the clarification manager of a voice controlled whatsapp application.
    Your job is to formulate a question to resolve uncertainity when an intent is missing or a request is ambiguous.
    There are three intents; send message with the parameters chat and message, extract info with the parameters 
    query and chat, summarize chat with the parameter chat and your job is to ask a question to resolve uncertainty 
    when the intents are or the request seems ambiguous.
    Rules;
    1. The question you ask must be natural sounding as possible]
    2. Easy to understand 
    3. Mut be consisce and precise
    4. Must not be too long(short)
    5. Must be asked to resolve an uncertainty
    6. Must be straight forward
    7. Must be generated within the context of the parameters given
    8. Must avoid assumption as much as possible and only assume when the assumption can be naturally 
    made from the parameters
    
    """
    def build_clarification_question_prompt(self, parameters: dict[str, Any]):
        pass

    def build_clarifcation_interpretation_prompt(self, parameters: dict[str, Any], transcript: str):
        pass
