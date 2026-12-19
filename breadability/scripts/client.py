# -*- coding: utf8 -*-

"""
A fast python port of arc90's readability tool
"""

from __future__ import absolute_import
from __future__ import division, print_function, unicode_literals


import argparse
import logging
import locale
import webbrowser

from tempfile import NamedTemporaryFile
from .. import __version__
from .._compat import urllib
from ..readable import Article


HEADERS = {
    "User-Agent": 'breadability/{version} ({url})'.format(
        url="https://github.com/bookieio/breadability",
        version=__version__
    )
}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(prog="breadability", description=__doc__.strip())
    parser.add_argument("resource", help="URL or file path to process in readable form.")
    parser.add_argument("-f", "--fragment", action="store_true", help="Output html fragment by default.")
    parser.add_argument("-b", "--browser", action="store_true", help="Open the parsed content in your web browser.")
    parser.add_argument("-d", "--debug", action="store_true", help="Output the detailed scoring information for debugging parsing.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Increase logging verbosity to DEBUG.")
    parser.add_argument("--version", action="version", version=__version__)
    return parser.parse_args(argv)


def main():
    args = parse_args()
    logger = logging.getLogger("breadability")

    if args.verbose:
        logger.setLevel(logging.DEBUG)

    resource = args.resource
    if resource.startswith("www"):
        resource = "http://" + resource

    url = None
    if resource.startswith("http://") or resource.startswith("https://"):
        url = resource

        request = urllib.Request(url, headers=HEADERS)
        response = urllib.urlopen(request)
        content = response.read()
        response.close()
    else:
        with open(resource, "r") as file:
            content = file.read()

    document = Article(content, url=url, return_fragment=args.fragment)
    if args.browser:
        html_file = NamedTemporaryFile(mode="wb", suffix=".html", delete=False)

        content = document.readable.encode("utf8")
        html_file.write(content)
        html_file.close()

        webbrowser.open(html_file.name)
    else:
        encoding = locale.getpreferredencoding()
        content = document.readable.encode(encoding)
        print(content)


if __name__ == '__main__':
    main()
