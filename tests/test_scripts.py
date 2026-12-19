from __future__ import (
    absolute_import,
    division,
    print_function,
    unicode_literals
)

import pytest

from breadability.scripts import client


def test_client_parses_resource_and_flags():
    args = client.parse_args(["-f", "-v", "page.html"])

    assert args.resource == "page.html"
    assert args.fragment is True
    assert args.verbose is True
    assert args.browser is False


def test_client_rejects_removed_debug_flag():
    with pytest.raises(SystemExit):
        client.parse_args(["-d", "page.html"])
