import uuid

from runner.http_client import send_message


class SessionRunner:

    def run_journey(self, endpoint: str, journey):

        session_id = str(uuid.uuid4())

        results = []

        for step in journey.steps:
            response=send_message(endpoint,step.user_message,session_id)

            results.append({
                "user_message": step.user_message,
                "response": response
            })

        return {
            "session_id": session_id,
            "results": results
        }