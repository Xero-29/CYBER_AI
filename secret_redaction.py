"""Redact sensitive credentials from tool output and structured evidence."""
import re


SECRET_FIELD = re.compile(
    r"^(?:api[_-]?key|apikey|client[_-]?secret|clientsecret|access[_-]?key|accesskey|"
    r"access[_-]?token|accesstoken|refresh[_-]?token|refreshtoken|token|"
    r"authorization|password|passwd|secret|credential|private[_-]?key|privatekey|"
    r"cookie|set[_-]?cookie|setcookie|session[_-]?(?:id|token|key)|"
    r"session(?:id|token|key)|hmac[_-]?key|hmackey|signing[_-]?key|signingkey|"
    r"encryption[_-]?key|encryptionkey|signature|sig|"
    r"aws[_-]?secret[_-]?access[_-]?key|awssecretaccesskey|aws[_-]?session[_-]?token|awssessiontoken|"
    r"azure[_-]?client[_-]?secret|azureclientsecret|azure[_-]?storage[_-]?account[_-]?key|"
    r"stripe[_-]?secret[_-]?key|stripesecretkey|npm[_-]?token|npmtoken|pypi[_-]?token|pypitoken|"
    r"docker[_-]?auth[_-]?config|dockerauthconfig|sendgrid[_-]?api[_-]?key|sendgridapikey|"
    r"twilio[_-]?auth[_-]?token|twilioauthtoken|aws[_-]?access[_-]?key[_-]?id|awsaccesskeyid|access[_-]?key[_-]?id|accesskeyid|"
    r"x[_-]?amz[_-]?(?:signature|credential|security[_-]?token)|"
    r"x[_-]?goog[_-]?(?:signature|credential|security[_-]?token))$",
    re.IGNORECASE,
)

SECRET_ASSIGNMENT = re.compile(
    r'''(?i)(["']?(?:api[_-]?key|access[_-]?key|access[_-]?token|refresh[_-]?token|token|password|'''
    r'''passwd|secret|client[_-]?secret|authorization|credential|private[_-]?key|cookie|'''
    r'''set[_-]?cookie|session[_-]?(?:id|token|key)|hmac[_-]?key|signing[_-]?key|encryption[_-]?key|signature|\bsig\b|'''
    r'''aws[_-]?secret[_-]?access[_-]?key|aws[_-]?session[_-]?token|azure[_-]?client[_-]?secret|'''
    r'''azure[_-]?storage[_-]?account[_-]?key|stripe[_-]?secret[_-]?key|npm[_-]?token|pypi[_-]?token|'''
    r'''docker[_-]?auth[_-]?config|sendgrid[_-]?api[_-]?key|twilio[_-]?auth[_-]?token|'''
    r'''aws[_-]?access[_-]?key[_-]?id|access[_-]?key[_-]?id|'''
    r'''x[_-]?amz[_-]?(?:signature|credential|security[_-]?token)|'''
    r'''x[_-]?goog[_-]?(?:signature|credential|security[_-]?token))'''
    r'''["']?\s*[:=]\s*)(\\"(?:[^"\\]|\\.)*\\"|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[^\s,&;}\]"']+)'''
)

PRIVATE_KEY = re.compile(
    r"-----BEGIN [^-]*PRIVATE KEY-----.*?-----END [^-]*PRIVATE KEY-----",
    re.DOTALL,
)
BEARER_TOKEN = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
BASIC_AUTH = re.compile(r"(?i)\bBasic\s+[A-Za-z0-9+/=]{12,}")
URL_CREDENTIALS = re.compile(
    r"(?i)([a-z][a-z0-9+.-]*://)[^/@\s:]*:[^/@\s]+@"
)
TOKEN_PATTERNS = (
    re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
)


def _replace_assignment(match):
    prefix, value = match.groups()
    if value.startswith(r'\"') and value.endswith(r'\"'):
        value = r'\"[REDACTED]\"'
    elif len(value) >= 2 and value[0] in {"'", '"'} and value[-1] == value[0]:
        value = f"{value[0]}[REDACTED]{value[0]}"
    else:
        value = "[REDACTED]"
    return prefix + value


def redact_text(value):
    """Redact common credential formats without logging the original value."""
    result = PRIVATE_KEY.sub("[REDACTED PRIVATE KEY]", str(value))
    result = URL_CREDENTIALS.sub(r"\1[REDACTED]@", result)
    result = BEARER_TOKEN.sub("Bearer [REDACTED]", result)
    result = BASIC_AUTH.sub("Basic [REDACTED]", result)
    result = SECRET_ASSIGNMENT.sub(_replace_assignment, result)
    for pattern in TOKEN_PATTERNS:
        result = pattern.sub("[REDACTED TOKEN]", result)
    return result


def _unique_mapping_key(existing, candidate, index):
    """Choose a deterministic key without overwriting an earlier sanitized entry."""
    if candidate not in existing:
        return candidate
    suffix = index
    while True:
        unique = f"{candidate}#{suffix}"
        if unique not in existing:
            return unique
        suffix += 1


def redact_sensitive_data(value, key="", *, max_depth=64, _depth=0):
    """Recursively redact credential-valued fields and sensitive free text."""
    if key and SECRET_FIELD.search(str(key)):
        return "[REDACTED]"
    if _depth > max_depth:
        return "[REDACTED: nesting limit]"
    if isinstance(value, dict):
        cleaned = {}
        for index, (item_key, item_value) in enumerate(value.items()):
            original_key = str(item_key)[:256]
            safe_key = _unique_mapping_key(cleaned, redact_text(original_key), index)
            cleaned[safe_key] = redact_sensitive_data(
                item_value, str(item_key), max_depth=max_depth, _depth=_depth + 1
            )
        return cleaned
    if isinstance(value, (list, tuple)):
        return [
            redact_sensitive_data(
                item, max_depth=max_depth, _depth=_depth + 1
            )
            for item in value
        ]
    if isinstance(value, bytes):
        return redact_text(value.decode("utf-8", errors="replace"))
    if isinstance(value, str):
        return redact_text(value)
    return value


__all__ = ["redact_sensitive_data", "redact_text"]
