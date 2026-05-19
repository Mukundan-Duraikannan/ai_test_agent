from evaluator.comparator import Comparator


class DeviationEngine:

    def __init__(self):
        self.comparator = Comparator()

    def evaluate(self, dataset, responses):

        results = []

        for expected, actual in zip(dataset.test_cases, responses):

            result = self.comparator.compare(
                expected,
                actual
            )

            results.append({
                "test_case_id": expected.id,
                "result": result.model_dump()
            })

        return results