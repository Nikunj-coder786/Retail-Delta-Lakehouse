classs FileFormat:
    CSV="csv"
    JSON="json"
    PARQUET="parquet"
    DELTA="delta"


class LoadType:
    FULL="FULL"
    INCREMENTAL="ENCREMENTAL"

class WriteMode:
    APPEND="append"
    OVERWRITE="overwrite"
    MERGE="merge"

class ValidationStatus:
    PASS="PASS"
    FAIL="FAIL"

class ActiveFlag:
    YES="Y"
    No="N"

class YESNO:
    YES="Y"
    No="N

class HashAlgorigthm:
    MD5="MD5"
    SHA1="SHA1"
    SHA256="SHA256"

class Delimiter:
    PIPE="I"
    DOUBLE_PIPE="||"
    COMMA=","
    TAB="\t"

class AuditAction:
    INSERT = "INSERT"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    MERGE = "MERGE"


class TableType:
    BRONZE = "BRONZE"
    SILVER = "SILVER"
    GOLD = "GOLD"


