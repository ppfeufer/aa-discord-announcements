"""
Test cases for the `aa_discord_announcements.helper.discord_webhook` module.
"""

# Standard Library
import re
from unittest.mock import MagicMock, Mock, patch

# Alliance Auth
from allianceauth.authentication.models import User
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements import __version__
from aa_discord_announcements.constants import APP_NAME, GITHUB_URL
from aa_discord_announcements.helper.discord_webhook import (
    get_user_agent,
    send_to_discord_webhook,
)


class TestUserAgent(NoSocketsTestCase):
    """
    Test cases for the `UserAgent` class
    """

    def test_create_useragent(self: "TestUserAgent") -> None:
        """
        Test creating a user agent

        :return:
        :rtype:
        """

        obj = get_user_agent()

        self.assertEqual(first=obj.name, second=APP_NAME)
        self.assertEqual(first=obj.url, second=GITHUB_URL)
        self.assertEqual(first=obj.version, second=__version__)

    def test_useragent_str(self: "TestUserAgent") -> None:
        """
        Test the string representation of the user agent

        :return:
        :rtype:
        """

        obj = get_user_agent()

        self.assertEqual(
            first=str(obj), second=f"{APP_NAME} ({GITHUB_URL}, {__version__})"
        )


class TestSendToDiscordWebhook(NoSocketsTestCase):
    @patch("aa_discord_announcements.helper.discord_webhook.Webhook.execute")
    @patch(
        "aa_discord_announcements.helper.discord_webhook.get_webhook_announcement_context"
    )
    @patch("aa_discord_announcements.helper.discord_webhook.get_user_agent")
    def test_sends_announcement_successfully(
        self: "TestSendToDiscordWebhook",
        mock_get_user_agent: MagicMock,
        mock_get_webhook_announcement_context: MagicMock,
        mock_execute: MagicMock,
    ) -> None:
        mock_get_user_agent.return_value = "TestUserAgent"
        mock_get_webhook_announcement_context.return_value = {
            "content": "Test announcement content"
        }
        mock_user = Mock(spec=User)
        mock_user.profile.main_character.character_name = "William Riker"
        announcement_context = {
            "announcement_channel": {"webhook": "http://example.com/webhook"},
            "announcement_text": "Test announcement",
        }

        send_to_discord_webhook(announcement_context, mock_user)

        expected_content_pattern = re.compile(
            r"Test announcement content\n\n-# _Sent by William Riker @ "
            r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} \(EVE time\)_"
        )
        actual_content = mock_execute.call_args.kwargs["content"]
        self.assertTrue(expected_content_pattern.match(actual_content))
        mock_execute.assert_called_once_with(
            content=actual_content,
            wait_for_response=True,
        )

    @patch("aa_discord_announcements.helper.discord_webhook.Webhook.execute")
    @patch(
        "aa_discord_announcements.helper.discord_webhook.get_webhook_announcement_context"
    )
    @patch("aa_discord_announcements.helper.discord_webhook.get_user_agent")
    def test_handles_missing_webhook_url(
        self: "TestSendToDiscordWebhook",
        mock_get_user_agent: MagicMock,
        mock_get_webhook_announcement_context: MagicMock,
        mock_execute: MagicMock,
    ) -> None:
        mock_get_user_agent.return_value = "TestUserAgent"
        mock_get_webhook_announcement_context.return_value = {
            "content": "Test announcement content"
        }
        mock_user = Mock(spec=User)
        mock_user.profile.main_character.character_name = "William Riker"
        announcement_context = {
            "announcement_channel": {"webhook": None},
            "announcement_text": "Test announcement",
        }

        with self.assertRaises(ValueError):
            send_to_discord_webhook(announcement_context, mock_user)

    @patch("aa_discord_announcements.helper.discord_webhook.Webhook.execute")
    @patch(
        "aa_discord_announcements.helper.discord_webhook.get_webhook_announcement_context"
    )
    @patch("aa_discord_announcements.helper.discord_webhook.get_user_agent")
    def test_handles_empty_announcement_text(
        self: "TestSendToDiscordWebhook",
        mock_get_user_agent: MagicMock,
        mock_get_webhook_announcement_context: MagicMock,
        mock_execute: MagicMock,
    ) -> None:
        mock_get_user_agent.return_value = "TestUserAgent"
        mock_get_webhook_announcement_context.return_value = {"content": ""}
        mock_user = Mock(spec=User)
        mock_user.profile.main_character.character_name = "William Riker"
        announcement_context = {
            "announcement_channel": {"webhook": "http://example.com/webhook"},
            "announcement_text": "",
        }

        send_to_discord_webhook(announcement_context, mock_user)

        actual_content = mock_execute.call_args.kwargs["content"]
        expected_content_pattern = re.compile(
            r"\n\n-# _Sent by William Riker @ "
            r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} \(EVE time\)_"
        )
        self.assertTrue(expected_content_pattern.fullmatch(actual_content))
        mock_execute.assert_called_once_with(
            content=actual_content,
            wait_for_response=True,
        )
