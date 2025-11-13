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

"""Main converter module for RSS-to-HTML."""

import configparser
import os
import time
from typing import Optional

import feedparser
import requests
from jinja2 import Environment, FileSystemLoader

from .utils import has_attribute, sanitize_content


class RSSToHTMLConverter:
    """Converter class for transforming RSS feeds to HTML."""

    def __init__(self, config_file: str = 'application.cfg'):
        """Initialize the converter with a configuration file.

        Args:
            config_file: Path to the configuration file.
        """
        self.config = configparser.ConfigParser()
        self.config.read(config_file)
        self.rss_feed_path = self.config['DEFAULT']['RssFeedPath']
        self.rss_feed_url = self.config['SOCIAL']['RssFeedUrl']
        self.template_path = self.config['DEFAULT']['TemplatePath']
        self.output_file = self.config['DEFAULT']['HtmlFileOutput']

    def fetch_rss(self) -> feedparser.FeedParserDict:
        """Fetch RSS content from file or URL.

        Returns:
            Parsed RSS feed data.
        """
        if self.rss_feed_path != '':
            return feedparser.parse(self.rss_feed_path)
        else:
            # TODO: Fix the Python truststore, to fix the logged warning
            site_request = requests.get(self.rss_feed_url, verify=False)
            site_response = site_request.content
            return feedparser.parse(site_response)

    def render_template(self, rss: feedparser.FeedParserDict) -> str:
        """Render the HTML template with RSS data.

        Args:
            rss: Parsed RSS feed data.

        Returns:
            Rendered HTML content.
        """
        template_directory = os.path.dirname(self.template_path)
        template_name = os.path.basename(self.template_path)
        environment = Environment(loader=FileSystemLoader(template_directory))
        template = environment.get_template(template_name)
        content = template.render(
            rss=rss,
            config=self.config,
            has_attribute=has_attribute,
            sanitize_content=sanitize_content,
            strftime=time.strftime,
        )
        return content

    def write_output(self, content: str) -> None:
        """Write rendered content to output file.

        Args:
            content: HTML content to write.
        """
        with open(self.output_file, mode="w", encoding="utf-8") as output:
            output.write(content)
            print(f"... wrote {self.output_file}")

    def convert(self) -> None:
        """Execute the full conversion process."""
        rss = self.fetch_rss()
        content = self.render_template(rss)
        self.write_output(content)
