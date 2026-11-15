
import re
from pathlib import Path

from langchain_core.documents import Document


DATA_FOLDER = Path("sample_data")


def load_documents():
    documents = []

    for file_path in DATA_FOLDER.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        if not content.strip():
            continue

        # Library manual: preserve individual page numbers.
        if file_path.name == "library_rules.txt":

            pages = re.split(r"\f", content)

            for page_number, page_content in enumerate(pages, start=1):

                if not page_content.strip():
                    continue

                references = re.findall(
                    r"LR-\d{3}-[AB]",
                    page_content
                )

                documents.append(
                    Document(
                        page_content=page_content.strip(),
                        metadata={
                            "source": file_path.name,
                            "page": page_number,
                            "references": ", ".join(
                                sorted(set(references))
                            )
                        }
                    )
                )

        else:
            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": file_path.name
                    }
                )
            )

    return documents
