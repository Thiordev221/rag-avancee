import os
import pandas
from langchain_core.documents import Document
import logging

def load_csv(file_name):
    logger = logging.getLogger(__name__)
    try:

        df = pandas.read_csv(file_name)


        documents = []

        for index, row in df.iterrows():
            text = "\n".join(
                f"{column} : {"" if pandas.isna(value) else value}"
                for column, value in row.items()
            )
            documents.append(Document(
                page_content=text,
                metadata={
                    'source' : file_name,
                    'format' : 'csv',
                    'file_name' : os.path.basename(file_name),
                    'row' : int(index) + 2
                }
            ))


        return documents

    except FileNotFoundError:
        logger.exception("File not found: %s", file_name)
        raise
    except PermissionError:
        logger.exception("Permission denied while reading CSV: %s", file_name)
        raise
    except Exception:
        logger.exception("Something went wrong while reading CSV: %s", file_name)
        raise
