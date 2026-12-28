"""
Test checks for installed modules we might use
"""

# Django
from django.test import modify_settings

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements.app_settings import discord_service_installed


class TestModulesInstalled(NoSocketsTestCase):
    """
    Test for installed modules
    """

    @modify_settings(INSTALLED_APPS={"remove": "allianceauth.services.modules.discord"})
    def test_for_discord_service_installed_when_not_installed(
        self: "TestModulesInstalled",
    ) -> None:
        """
        Test for discord_service_installed when it is not
        :return:
        """

        self.assertFalse(expr=discord_service_installed())

    @modify_settings(INSTALLED_APPS={"append": "allianceauth.services.modules.discord"})
    def test_for_discord_service_installed_when_installed(
        self: "TestModulesInstalled",
    ) -> None:
        """
        Test for discord_service_installed when it is installed
        :return:
        """

        self.assertTrue(expr=discord_service_installed())
