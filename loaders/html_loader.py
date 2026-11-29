import os
import logging
from bs4 import BeautifulSoup
from langchain_core.documents import Document

import os
import logging
from bs4 import BeautifulSoup
from langchain_core.documents import Document


def load_html(file_name):
    logger = logging.getLogger(__name__)

    try:
        with open(file_name, 'r', encoding="utf-8") as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        # Suppression des éléments inutiles
        for element in soup(["script", "style", "noscript"]):
            element.decompose()

        content_text = []

        # Extraction des éléments HTML dans leur ordre d'apparition
        for element in soup.find_all(
                ["h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "table"]
        ):

            if element.name == "table":
                colonnes = [
                    th.get_text(strip=True)
                    for th in element.find_all("th")
                ]

                for row in element.find_all("tr"):
                    cellules = [
                        td.get_text(strip=True)
                        for td in row.find_all("td")
                    ]

                    if cellules:
                        if colonnes and len(colonnes) == len(cellules):
                            ligne_text = "\n".join(
                                f"{colonne} : {valeur}"
                                for colonne, valeur in zip(colonnes, cellules)
                            )
                        else:
                            ligne_text = " | ".join(cellules)

                        content_text.append(ligne_text)

            else:
                text = element.get_text(strip=True)

                if text:
                    if element.name == "li":
                        text = f"- {text}"

                    content_text.append(text)

        full_content = "\n".join(content_text)

        if not full_content.strip():
            return []

        return [
            Document(
                page_content=full_content,
                metadata={
                    'source': file_name,
                    'format': 'html',
                    'file_name': os.path.basename(file_name)
                }
            )
        ]

    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise

    except PermissionError:
        logger.exception("Permission denied while reading HTML: %s", file_name)
        raise

    except Exception:
        logger.exception("Something went wrong while reading HTML: %s", file_name)
        raise
