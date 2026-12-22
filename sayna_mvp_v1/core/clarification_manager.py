from sayna_mvp_v1.contracts.clarification import ClarificationResult, ClarificationRequest
from sayna_mvp_v1.support.errors_translator import ClarificationReason


class ClarificationManager:
    def __init__(self, llm_client, clarification_prompt):
        self._llm_client = llm_client
        self._clarification_prompt = clarification_prompt

    def generate_question(self, clarification_request: ClarificationRequest) -> str:
        if clarification_request.failure_reason == ClarificationReason.MULTIPLE_CHATS_FOUND:
            chats = [i for i in clarification_request.parameters.values()]
            question = f"Which of these chats are you referring to ? \n {'\n'.join(f'{i}. {chat}' for i, chat in
                                                                                   enumerate(chats[0], 1))}"
            return question
        elif (clarification_request.failure_reason == ClarificationReason.MISSING_INTENT or
              clarification_request.failure_reason == ClarificationReason.UNAMBIGOUS_REQUEST):
            prompt = self._clarification_prompt.build_question_prompt(clarification_request.parameters)
            llm_response = self._llm_client.generate(prompt)
            if llm_response.success:
                return llm_response.content
        elif clarification_request.failure_reason == ClarificationReason.MISSING_PARAMETERS:
            intent = clarification_request.parameters.get('intent')
            parameters = clarification_request.parameters['parameters']
            if intent == "send_message" and parameters.get('messages') is None:
                return f"What would you like to tell {parameters['chat']}?"
            elif intent == "send_message" and parameters.get('chat') is None:
                return f"Who would you like to send the message to?"
            elif intent == "summarize_chat" and parameters.get('chat') is None:
                return f"What chat  would you like to summarize?"
            elif intent == "extract_info" and parameters.get('query') is None:
                return f"What query will you like to extract?"
            elif intent == "extract_info" and parameters.get('chat') is None:
                return f"Which chat are you referring to?"

    def interpret_response(self, transcript: str, clarification_request: ClarificationRequest):
        prompt = self._clarification_prompt.build_interpretation_prompt(clarification_request.parameters, transcript)
        llm_response = self._llm_client.generate(prompt)
        if llm_response.success:
            update_parameters = llm_response.content
            return ClarificationResult(success=True, updated_parameters=update_parameters, failure_reason=None)
        else:
            ClarificationResult(success=False, updated_parameters=None, failure_reason=llm_response.failure_reason)
