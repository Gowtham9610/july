def assert_status_code(response, expected):
    assert response.status_code == expected, (
        f"Expected status code {expected} but got {response.status_code}.\n"
        f"Response body: {response.text}"
    )


def assert_response_field(response, field, expected_value):
    body = response.json()
    assert field in body, f"Field '{field}' not found in response body: {body}"

    actual_value = body[field]
    assert actual_value == expected_value, (
        f"Expected '{field}' to be {expected_value!r} but got {actual_value!r}"
    )
