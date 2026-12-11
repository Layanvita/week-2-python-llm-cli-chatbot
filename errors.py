
class ConfigurationError(RuntimeError):
    pass


class InputValidationError(ValueError):
    pass


def classify_provider_error(exc):
    status = getattr(exc, "status_code", None)

    if status == 401:
        return "Authentication error (401)"

    if status == 429:
        return "Rate limit error (429)"

    if status == 503:
        return "Temporary provider failure (503)"

    return "General provider error"
