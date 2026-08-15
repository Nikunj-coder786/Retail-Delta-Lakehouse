from typing import Tuple
from pyspark.sql import DataFrame,SparkSession
from pyspark.sql.functions immport col
from src.common.exception import (
    DuplicateMetadataError,
    InvalidMetadataError,
    MetadataNotFoundError
)
from src.common.logger import get_logger
from src.config.config import Catalog,MetadataTable,Schema
from src.config.constants import ActiveFlag
from src.config.metadata import(
    ColumnConfigColumns,
    TableConfigColumns
)

logger=get_logger(__name__)

class MetadataReader:
       """
    Reads and validates table-level and column-level metadata.

    Responsibilities
    ----------------
    - Load table_config metadata.
    - Load column_config metadata.
    - Cache metadata DataFrames for reuse.
    - Retrieve metadata for a specific table.
    - Validate metadata integrity.
    - Validate primary-key and hash-key configuration.
    """
    def __init__(self,spark:SparkSession)->None:
        self.spark=spark
        self.table_config_name=(
            f"{Catalog.Name}."
            f"{Schema.MetaData}."
            f"MetadataTable.TABLE_CONFIG"
            Catalog.
        )
        
