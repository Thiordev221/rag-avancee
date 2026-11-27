import os
import logging
from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from docx.table import Table
from docx.text.paragraph import Paragraph
from langchain_core.documents import Document as LangchainDocument

def load_docx(file_name):
    logger = logging.getLogger(__name__)

    content = []

    try:
        doc = Document(file_name)

        for element in doc.iter_inner_content():
            if isinstance(element, Paragraph):
                if element.text.strip():
                    content.append(element.text)

            elif isinstance(element, Table):
                for row in element.rows:
                    content.append(" | ".join([cell.text for cell in row.cells]))

        full_content = "\n".join(content)

        document_object = [LangchainDocument(
            page_content=full_content,
            metadata = {
                "source": file_name,
                "format": "docx",
                "file_name": os.path.basename(file_name),
                "content_blocks": len(content)
            }
        )]

        return document_object
    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise
    except PermissionError:
        logger.exception("Permission denied while reading DOCX file: %s", file_name)
        raise
    except PackageNotFoundError:
        logger.exception("Invalid DOCX file: %s", file_name)
        raise
    except Exception:
        logger.exception("Something went wrong while reading DOCX: %s", file_name)
        raise


