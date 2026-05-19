import json
import re


def extract_json(text: str):

    if not text:
        raise ValueError("Empty LLM response")

    text = text.strip()
    text = text.replace("```json", "")
    text = text.replace("```", "")
    try:
        return json.loads(text)
    except:
        pass
    array_match = re.search(
        r"\\[.*\\]",
        text,
        re.DOTALL
    )

    if array_match:

        try:
            return json.loads(array_match.group())
        except:
            pass

    object_match = re.search(
        r"\\{.*\\}",
        text,
        re.DOTALL
    )

    if object_match:

        try:
            return json.loads(object_match.group())
        except:
            pass

    raise ValueError(
        f"Failed to extract JSON from LLM response:\\n{text}"
    )