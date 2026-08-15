"""
exceptions.py

Custom exception hierarchy for the Retail Delta Lakehouse project.

All application-specific exceptions inherit from
RetailDeltaLakehouseError so that callers can catch either
a specific exception or the base project exception.
"""

class RetailDeltalakehouseError(Exception):
    pass

class ConfigurationError(RetailDeltaLakehouseError):
    """
    Raised when project configuration is invalid or missing.
    """

    pass


class MetadataError(RetailDeltaLakehouseError):
    """
    Base exception for metadata-related errors.
    """

    pass


class MetadataNotFoundError(MetadataError):
    """
    Raised when required metadata does not exist.
    """

    pass


class DuplicateMetadataError(MetadataError):
    """
    Raised when duplicate metadata records are found
    where uniqueness is required.
    """

    pass


class InvalidMetadataError(MetadataError):
    """
    Raised when metadata exists but contains invalid values.
    """

    pass


class ValidationError(RetailDeltaLakehouseError):
    """
    Base exception for data validation errors.
    """

    pass


class SchemaValidationError(ValidationError):
    """
    Raised when source data does not conform to the expected schema.
    """

    pass


class DataQualityError(ValidationError):
    """
    Raised when data quality rules fail.
    """

    pass


class FileReadError(RetailDeltaLakehouseError):
    """
    Raised when a source file cannot be read.
    """

    pass


class UnsupportedFileFormatError(FileReadError):
    """
    Raised when an unsupported source file format is encountered.
    """

    pass


class BronzeLoadError(RetailDeltaLakehouseError):
    """
    Raised when Bronze ingestion fails.
    """

    pass


class SilverLoadError(RetailDeltaLakehouseError):
    """
    Raised when Silver processing fails.
    """

    pass


class GoldLoadError(RetailDeltaLakehouseError):
    """
    Raised when Gold processing fails.
    """

    pass


class DeltaOperationError(RetailDeltaLakehouseError):
    """
    Raised when a Delta Lake operation fails.
    """

    pass
