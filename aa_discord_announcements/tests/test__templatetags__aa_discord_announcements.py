"""
Test template tags for Alliance Auth Discord Announcements
"""

# Standard Library
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

# Django
from django.test import override_settings

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements.templatetags.aa_discord_announcements import (
    discord_announcements_sri,
)


class TestDiscordAnnouncementsSri(NoSocketsTestCase):
    """
    Test the discord_announcements_sri template tag
    """

    @patch("aa_discord_announcements.templatetags." "aa_discord_announcements.sri")
    def test_uses_sri_attrs_when_available(self, mock_sri) -> None:
        """
        Test the django-sri >= 1 sri_attrs branch
        """

        mock_sri.sri_attrs.return_value = (
            'integrity="sha384-test" crossorigin="anonymous"'
        )

        result = discord_announcements_sri(path="css/aa-discord-announcements.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri.sri_attrs.assert_called_once_with(
            "css/aa-discord-announcements.min.css"
        )

    @override_settings(USE_SRI=False)
    @patch(
        "aa_discord_announcements.templatetags." "aa_discord_announcements.sri",
        new=SimpleNamespace(),
    )
    def test_returns_empty_when_sri_disabled(self) -> None:
        """
        Test the legacy branch with SRI disabled
        """

        result = discord_announcements_sri(path="css/aa-discord-announcements.min.css")

        self.assertEqual(first=result, second="")

    @override_settings(USE_SRI=True)
    @patch("aa_discord_announcements.templatetags." "aa_discord_announcements.flatatt")
    def test_returns_integrity_attributes_when_sri_enabled(self, mock_flatatt) -> None:
        """
        Test the legacy branch with SRI enabled
        """

        mock_flatatt.return_value = 'integrity="sha384-test" crossorigin="anonymous"'
        mock_sri_integrity_static = MagicMock(return_value="sha384-test")
        legacy_sri = SimpleNamespace(sri_integrity_static=mock_sri_integrity_static)

        with patch(
            "aa_discord_announcements.templatetags." "aa_discord_announcements.sri",
            new=legacy_sri,
        ):
            result = discord_announcements_sri(
                path="css/aa-discord-announcements.min.css"
            )

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri_integrity_static.assert_called_once_with(
            "css/aa-discord-announcements.min.css"
        )
        mock_flatatt.assert_called_once_with(
            {"integrity": "sha384-test", "crossorigin": "anonymous"}
        )
