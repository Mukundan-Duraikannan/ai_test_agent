from pathlib import Path
from pypdf import PdfReader
import json
import csv


class KnowledgeLoader:

    def load(self, kb_path: str):

        path = Path(kb_path)

        documents = []

        if path.is_dir():

            for file in path.rglob("*"):

                if file.is_file():
                    documents.extend(self._load_file(file))

        else:
            documents.extend(self._load_file(path))

        return documents

    def _load_file(self, file_path: Path):

        suffix = file_path.suffix.lower()

        try:

            if suffix == ".txt":

                return [
                    file_path.read_text(
                        encoding="utf-8",
                        errors="ignore"
                    )
                ]

            elif suffix == ".pdf":

                reader = PdfReader(str(file_path))

                text = ""

                for page in reader.pages:
                    text += page.extract_text() + "\n"

                return [text]


            elif suffix == ".json":

                with open(file_path, "r", encoding="utf-8") as f:

                    data = json.load(f)

                return [
                    json.dumps(data, indent=2)
                ]

            elif suffix == ".csv":

                rows = []

                with open(file_path, "r", encoding="utf-8") as f:

                    reader = csv.reader(f)

                    for row in reader:
                        rows.append(" | ".join(row))

                return ["\n".join(rows)]

            else:
                return []

        except Exception as e:

            print(f"Failed loading {file_path}: {e}")

            return []