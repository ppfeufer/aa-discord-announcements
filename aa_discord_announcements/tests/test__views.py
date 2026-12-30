"""
Test cases for the views in the aa_discord_announcements Django app.
"""

# Standard Library
import importlib
import json
import sys
import typing
from http import HTTPStatus
from unittest.mock import MagicMock, patch

# Django
from django.test import RequestFactory
from django.urls import reverse

# Alliance Auth
from allianceauth.groupmanagement.models import Group
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA Discord Announcements
from aa_discord_announcements import __title__
from aa_discord_announcements.forms import AnnouncementForm
from aa_discord_announcements.models import Webhook
from aa_discord_announcements.tests.fixtures.randomise import random_id
from aa_discord_announcements.views import ajax_create_announcement


class TestIndexView(NoSocketsTestCase):
    """
    Test the index view of the aa_discord_announcements app.
    """

    def setUp(self: "TestIndexView") -> None:
        super().setUp()
        self.group = Group.objects.create(name="Starfleet Officers")
        self.user_no_access = AuthUtils.create_user(
            username="William Riker",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=self.user_no_access,
            name="William Riker",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_with_access = AuthUtils.create_user(
            username="Jean-Luc Picard",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=self.user_with_access,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_with_access = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(
                    perm="aa_discord_announcements.basic_access"
                )
            ],
            user=self.user_with_access,
        )

    def test_index_redirects_for_unauthenticated_users(self: "TestIndexView") -> None:
        """
        Test that unauthenticated users are redirected when accessing the index view.

        :return:
        """

        res = self.client.get(path=reverse(viewname="aa_discord_announcements:index"))

        self.assertEqual(first=res.status_code, second=HTTPStatus.FOUND)

    def test_index_redirects_for_users_without_permission(
        self: "TestIndexView",
    ) -> None:
        """
        Test that users without the required permission receive 403.

        :return:
        """

        self.client.force_login(user=self.user_no_access)

        res = self.client.get(path=reverse(viewname="aa_discord_announcements:index"))

        self.assertEqual(first=res.status_code, second=HTTPStatus.FORBIDDEN)

    def test_index_renders_with_expected_context_when_no_webhooks(
        self: "TestIndexView",
    ) -> None:
        """
        Test that the index view renders correctly with the expected context when there are no webhooks configured.

        :return:
        """

        self.client.force_login(user=self.user_with_access)

        res = self.client.get(path=reverse(viewname="aa_discord_announcements:index"))

        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)
        self.assertIn(member="form", container=res.context)
        self.assertEqual(first=res.context["form"], second=AnnouncementForm)
        self.assertIn(member="main_character", container=res.context)
        self.assertEqual(
            first=res.context["main_character"],
            second=self.user_with_access.profile.main_character,
        )
        self.assertIn(member="webhooks_configured", container=res.context)
        self.assertFalse(expr=res.context["webhooks_configured"])
        self.assertIn(member="title", container=res.context)
        self.assertEqual(first=res.context["title"], second=__title__)

    def test_index_reports_webhooks_configured_when_unrestricted_enabled_webhook_exists(
        self: "TestIndexView",
    ) -> None:
        """
        Test that the index view reports webhooks as configured when there is an unrestricted enabled webhook.

        :return:
        """

        Webhook.objects.create(
            name="announce", url="https://discord.com/api/webhooks/1/a", is_enabled=True
        )

        self.client.force_login(user=self.user_with_access)

        res = self.client.get(path=reverse(viewname="aa_discord_announcements:index"))

        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)
        self.assertTrue(expr=res.context["webhooks_configured"])

    def test_index_reports_webhooks_configured_when_restricted_to_users_group(
        self: "TestIndexView",
    ) -> None:
        """
        Test that the index view reports webhooks as configured when there is a webhook restricted to the user's group.

        :return:
        """

        webhook = Webhook.objects.create(
            name="private", url="https://discord.com/api/webhooks/2/b", is_enabled=True
        )
        webhook.restricted_to_group.add(self.group)

        # ensure user is member of group
        self.user_with_access.groups.add(self.group)
        self.client.force_login(user=self.user_with_access)

        res = self.client.get(path=reverse(viewname="aa_discord_announcements:index"))

        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)
        self.assertTrue(expr=res.context["webhooks_configured"])


