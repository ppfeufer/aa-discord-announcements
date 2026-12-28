# Standard Library
from unittest.mock import MagicMock, patch

# Alliance Auth
from allianceauth.groupmanagement.models import Group
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements.helper.announcement_context import (
    get_announcement_context_from_form_data,
    get_webhook_announcement_context,
)
from aa_discord_announcements.models import PingTarget, Webhook


class TestAnnouncementContext(NoSocketsTestCase):
    """
    Test the get_announcement_context_from_form_data function
    """

    def setUp(self: "TestAnnouncementContext") -> None:
        super().setUp()
        self.group = Group.objects.create(name="Starfleet Officers")

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_handles_false_announcement_target(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test that a False announcement target is ignored.

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": False,
            "announcement_channel": 1,
            "announcement_text": "Test announcement",
        }

        mock_get_webhook.return_value.url = "http://example.com/webhook"

        context = get_announcement_context_from_form_data(form_data=form_data)

        mock_get_ping_target.assert_not_called()
        self.assertIsNone(obj=context["announcement_target"]["group_id"])
        self.assertIsNone(obj=context["announcement_target"]["group_name"])
        self.assertEqual(
            first=context["announcement_target"]["at_mention"],
            second="",
        )
        self.assertEqual(
            first=context["announcement_channel"]["webhook"],
            second="http://example.com/webhook",
        )
        self.assertEqual(
            first=context["announcement_text"],
            second="Test announcement",
        )

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_handles_false_announcement_channel(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test that a False announcement channel is ignored.

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": "@here",
            "announcement_channel": False,
            "announcement_text": "Test announcement",
        }

        context = get_announcement_context_from_form_data(form_data=form_data)

        mock_get_ping_target.assert_not_called()
        mock_get_webhook.assert_not_called()
        self.assertEqual(
            first=context["announcement_target"]["at_mention"],
            second="@here",
        )
        self.assertIsNone(obj=context["announcement_channel"]["webhook"])
        self.assertEqual(
            first=context["announcement_text"],
            second="Test announcement",
        )

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_gets_announcement_context_with_here_mention(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test the get_announcement_context_from_form_data function with @here mention

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": "@here",
            "announcement_channel": 1,
            "announcement_text": "Test announcement",
        }

        mock_get_webhook.return_value.url = "http://example.com/webhook"
        context = get_announcement_context_from_form_data(form_data)

        self.assertEqual(context["announcement_target"]["at_mention"], "@here")
        self.assertEqual(
            context["announcement_channel"]["webhook"], "http://example.com/webhook"
        )
        self.assertEqual(context["announcement_text"], "Test announcement")

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_gets_announcement_context_with_custom_target(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test the get_announcement_context_from_form_data function with a custom ping target

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": self.group,
            "announcement_channel": 1,
            "announcement_text": "Test announcement",
        }

        mock_get_ping_target.return_value = PingTarget(
            discord_id="123456789", name=self.group
        )
        mock_get_webhook.return_value.url = "http://example.com/webhook"

        context = get_announcement_context_from_form_data(form_data)

        self.assertEqual(context["announcement_target"]["group_id"], 123456789)
        self.assertEqual(context["announcement_target"]["group_name"], self.group.name)
        self.assertEqual(
            context["announcement_target"]["at_mention"], f"@{self.group.name}"
        )
        self.assertEqual(
            context["announcement_channel"]["webhook"], "http://example.com/webhook"
        )
        self.assertEqual(context["announcement_text"], "Test announcement")

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_handles_nonexistent_custom_target(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test the get_announcement_context_from_form_data function with a nonexistent custom target

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": "nonexistent",
            "announcement_channel": 1,
            "announcement_text": "Test announcement",
        }

        mock_get_ping_target.side_effect = PingTarget.DoesNotExist
        mock_get_webhook.return_value.url = "http://example.com/webhook"

        context = get_announcement_context_from_form_data(form_data)

        self.assertIsNone(context["announcement_target"]["group_id"])
        self.assertIsNone(context["announcement_target"]["group_name"])
        self.assertEqual(context["announcement_target"]["at_mention"], "")
        self.assertEqual(
            context["announcement_channel"]["webhook"], "http://example.com/webhook"
        )
        self.assertEqual(context["announcement_text"], "Test announcement")

    @patch("aa_discord_announcements.models.PingTarget.objects.get")
    @patch("aa_discord_announcements.models.Webhook.objects.get")
    def test_handles_nonexistent_webhook(
        self: "TestAnnouncementContext",
        mock_get_webhook: MagicMock,
        mock_get_ping_target: MagicMock,
    ) -> None:
        """
        Test the get_announcement_context_from_form_data function with a nonexistent webhook

        :param mock_get_webhook:
        :type mock_get_webhook:
        :param mock_get_ping_target:
        :type mock_get_ping_target:
        :return:
        :rtype:
        """

        form_data = {
            "announcement_target": "@here",
            "announcement_channel": "nonexistent",
            "announcement_text": "Test announcement",
        }

        mock_get_webhook.side_effect = Webhook.DoesNotExist

        context = get_announcement_context_from_form_data(form_data)

        self.assertEqual(context["announcement_target"]["at_mention"], "@here")
        self.assertIsNone(context["announcement_channel"]["webhook"])
        self.assertEqual(context["announcement_text"], "Test announcement")


