import pytest

from http_status import HTTP_STATUS_MESSAGES, get_status_message


def test_known_status_codes():
    assert get_status_message(200) == "OK"
    assert get_status_message(201) == "Created"
    assert get_status_message(404) == "Not Found"
    assert get_status_message(503) == "Service Unavailable"


def test_status_dict_contains_expected_keys():
    expected = {200, 201, 204, 400, 401, 403, 404, 500, 503}
    assert expected.issubset(HTTP_STATUS_MESSAGES.keys())


def test_unknown_status_code_raises():
    # 418 is present in the mapping; use an actually unknown code instead
    with pytest.raises(ValueError, match="Unknown status code"):
        get_status_message(999)


def test_teapot_message():
    """418 now supported."""
    assert get_status_message(418) == "I'm a teapot"


@pytest.mark.xfail(reason="500 is implemented; this will xpass")
def test_xfail_example():
    # Example of xfail that should xpass now that 500 exists
    assert get_status_message(500) == "Internal Server Error"


@pytest.mark.parametrize("code,message", list(HTTP_STATUS_MESSAGES.items()))
def test_all_status_messages(code, message):
    """Ensure the function returns the mapping value for every known code."""
    assert get_status_message(code) == message


def test_get_status_message_with_string_raises_valueerror():
    """Non-integer inputs that are not keys should raise ValueError."""
    with pytest.raises(ValueError):
        get_status_message("200")


def test_unknown_negative_code_raises():
    with pytest.raises(ValueError):
        get_status_message(-1)

