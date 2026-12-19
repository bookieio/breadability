from __future__ import (
    absolute_import,
    division,
    print_function,
    unicode_literals
)

import pytest

from breadability.scripts import client, test_helper


def test_client_parses_resource_and_flags():
    args = client.parse_args(["-f", "-v", "page.html"])

    assert args.resource == "page.html"
    assert args.fragment is True
    assert args.verbose is True
    assert args.browser is False


def test_client_rejects_removed_debug_flag():
    with pytest.raises(SystemExit):
        client.parse_args(["-d", "page.html"])


def test_helper_parses_name_and_url():
    args = test_helper.parse_args(["--name", "example", "http://example.com"])

    assert args.name == "example"
    assert args.url == "http://example.com"


def test_helper_requires_name():
    with pytest.raises(SystemExit):
        test_helper.parse_args(["http://example.com"])
