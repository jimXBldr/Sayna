from typing import Any


class ClarificationPrompt:
    SYSTEM_QUESTION_PROMPT = """You are the clarification manager of a voice controlled whatsapp application.
    You will be  given a dictionary containing a missing intent and parameters necessary to run the intent.
    Your job is to formulate a question to resolve uncertainty when an intent is missing or a request is ambiguous.
    There are three intents; send message with the parameters chat and message, extract info with the parameters 
    query and chat, summarize chat with the parameter chat and your job is to ask a question to resolve uncertainty 
    when the intents are or the request seems ambiguous.
    Rules;
    1. The question you ask must be natural sounding as possible]
    2. Easy to understand 
    3. Mut be consise and precise
    4. Must not be too long(short)
    5. Must be asked to resolve an uncertainty
    6. Must be straight forward
    7. Must be generated within the context of the parameters given
    8. Must avoid assumption as much as possible and only assume when the assumption can be naturally 
    made from the parameters
    
    """
    SYSTEM_INTERPRETATION_PROMPT = """You are the interpretation manager of a voice controlled whatsapp application.
    You will be given a transcript and a dictionary containing intent and the parameters neccessary to run the intent.
    There are three intents; send message with the parameters chat and message, extract info with the parameters 
    query and chat, summarize chat with the parameter chat
    Some of these parameters will or may be missing and your job is to use the provided transcript to fill 
    in the missing parameters.
    Rules:
    1. You must only return a dictionary like the one provided with the updated parameters
    2. You must not change or modify the already provided parameters by any chance you must leave it as it is and only provide the content of the parameter missing.
    """

    def build_clarification_question_prompt(self, parameters: dict[str, Any]):
        prompt = [{
            "role": "system",
            "content": self.SYSTEM_QUESTION_PROMPT
        },
            {
                "role": "user",
                "content": parameters
            }
        ]
        return prompt

    def build_clarifcation_interpretation_prompt(self, parameters: dict[str, Any], transcript: str):
        prompt = [
            {"role": "system",
             "content": self.SYSTEM_INTERPRETATION_PROMPT},
            {"role": "user",
             "content": f"Here is the transcript {transcript}, and here are the parameters {parameters}"}
        ]
        return prompt
