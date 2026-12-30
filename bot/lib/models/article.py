from typing import Any

from pydantic import BaseModel
from selectolax.lexbor import LexborHTMLParser

from ..unite import unite
from ..is_test_session import is_test_session

B = lambda x: f"<b>{x}</b>"
A = lambda x, y: f'<a href="{y}">{x}</a>'
to_tag = lambda x: LexborHTMLParser(x, is_fragment=True).root


if is_test_session:
    hide_link = lambda x: A("&#8203;", x)
else:
    from aiogram.utils.markdown import hide_link


class Article(BaseModel):
    text: str
    format_schema: str = "{}"
    title: str | None = None
    image: str | None = None
    href: str | None = None

    keyboard: Any = None
    parse_mode: str | None = "HTML"
    disable_web_page_preview: bool = False

    force_format: bool = False
    force_add_title: bool = False

    params: Any = None

    def __post_init__(self):
        if self.force_format:
            self.text = "\n\n".join(
                list(
                    filter(
                        lambda x: x.strip() != "",
                        self.text.splitlines(),
                    )
                )
            )

        if len(self.text) >= 4096:
            self.text = self.text[:4094] + "…"

    def get_text(self) -> str:
        return self.format_schema.format(
            unite(
                hide_link(self.image) if self.image else "",
                self.bold2link(self.text).replace("&nbsp;", " "),
                separator=""
            )
        )

    def bold2link(self, text: str) -> str:
        if self.href is None:
            return text

        sel = LexborHTMLParser(text).css_first("body")
        html = sel.inner_html or ""

        b = sel.css("b, strong")

        if self.title and html.startswith(self.title):
            return self.bold2link(
                B(self.title) + html.removeprefix(self.title)
            )

        for tag in b:
            if self.title and tag.text() == self.title:
                tag.replace_with(
                    to_tag(
                        B(A(self.title, self.href))
                    )
                )
                return sel.inner_html

        if (
            len(b) == 0 or self.force_add_title
        ) and self.title:
            html = html.replace(" – ", " — ")
            self.force_add_title = False

            if html.split(" — ", maxsplit=1)[0] == self.title:
                return self.bold2link(
                    html.replace(
                        f"{self.title} — ",
                        f"{B(self.title)} — ",
                    )
                )
            else:
                return self.bold2link(
                    f"{B(self.title)}\n\n{html}"
                )

        if len(b) > 0:
            b[0].replace_with(
                to_tag(
                    B(A(b[0].inner_html, self.href))
                )
            )
            return sel.inner_html

        return text
