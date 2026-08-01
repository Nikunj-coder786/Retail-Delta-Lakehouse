class Catalog:
    NAME="retail_catalog"

class Schema:
    METADATA="metadata"
    BRONZE="bronze"
    SILVER="silver"
    GOLD="gold"

class MetadataTable:
    TABLE_CONFIG="table_config"
    COLUMN_CONFIG="column_config"

class AuditColumn:
    CREATED_DATE="created_date"
    UPDATED_DATE ="updated_date"
    LOAD_DATE="load_date"
    MATCH_KEY="match_key"

class Hash:
    ALGORITHM=256