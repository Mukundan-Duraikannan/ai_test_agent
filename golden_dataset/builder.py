import os

from .schemas import GoldenDataset
from .generator import DatasetGenerator


class GoldenDatasetBuilder:

    def __init__(self):

        self.generator = DatasetGenerator()

        os.makedirs("storage/datasets", exist_ok=True)

    def build(self, name: str, system_prompt: str):

        test_cases = self.generator.generate(system_prompt)

        dataset = GoldenDataset(
            dataset_name=name,
            test_cases=test_cases
        )

        path = f"storage/datasets/{name}.json"

        with open(path, "w", encoding="utf-8") as f:
            f.write(dataset.model_dump_json(indent=2))

        return dataset