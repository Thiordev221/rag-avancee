import os
import logging

from loaders.csv_loader import load_csv
from loaders.docx_loader import load_docx
from loaders.html_loader import load_html
from loaders.pdf_loader import load_pdf
from loaders.txt_loader import load_txt


logger = logging.getLogger(__name__)

LOADERS = {
    '.pdf': load_pdf,
    '.html': load_html,
    '.csv': load_csv,
    '.txt': load_txt,
    '.docx': load_docx
}


def load_document(file_name):
    try:
        extension = os.path.splitext(file_name)[1].lower()

        if extension not in LOADERS:
            raise ValueError(f"Unsupported file type: {extension}")

        return LOADERS[extension](file_name)

    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise

    except Exception:
        logger.exception("Error loading document: %s", file_name)
        raise