class TestAjaxCalls(NoSocketsTestCase):
    """
    Test access to ajax calls
    """

    def setUp(self: "TestAjaxCalls") -> None:
        """
        Setup
        """
        super().setUp()
        self.factory = RequestFactory()
        self.group = Group.objects.create(name="Starfleet Officers")
        self.user_1001 = AuthUtils.create_user(
            username="William Riker",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=self.user_1001,
            name="William Riker",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_1002 = AuthUtils.create_user(
            username="Jean-Luc Picard",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=self.user_1002,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_1002 = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(
                    perm="aa_discord_announcements.basic_access"
                )
            ],
            user=self.user_1002,
        )

    def test_ajax_get_announcement_targets_no_access(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to get announcement targets available for the current user without access to it

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1001)

        # when
        res = self.client.get(
            path=reverse(
                viewname="aa_discord_announcements:ajax_get_announcement_targets"
            )
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.FORBIDDEN)

    def test_ajax_get_announcement_targets_general(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to get announcement targets available for the current user

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1002)

        # when
        res = self.client.get(
            path=reverse(
                viewname="aa_discord_announcements:ajax_get_announcement_targets"
            )
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)

    def test_ajax_get_webhooks_no_access(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to get webhooks available for the current user without access to it

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1001)

        # when
        res = self.client.get(
            path=reverse(viewname="aa_discord_announcements:ajax_get_webhooks")
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.FORBIDDEN)

    def test_ajax_get_webhooks_general(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to get webhooks available for the current user

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1002)

        # when
        res = self.client.get(
            path=reverse(viewname="aa_discord_announcements:ajax_get_webhooks")
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)

    def test_ajax_create_announcement_no_access(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to create an announcement is not available for a user without access to it

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1001)

        # when
        res = self.client.get(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement")
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.FORBIDDEN)

    def test_ajax_create_announcement_general(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to create an announcement is available for the current user

        :return:
        :rtype:
        """

        # given
        self.client.force_login(user=self.user_1002)

        # when
        res = self.client.get(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement")
        )

        # then
        self.assertEqual(first=res.status_code, second=HTTPStatus.OK)

    @patch("aa_discord_announcements.views.get_announcement_context_from_form_data")
    @patch("aa_discord_announcements.views.send_to_discord_webhook")
    def test_creates_announcement_successfully_with_webhook(
        self: "TestAjaxCalls",
        mock_send_to_discord_webhook: MagicMock,
        mock_get_announcement_context: MagicMock,
    ) -> None:
        """
        Test ajax call to create an announcement is successful with a webhook

        :param mock_send_to_discord_webhook:
        :type mock_send_to_discord_webhook:
        :param mock_get_announcement_context:
        :type mock_get_announcement_context:
        :return:
        :rtype:
        """

        mock_get_announcement_context.return_value = {
            "announcement_target": {
                "group_id": None,
                "group_name": None,
                "at_mention": "@here",
            },
            "announcement_channel": {"webhook": True},
            "announcement_text": "Borg to fight!",
        }

        self.client.force_login(user=self.user_1002)

        form_data = json.dumps(
            {
                "announcement_target": "@here",
                "announcement_channel": "1",
                "announcement_text": "Borg to fight!",
            }
        )
        response = self.client.post(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement"),
            data=form_data,
            content_type="application/json",
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertTemplateUsed(
            response=response,
            template_name="aa_discord_announcements/partials/announcement/copy-paste-text.html",
        )
        self.assertContains(response=response, text="@here")
        self.assertContains(response=response, text="Borg to fight!")

        mock_send_to_discord_webhook.assert_called_once()

    @patch("aa_discord_announcements.views.get_announcement_context_from_form_data")
    @patch("aa_discord_announcements.views.send_to_discord_webhook")
    def test_creates_announcement_successfully_without_webhook(
        self: "TestAjaxCalls",
        mock_send_to_discord_webhook: MagicMock,
        mock_get_announcement_context: MagicMock,
    ) -> None:
        """
        Test ajax call to create an announcement is successful without a webhook

        :param mock_send_to_discord_webhook:
        :type mock_send_to_discord_webhook:
        :param mock_get_announcement_context:
        :type mock_get_announcement_context:
        :return:
        :rtype:
        """

        mock_get_announcement_context.return_value = {
            "announcement_target": {
                "group_id": None,
                "group_name": None,
                "at_mention": "@here",
            },
            "announcement_channel": {"webhook": False},
            "announcement_text": "Borg to fight!",
        }

        self.client.force_login(user=self.user_1002)

        form_data = json.dumps(
            {
                "announcement_target": "@here",
                "announcement_channel": "1",
                "announcement_text": "Borg to fight!",
            }
        )
        response = self.client.post(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement"),
            data=form_data,
            content_type="application/json",
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertTemplateUsed(
            response=response,
            template_name="aa_discord_announcements/partials/announcement/copy-paste-text.html",
        )
        self.assertContains(response=response, text="@here")
        self.assertContains(response=response, text="Borg to fight!")

        mock_send_to_discord_webhook.assert_not_called()

    def test_form_invalid_returns_error(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to create an announcement returns an error if the form is invalid

        :return:
        :rtype:
        """

        request = self.factory.post(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement"),
            data=json.dumps(
                {
                    "announcement_target": "800432143549333504",
                    "announcement_channel": "1",
                }
            ),
            content_type="application/json",
        )
        request.user = self.user_1002

        response = ajax_create_announcement(request)

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertFalse(expr=json.loads(response.content)["success"])
        self.assertEqual(
            first=json.loads(response.content)["message"],
            second="Form invalid. Please check your input.",
        )

    def test_no_form_data_submitted_returns_error(self: "TestAjaxCalls") -> None:
        """
        Test ajax call to create an announcement returns an error if no form data is submitted

        :return:
        :rtype:
        """

        request = self.factory.get(
            path=reverse(viewname="aa_discord_announcements:ajax_create_announcement"),
            content_type="application/json",
        )
        request.user = self.user_1002

        response = ajax_create_announcement(request)

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        self.assertFalse(expr=json.loads(response.content)["success"])
        self.assertEqual(
            first=json.loads(response.content)["message"],
            second="No form data submitted.",
        )


class TestViewsModuleImportBehavior(NoSocketsTestCase):
    """
    Test the import behavior of the views module, specifically regarding lazy imports and type checking.
    """

    def test_lazy_modules_contains_wsgi_handler(
        self: "TestViewsModuleImportBehavior",
    ) -> None:
        """
        Test that the __lazy_modules__ list in the views module contains 'django.core.handlers.wsgi'.

        :return:
        """

        # AA Discord Announcements
        import aa_discord_announcements.views as views_module

        self.assertIn(
            member="django.core.handlers.wsgi",
            container=getattr(views_module, "__lazy_modules__", []),
        )

    def test_importing_does_not_define_WSGIRequest_by_default(
        self: "TestViewsModuleImportBehavior",
    ) -> None:
        """
        Test that importing the views module does not define WSGIRequest in its namespace by default.

        :return:
        """

        # AA Discord Announcements
        import aa_discord_announcements.views as views_module

        self.assertNotIn(member="WSGIRequest", container=dir(views_module))

    def test_when_type_checking_true_imports_WSGIRequest(
        self: "TestViewsModuleImportBehavior",
    ) -> None:
        """
        Test that when typing.TYPE_CHECKING is True, importing the views module defines WSGIRequest in its namespace.

        :return:
        """

        mod_name = "aa_discord_announcements.views"
        orig_flag = typing.TYPE_CHECKING

        try:
            typing.TYPE_CHECKING = True
            if mod_name in sys.modules:
                del sys.modules[mod_name]

            try:
                mod = importlib.import_module(name=mod_name)
            except Exception as e:
                self.skipTest(
                    reason=f"Skipping because import under TYPE_CHECKING failed: {e}"
                )

            self.assertIn(member="WSGIRequest", container=dir(mod))
        finally:
            typing.TYPE_CHECKING = orig_flag

            if mod_name in sys.modules:
                del sys.modules[mod_name]

            importlib.import_module(name=mod_name)
