from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.buttons = []
        self.images = []
        self.nav_labels = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs)
        if tag == "button":
            self.buttons.append(attrs)
        if tag == "img":
            self.images.append(attrs)
        if tag == "nav":
            self.nav_labels.append(attrs.get("aria-label"))


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = SiteParser()
        cls.page.feed(HTML)
        cls.page.close()

    def test_document_landmarks_and_language(self):
        self.assertRegex(HTML, r'<html\s+lang="pt-BR"')
        self.assertIn('<main id="main-content">', HTML)
        self.assertIn('href="#main-content"', HTML)
        self.assertEqual(self.page.nav_labels, ["Navegação principal", "Navegação móvel"])
        self.assertEqual(self.page.ids.count("main-content"), 1)

    def test_all_fragment_links_resolve_and_no_placeholder_links(self):
        ids = set(self.page.ids)
        for attrs in self.page.links:
            href = attrs.get("href", "")
            self.assertNotIn(href, ("", "#"), f"link sem destino real: {attrs}")
            if href.startswith("#"):
                self.assertIn(href[1:], ids, f"fragmento não encontrado: {href}")

    def test_mobile_menu_has_accessible_controls_and_behaviors(self):
        toggles = [b for b in self.page.buttons if "menu-toggle" in b.get("class", "")]
        self.assertEqual(len(toggles), 1)
        button = toggles[0]
        self.assertEqual(button.get("type"), "button")
        self.assertEqual(button.get("aria-expanded"), "false")
        self.assertEqual(button.get("aria-controls"), "mobile-navigation")
        self.assertIn('id="mobile-navigation"', HTML)
        self.assertIn('menu.hidden = !open', HTML)
        self.assertIn("event.key === 'Escape'", HTML)
        self.assertIn("!event.target.closest('.site-header')", HTML)
        self.assertIn("event.target.closest('a')", HTML)
        self.assertIn("toggle.focus()", HTML)
        self.assertIn("mobileBreakpoint.addEventListener('change'", HTML)

    def test_accessibility_focus_reduced_motion_and_responsive_styles(self):
        self.assertIn(":focus-visible", HTML)
        self.assertIn("prefers-reduced-motion: reduce", HTML)
        self.assertIn("@media (max-width: 760px)", HTML)
        self.assertIn('aria-labelledby="page-title"', HTML)

    def test_existing_brand_art_is_kept_and_referenced(self):
        expected = {"2Uni.jpeg", "2uni-text-ultra-clean.png", "2uni-text-footer.png", "2uni-unicorns.png"}
        for name in expected:
            self.assertTrue((ROOT / name).is_file(), name)
            self.assertIn(name, HTML)
        for image in self.page.images:
            self.assertTrue(image.get("alt") is not None, f"imagem sem alt: {image}")

    def test_unverified_commercial_content_and_fake_social_links_are_absent(self):
        self.assertNotIn("testimonial", HTML.lower())
        self.assertNotIn("whatsapp", HTML.lower())
        self.assertNotIn("instagram.com", HTML.lower())
        self.assertNotRegex(HTML, r"href=\"https?://(?:www\.)?(?:facebook|pinterest)\.[^\"]*\"\s+class=\"social")
        for invented_name in ("Marina Silva", "Carlos Oliveira", "Ana Beatriz"):
            self.assertNotIn(invented_name, HTML)
        for invented_term in ("Coleção Unicórnio", "Delícias das Fadas", "Tesouros dos Elfos"):
            self.assertNotIn(invented_term, HTML)
        self.assertIn("não recebe pedidos", HTML)
        self.assertIn("preços", HTML)

    def test_script_has_balanced_script_tags(self):
        self.assertEqual(len(re.findall(r"<script(?:\s|>)", HTML)), 1)
        self.assertEqual(HTML.count("</script>"), 1)


if __name__ == "__main__":
    unittest.main()
