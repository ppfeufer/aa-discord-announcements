# Standard Library
from unittest.mock import MagicMock, patch

# Django
from django.contrib import admin

# Alliance Auth
from allianceauth.groupmanagement.models import Group
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements.admin import PingTargetAdmin, WebhookAdmin
from aa_discord_announcements.models import PingTarget, Webhook


class TestPingTargetAdmin(NoSocketsTestCase):
    """
    Test the PingTargetAdmin class
    """

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_correct_name(
        self: "TestPingTargetAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that the name is displayed correctly in the admin

        :param mock_get_discord_group_info:
        :type mock_get_discord_group_info:
        :return:
        :rtype:
        """

        group = Group.objects.create(name="Starfleet Command")
        ping_target = PingTarget.objects.create(name=group)
        admin_instance = PingTargetAdmin(PingTarget, admin.site)

        self.assertEqual(admin_instance._name(ping_target), "Starfleet Command")

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_correct_group_restrictions(
        self: "TestPingTargetAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that the group restrictions are displayed correctly in the admin

        :return:
        :rtype:
        """

        group1 = Group.objects.create(name="Starfleet Command")
        group2 = Group.objects.create(name="Klingon High Council")
        ping_target = PingTarget.objects.create(name=group1)
        ping_target.restricted_to_group.add(group2)
        admin_instance = PingTargetAdmin(PingTarget, admin.site)

        self.assertEqual(
            admin_instance._restricted_to_group(ping_target), "Klingon High Council"
        )

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_no_group_restrictions_when_none(
        self: "TestPingTargetAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that no group restrictions are displayed when there are none

        :return:
        :rtype:
        """

        group = Group.objects.create(name="Starfleet Command")
        ping_target = PingTarget.objects.create(name=group)
        admin_instance = PingTargetAdmin(PingTarget, admin.site)

        self.assertIsNone(admin_instance._restricted_to_group(ping_target))


class TestWebhookAdmin(NoSocketsTestCase):
    """
    Test the WebhookAdmin class
    """

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_correct_name(
        self: "TestWebhookAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that the name is displayed correctly in the admin

        :param mock_get_discord_group_info:
        :type mock_get_discord_group_info:
        :return:
        :rtype:
        """

        group = Group.objects.create(name="Starfleet Command")
        webhook = Webhook.objects.create(
            name="Test Webhook", url="https://discord.com/api/webhooks/123456/abcdef"
        )
        webhook.restricted_to_group.set([group])
        admin_instance = WebhookAdmin(Webhook, admin.site)

        self.assertEqual(admin_instance._name(webhook), "Test Webhook")

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_correct_url(
        self: "TestWebhookAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that the URL is displayed correctly in the admin

        :param mock_get_discord_group_info:
        :type mock_get_discord_group_info:
        :return:
        :rtype:
        """

        group = Group.objects.create(name="Starfleet Command")
        webhook = Webhook.objects.create(
            name="Test Webhook", url="https://discord.com/api/webhooks/123456/abcdef"
        )
        webhook.restricted_to_group.set([group])
        admin_instance = WebhookAdmin(Webhook, admin.site)

        self.assertEqual(
            admin_instance._url(webhook),
            "https://discord.com/api/webhooks/123456/abcdef",
        )

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_correct_group_restrictions(
        self: "TestWebhookAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that the group restrictions are displayed correctly in the admin

        :param mock_get_discord_group_info:
        :type mock_get_discord_group_info:
        :return:
        :rtype:
        """

        group1 = Group.objects.create(name="Starfleet Command")
        group2 = Group.objects.create(name="Klingon High Council")
        webhook = Webhook.objects.create(
            name="Test Webhook",
            url="https://discord.com/api/webhooks/123456/abcdef",
        )
        webhook.restricted_to_group.add(group1, group2)
        admin_instance = WebhookAdmin(Webhook, admin.site)

        restricted_groups = admin_instance._restricted_to_group(webhook).split(", ")
        self.assertCountEqual(
            first=restricted_groups,
            second=["Starfleet Command", "Klingon High Council"],
        )

    @patch(
        "aa_discord_announcements.models._get_discord_group_info",
        return_value={"id": "123456789"},
    )
    def test_displays_no_group_restrictions_when_none(
        self: "TestWebhookAdmin", mock_get_discord_group_info: MagicMock
    ) -> None:
        """
        Test that no group restrictions are displayed when there are none

        :param mock_get_discord_group_info:
        :type mock_get_discord_group_info:
        :return:
        :rtype:
        """

        webhook = Webhook.objects.create(
            name="Test Webhook",
            url="https://discord.com/api/webhooks/123456/abcdef",
        )
        admin_instance = WebhookAdmin(Webhook, admin.site)

        self.assertIsNone(admin_instance._restricted_to_group(webhook))
