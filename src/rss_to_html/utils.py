#
# RSS-to-HTML
# Copyright (C) 2024
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#

"""Utility functions for RSS-to-HTML converter."""

import re


def has_attribute(obj, attr: str) -> bool:
    """Check if an object has a non-empty attribute.

    Args:
        obj: The object to check.
        attr: The attribute name to look for.

    Returns:
        True if the object has the attribute and it's not None or empty string.
    """
    if obj is None:
        return False
    if not hasattr(obj, attr):
        return False
    if getattr(obj, attr) is None or getattr(obj, attr) == '':
        return False
    return True


def sanitize_content(possible_html_content: str) -> str:
    """Sanitize HTML content, converting plain text to HTML if needed.

    Args:
        possible_html_content: Content that may or may not contain HTML.

    Returns:
        Sanitized HTML content with proper formatting.
    """
    possible_html_content = possible_html_content.strip()
    result = re.search(r"</?\s*[a-z-][^>]*\s*>|(&(?:[\w\d]+|#\d+|#x[a-f\d]+);)", possible_html_content)
    if result is not None:
        if possible_html_content.startswith("<p>") and possible_html_content.endswith("</p>"):
            possible_html_content = possible_html_content[3:-4]
        return possible_html_content.strip()
    return possible_html_content.replace("\n", "<br>")
