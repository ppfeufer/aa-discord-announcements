"""
Tests for forms
"""

# Standard Library
import ast
from pathlib import Path

# Django
from django.utils.functional import Promise
from django.utils.safestring import SafeString

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
import aa_discord_announcements.forms as forms_module
from aa_discord_announcements.forms import (
    _get_discord_markdown_hint_text,
    _get_mandatory_form_label_text,
)


class TestForms(NoSocketsTestCase):
    """
    Test the forms module
    """

    @staticmethod
    def _get_type_checking_node() -> ast.If:
        source_path = Path(__file__).parents[1] / "forms.py"
        module = ast.parse(source=source_path.read_text(encoding="utf-8"))

        for node in ast.walk(module):
            if (
                isinstance(node, ast.If)
                and isinstance(node.test, ast.Name)
                and node.test.id == "TYPE_CHECKING"
            ):
                return node

        raise AssertionError("TYPE_CHECKING block not found in forms.py")

    def test_should_import_promise_when_type_checking_is_enabled(
        self: "TestForms",
    ) -> None:
        node = self._get_type_checking_node()
        namespace = {"TYPE_CHECKING": True}

        exec(
            compile(
                source=ast.Module(body=[node], type_ignores=[]),
                filename="aa_discord_announcements/forms.py",
                mode="exec",
            ),
            namespace,
        )

        self.assertIn(member="Promise", container=namespace)

    def test_should_not_import_promise_when_type_checking_is_disabled(
        self: "TestForms",
    ) -> None:
        node = self._get_type_checking_node()
        namespace = {"TYPE_CHECKING": False}

        exec(
            compile(
                source=ast.Module(body=[node], type_ignores=[]),
                filename="aa_discord_announcements/forms.py",
                mode="exec",
            ),
            namespace,
        )

        self.assertNotIn(member="Promise", container=namespace)

    def test_mandatory_label_includes_text_and_required_marker(
        self: "TestForms",
    ) -> None:
        """
        Test that the mandatory label includes the provided text and the required marker.

        :return:
        """

        result = _get_mandatory_form_label_text("Announcement text")

        self.assertIsInstance(result, SafeString)

        s = str(result)

        self.assertIn("Announcement text", s)
        self.assertIn("form-required-marker", s)
        self.assertIn("form-field-required", s)
        self.assertIn("This field is mandatory", s)
        self.assertIn("*", s)

    def test_mandatory_label_handles_empty_text_gracefully(self: "TestForms") -> None:
        """
        Test that the mandatory label handles empty text gracefully.

        :return:
        """

        result = _get_mandatory_form_label_text("")

        self.assertIsInstance(result, SafeString)

        s = str(result)

        self.assertIn("form-field-required", s)
        self.assertIn("form-required-marker", s)
        self.assertIn("This field is mandatory", s)

    def test_mandatory_label_preserves_html_in_text_when_provided(
        self: "TestForms",
    ) -> None:
        """
        Test that the mandatory label preserves HTML in the provided text.

        :return:
        """

        html_text = "<strong>Important</strong>"
        result = _get_mandatory_form_label_text(html_text)
        s = str(result)

        # mark_safe is expected so provided HTML appears unescaped
        self.assertIn(html_text, s)
        self.assertIn("form-required-marker", s)

    def test_mandatory_label_accepts_non_string_input_and_converts_to_string(
        self: "TestForms",
    ) -> None:
        """
        Test that the mandatory label accepts non-string input and converts it to a string.

        :return:
        """

        result = _get_mandatory_form_label_text(123)
        s = str(result)

        self.assertIn("123", s)
        self.assertIn("form-required-marker", s)

    def test_discord_markdown_hint_contains_hint_and_link(self: "TestForms") -> None:
        """
        Test that the Discord Markdown hint contains the expected hint text and link.

        :return:
        """

        result = _get_discord_markdown_hint_text()
        s = str(result)

        self.assertIn("Hint: You can use", s)
        self.assertIn("Discord Markdown", s)
        self.assertIn('href="', s)
        self.assertIn("support.discord.com", s)
        self.assertIn('target="_blank"', s)
        self.assertIn('rel="noopener noreferer"', s)

    def test_discord_markdown_hint_is_lazy_and_evaluates_to_string(
        self: "TestForms",
    ) -> None:
        """
        Test that the Discord Markdown hint is a lazy object and evaluates to a string when converted.

        :return:
        """

        result = _get_discord_markdown_hint_text()
        s1 = str(result)
        s2 = f"{result}"

        self.assertEqual(s1, s2)
        self.assertIsInstance(s1, str)
        self.assertIsInstance(result, Promise)

    def test_lazy_modules_list_contains_functional(self: "TestForms") -> None:
        """
        Test that the __lazy_modules__ list in the forms module contains 'django.utils.functional'.

        :return:
        """

        self.assertIn(
            "django.utils.functional", getattr(forms_module, "__lazy_modules__", [])
        )
