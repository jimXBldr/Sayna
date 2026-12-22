from sayna_mvp_v1.contracts.clarification import ClarificationResult, ClarificationRequest
from sayna_mvp_v1.support.errors_translator import ClarificationReason
import json
from sayna_mvp_v1.support.exceptions import InvalidClarificationResponse
class ClarificationManager:
    def __init__(self, llm_client, clarification_prompt):
        self._llm_client = llm_client
        self._clarification_prompt = clarification_prompt

    def generate_question(self, clarification_request: ClarificationRequest) -> ClarificationResult:
        if clarification_request.failure_reason == ClarificationReason.MULTIPLE_CHATS_FOUND:
            chats = [i for i in clarification_request.parameters.values()]
            question = f"Which of these chats are you referring to ? \n {'\n'.join(f'{i}. {chat}' for i, chat in
                                                                                   enumerate(chats[0], 1))}"
            return ClarificationResult(success=True, updated_parameters=None, question=question, failure_reason=)
        elif (clarification_request.failure_reason == ClarificationReason.MISSING_INTENT or
              clarification_request.failure_reason == ClarificationReason.AMBIGUOUS_REQUEST):
            prompt = self._clarification_prompt.build_question_prompt(clarification_request.parameters)
            llm_response = self._llm_client.generate(prompt)
            if llm_response.success:
                return llm_response.content
        elif clarification_request.failure_reason == ClarificationReason.MISSING_PARAMETERS:
            intent = clarification_request.parameters.get('intent')
            parameters = clarification_request.parameters['parameters']
            if intent == "send_message" and parameters.get('message') is None and parameters.get('chat') is None:
                return f"Who do you want to send message into and what message would you like to send? "
            elif intent == "send_message" and parameters.get('message') is None:
                return f"What would you like to tell {parameters['chat']}?"
            elif intent == "send_message" and parameters.get('chat') is None:
                return f"Who would you like to send the message to?"
            elif intent == "summarize_chat" and parameters.get('chat') is None:
                return f"What chat  would you like to summarize?"
            elif intent == "extract_info" and parameters.get('query') is None and parameters.get('chat') is None:
                return f"What query will you like to extract and Which chat are you referring to?"
            elif intent == "extract_info" and parameters.get('query') is None:
                return f"What query will you like to extract?"
            elif intent == "extract_info" and parameters.get('chat') is None:
                return f"Which chat are you referring to?"

    def interpret_response(self, transcript: str, clarification_request: ClarificationRequest) -> ClarificationResult:
        prompt = self._clarification_prompt.build_interpretation_prompt(clarification_request.parameters, transcript)
        llm_response = self._llm_client.generate(prompt)
        if llm_response.success:
            content = json.loads(llm_response.content)
            content = self._validate_response(content)
            return ClarificationResult(success=True, updated_parameters=content, question=None, failure_reason=None)
        else:
            return ClarificationResult(success=False, updated_parameters=None, question=None,
                                failure_reason=llm_response.failure_reason)

    def _validate_response(self, response: dict):
        if not isinstance(response, dict):
            raise InvalidClarificationResponse('Response must be a dictionary.')
        if not isinstance(response['parameters'], dict):
            raise InvalidClarificationResponse('Parameters in the Response must be a dictionary')
        if "intent" not in response:
            raise InvalidClarificationResponse('Missing Intent Field.')
        if "parameters" not in response:
            raise InvalidClarificationResponse('Missing Parameter Field.')
        if not isinstance(response['intent'], str) and not response['intent'] is None:
            raise InvalidClarificationResponse('Intent must be a string and None')
        return response
