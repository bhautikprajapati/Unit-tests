HTTP_STATUS_MESSAGES = {
    200: "OK",
    201: "Created",
    204: "No Content",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    418: "I'm a teapot",
    500: "Internal Server Error",
    503: "Service Unavailable",
}


def get_status_message(code):
    """
    Return a human-friendly message for a given HTTP status code.

    Raises:
        ValueError: if the code is unknown.
    """
    try:
        return HTTP_STATUS_MESSAGES[code]
    except KeyError as exc:
        raise ValueError(f"Unknown status code: {code}") from exc

