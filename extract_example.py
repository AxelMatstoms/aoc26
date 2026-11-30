#!/usr/bin/env python3
import sys
from html.parser import HTMLParser


class FirstPre(HTMLParser):
    """Collects the text of the first <pre> block, ignoring inner tags like <em>."""

    def __init__(self):
        super().__init__()  # convert_charrefs=True: &lt; etc. become real characters
        self.in_pre = False
        self.done = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "pre" and not self.done:
            self.in_pre = True

    def handle_endtag(self, tag):
        if tag == "pre" and self.in_pre:
            self.in_pre = False
            self.done = True

    def handle_data(self, data):
        if self.in_pre:
            self.parts.append(data)


parser = FirstPre()
with open(sys.argv[1], encoding="utf-8") as f:
    parser.feed(f.read())

text = "".join(parser.parts)
if not text:
    sys.exit(1)
sys.stdout.write(text if text.endswith("\n") else text + "\n")
