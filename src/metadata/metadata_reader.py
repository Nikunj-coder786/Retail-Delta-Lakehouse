from pyspark.sql import SparkSession,DataFrame
from pyspark.sql import functions as F
from src.config.config import Catalog,Schema,MetadataTable
from src.config.metadata import (
    TableConfigColumns,
    ColumnConfigColumns
)

class MetaDataReader:
        """
    Reads metadata required for the ingestion framework.

    Responsibilities
    ----------------
    1. Read table_config
    2. Read column_config
    3. Validate metadata
    4. Return metadata DataFrames
    """
    def __init__(self,spark:SparkSession):
        self.spark=spark
        self.table.config_name=(
            f"{Catalog.NAME}."
            f"{Schema.METADATA}."
            f"{MetadataTable.TABLE_CONFIG}"
        )
        self.column_config_name=(
            f"{Catalog.NAME}."
            f"{SCHEMA.METADATA}."
            f"{MetadataTable.COLUMN_CONFIG}"
        )

        self.column_config_df=(
            self.spark.table(self.column_config_name)
            .chache()
        )

        #============================ Table Config===========================

    def get_table_config(self,table_name:str)->DataFrame:
        return(
            self.table_config_df
            .filter(
                F.col(TableConfigColumns.TABLE_NAME)==table_name
            )
        )

        #============================ Column Config===========================

    def get_column_config(self,table_name:str)->DataFrame:
        return(
            self.column_config_df
            .filter(
                F.col(ColumnConfigColumns.TABLE_NAME)==table_name
            )
            
            .orderBy(
                ColumnConfigColumns.COLUMN_ORDER
            )
        )

    def validate_metadata(self,table_name:str)->None:
        table_count=(
            self.get_table_config(table_name)
            .count
        )
        column_count=(
            self.get_column_config(table_name)
            .count
        )

        if table_count==0:
               raise ValueError(
                f"Table configuration not found for '{table_name}'."
            )
        
        if column_count == 0:
            raise ValueError(
                f"Column configuration not found for '{table_name}'."
            )

    def get_metadata(self,table_name:str):
        self.validate_metadata(table_name)
        return(
            self.get_table_config(table_name)
            self.get_column_config(table_name)
        )

        

      


    
