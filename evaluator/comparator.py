from evaluator.schemas import EvaluationResult


class Comparator:

    def compare(self, expected, actual_response):

        actual_text = str(actual_response).lower()

        matched = 0

        for phrase in expected.expected_response_contains:

            if phrase.lower() in actual_text:
                matched += 1

        score = matched / len(expected.expected_response_contains)

        return EvaluationResult(
            passed=score >= 0.5,
            score=score,
            reason=f"{matched} phrases matched"
        )