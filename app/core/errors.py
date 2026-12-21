class AppError(Exception):
    code = "app_error"


class NotFound(AppError):
    code = "not_found"


class Conflict(AppError):
    code = "conflict"


class ProviderError(AppError):
    code = "provider_error"


class UnsupportedFile(AppError):
    code = "unsupported_file"


class FileTooLarge(AppError):
    code = "file_too_large"


class BadDocument(AppError):
    code = "bad_document"
