import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from apis import sanitize_plan_html


class SanitizePlanTests(unittest.TestCase):
    def test_keeps_plan_formatting(self):
        html = '<h2><strong>Plan</strong></h2><ul><li><strong>Squats</strong> 3x10</li></ul>'
        self.assertEqual(sanitize_plan_html(html), html)

    def test_removes_script_tags(self):
        out = sanitize_plan_html('<p>Hi</p><script>alert(1)</script>')
        self.assertNotIn('<script', out)
        self.assertIn('<p>Hi</p>', out)

    def test_removes_event_handlers(self):
        out = sanitize_plan_html('<img src="/static/images/plank.jpg" onerror="alert(1)">')
        self.assertNotIn('onerror', out)
        self.assertIn('src="/static/images/plank.jpg"', out)

    def test_drops_outside_images(self):
        out = sanitize_plan_html('<img src="https://evil.example/x.png">')
        self.assertNotIn('evil.example', out)

    def test_blocks_javascript_links(self):
        out = sanitize_plan_html('<a href="javascript:alert(1)">Watch tutorial</a>')
        self.assertNotIn('javascript:', out)

    def test_youtube_links_open_safely(self):
        out = sanitize_plan_html(
            '<a href="https://www.youtube.com/results?search_query=how+to+plank" target="_blank">Watch tutorial</a>'
        )
        self.assertIn('href="https://www.youtube.com/results?search_query=how+to+plank"', out)
        self.assertIn('rel="noopener noreferrer"', out)


if __name__ == '__main__':
    unittest.main()
