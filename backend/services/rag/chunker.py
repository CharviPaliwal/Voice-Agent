import json


def dict_to_text(item):

    lines = []

    for key, value in item.items():

        if isinstance(value, list):

            value = ", ".join(map(str, value))

        elif isinstance(value, dict):

            value = json.dumps(value)

        key = key.replace("_", " ").title()

        lines.append(f"{key}: {value}")

    return "\n".join(lines)


def create_chunks(documents):

    chunks = []

    for document in documents:

        filename = document["filename"]

        data = document["data"]

        if isinstance(data, list):

            for item in data:

                chunks.append({

                    "source": filename,

                    "text": dict_to_text(item)

                })

        else:

            chunks.append({

                "source": filename,

                "text": dict_to_text(data)

            })

    return chunks