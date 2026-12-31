import unittest

from bot.lib.models.article import Article


class TestArticle(unittest.TestCase):
    def test_is_working(self):
        self.assertArticle(
            Article(
                text="<b>Bold Text</b> Simple Text",
                href="example.org",
                image="image url",
            ),
            """<a href="image url">&#8203;</a><b><a href="example.org">Bold Text</a></b> Simple Text""",
        )

    def test_is_inserting_title(self):
        self.assertArticle(
            Article(
                text="Long article",
                title="You should have read this",
                href="notawebsite.org",
            ),
            '<b><a href="notawebsite.org">You should have read this</a></b>\n\nLong article',
        )

    def test_is_working_good_with_long_text(self):
        article = Article(text="aboba" * 1000)
        assert len(article.text) < 4096
        assert len(article.get_text()) < 4096

    def test_is_matching_b_with_the_same_title(self):
        self.assertArticle(
            Article(
                text="<b>P</b><b>L</b><b>A</b><b>N</b> <b>Plan</b>",
                title="Plan",
                href="good plan url",
            ),
            """<b>P</b><b>L</b><b>A</b><b>N</b> <b><a href="good plan url">Plan</a></b>""",
        )

    def test_where_is_b_but_no_link(self):
        self.assertArticle(
            Article(text="<b>single bold</b>"),
            "<b>single bold</b>",
        )

    def assertArticle(self, article: Article, text: str):
        self.assertEqual(article.get_text(), text.strip())
