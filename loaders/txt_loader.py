import os
import logging
from langchain_core.documents import Document

def load_txt(file_name):
    logger = logging.getLogger(__name__)

    try:
        with open(file_name, 'r', encoding="utf-8") as f:
            content = f.read()

        if not content.strip():
            return []

        return [Document(
            page_content=content,
            metadata={
                'source': file_name,
                'format': 'txt',
                'file_name': os.path.basename(file_name)
            }
        )]
    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise
    except PermissionError:
        logger.exception("Permission denied while reading TXT: %s", file_name)
        raise
    except Exception:
        logger.exception("Something went wrong while reading TXT: %s", file_name)
        raise
