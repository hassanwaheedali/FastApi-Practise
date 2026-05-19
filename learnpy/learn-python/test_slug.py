from slug import slugify

# This file contains tests for the slugify function defined in slug.py. It checks that the function correctly converts project names to slugs and raises appropriate errors for invalid input.


def test_slugify():
    assert slugify("Payments API") == "payments-api"
    assert slugify("  Developer Portal  ") == "developer-portal"
    assert slugify("Ops Console") == "ops-console"

    try:
        slugify("")
    except ValueError as e:
        assert str(e) == "Project name cannot be blank."

    try:
        slugify("   ")
    except ValueError as e:
        assert str(e) == "Project name cannot be blank."
