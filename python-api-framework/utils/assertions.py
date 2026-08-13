import jsonschema

from utils.data_loader import load_json_data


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


def assert_matches_schema(response, schema_filename):
    schema = load_json_data(schema_filename)
    try:
        jsonschema.validate(instance=response.json(), schema=schema)
    except jsonschema.exceptions.ValidationError as e:
        raise AssertionError(
            f"Response did not match schema '{schema_filename}': {e.message}"
        ) from e