class TestWebhookAnnouncementContext(NoSocketsTestCase):
    """
    Test the get_webhook_announcement_context function
    """

    def test_returns_correct_context_with_group_id(
        self: "TestWebhookAnnouncementContext",
    ) -> None:
        """
        Test the get_webhook_announcement_context function with a group ID

        :return:
        :rtype:
        """

        announcement_context = {
            "announcement_target": {"group_id": 123456789},
            "announcement_text": "Test announcement",
        }

        result = get_webhook_announcement_context(announcement_context)

        self.assertEqual(result["content"], "<@&123456789>\n\nTest announcement")

    def test_returns_correct_context_with_at_here(
        self: "TestWebhookAnnouncementContext",
    ) -> None:
        """
        Test the get_webhook_announcement_context function with an @here mention

        :return:
        :rtype:
        """

        announcement_context = {
            "announcement_target": {"group_id": None, "at_mention": "@here"},
            "announcement_text": "Test announcement",
        }

        result = get_webhook_announcement_context(announcement_context)

        self.assertEqual(result["content"], "@here\n\nTest announcement")

    def test_handles_empty_announcement_text(
        self: "TestWebhookAnnouncementContext",
    ) -> None:
        """
        Test the get_webhook_announcement_context function with an empty announcement text

        :return:
        :rtype:
        """

        announcement_context = {
            "announcement_target": {"group_id": 123456789, "at_mention": ""},
            "announcement_text": "",
        }

        result = get_webhook_announcement_context(announcement_context)

        self.assertEqual(result["content"], "<@&123456789>")

    def test_handles_empty_announcement_target(
        self: "TestWebhookAnnouncementContext",
    ) -> None:
        """
        Test the get_webhook_announcement_context function with an empty announcement target

        :return:
        :rtype:
        """

        announcement_context = {
            "announcement_target": {"group_id": None, "at_mention": ""},
            "announcement_text": "Test announcement",
        }

        result = get_webhook_announcement_context(announcement_context)

        self.assertEqual(result["content"], "\n\nTest announcement")

    def test_handles_empty_context(self: "TestWebhookAnnouncementContext") -> None:
        """
        Test the get_webhook_announcement_context function with an empty context

        :return:
        :rtype:
        """

        announcement_context = {
            "announcement_target": {"group_id": None, "at_mention": ""},
            "announcement_text": "",
        }

        result = get_webhook_announcement_context(announcement_context)

        self.assertEqual(result["content"], "")
