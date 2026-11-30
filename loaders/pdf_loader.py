from pypdf import PdfReader
from langchain_core.documents import Document
from pypdf.errors import PdfReadError
import logging


#Une fonction permettant d'extraire les pages du fichier puis de la stocker en object Document dans une listew
#Chaque object Document contient  une page et des informations supplémentaires (metafata)
def load_pdf(file_name):
    logger = logging.getLogger(__name__)

    docs = []
    try:
        pdf_reader = PdfReader(file_name)

        for index, page in enumerate(pdf_reader.pages):
            content = page.extract_text() or ""

            if content.strip():
                doc = Document(
                    page_content=content,
                    metadata={"source": file_name, "page": index, "format" : "pdf"}
                )

                docs.append(doc)
    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise
    except PermissionError:
        logger.exception("Permission denied while reading PDF: %s", file_name)
        raise
    except PdfReadError:
        logger.exception("Error reading PDF file: %s", file_name)
        raise
    except Exception:
        logger.exception("Something went wrong while reading PDF: %s", file_name)
        raise

    return docs
