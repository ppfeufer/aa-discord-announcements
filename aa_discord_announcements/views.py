"""
The views
"""

__lazy_modules__ = ["django.core.handlers.wsgi"]

# Standard Library
import json
from typing import TYPE_CHECKING

# Django
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.utils.translation import gettext_lazy as _

# Alliance Auth
from allianceauth.services.hooks import get_extension_logger

# AA Discord Announcements
from aa_discord_announcements import __title__
from aa_discord_announcements.forms import AnnouncementForm
from aa_discord_announcements.helper.announcement_context import (
    get_announcement_context_from_form_data,
)
from aa_discord_announcements.helper.discord_webhook import send_to_discord_webhook
from aa_discord_announcements.models import PingTarget, Webhook
from aa_discord_announcements.providers.applogger import AppLogger

logger = AppLogger(my_logger=get_extension_logger(name=__name__))

if TYPE_CHECKING:
    # Django
    from django.core.handlers.wsgi import WSGIRequest


@login_required
@permission_required(
    perm="aa_discord_announcements.basic_access",
    raise_exception=True,
)
def index(request: "WSGIRequest") -> HttpResponse:
    """
    Index view
    """

    logger.info("Discord Announcements view called by user %s", request.user)

    context = {
        "title": __title__,
        "webhooks_configured": Webhook.objects.filter(
            Q(restricted_to_group__in=request.user.groups.all())
            | Q(restricted_to_group__isnull=True),
            is_enabled=True,
        ).exists(),
        "main_character": request.user.profile.main_character,
        "form": AnnouncementForm,
    }

    return render(
        request=request,
        template_name="aa_discord_announcements/index.html",
        context=context,
    )


@login_required
@permission_required(
    perm="aa_discord_announcements.basic_access",
    raise_exception=True,
)
def ajax_get_announcement_targets(request: "WSGIRequest") -> HttpResponse:
    """
    Get announcement targets for the current user
    :param request:
    :return:
    """

    logger.info("Getting announcement targets for user %s", request.user)

    additional_discord_announcement_targets = (
        PingTarget.objects.filter(
            Q(restricted_to_group__in=request.user.groups.all())
            | Q(restricted_to_group__isnull=True),
            is_enabled=True,
        )
        .distinct()
        .order_by("name")
    )

    return render(
        request=request,
        template_name="aa_discord_announcements/partials/form/segments/announcement-targets.html",
        context={"announcement_targets": additional_discord_announcement_targets},
    )


@login_required
@permission_required(
    perm="aa_discord_announcements.basic_access",
    raise_exception=True,
)
def ajax_get_webhooks(request: "WSGIRequest") -> HttpResponse:
    """
    Get webhooks for the current user
    :param request:
    :return:
    """

    logger.info("Getting webhooks for user %s", request.user)

    webhooks = (
        Webhook.objects.filter(
            Q(restricted_to_group__in=request.user.groups.all())
            | Q(restricted_to_group__isnull=True),
            is_enabled=True,
        ).distinct()
        # .order_by("type", "name")
    )

    return render(
        request=request,
        template_name="aa_discord_announcements/partials/form/segments/announcement-channel.html",
        context={"webhooks": webhooks},
    )


@login_required
@permission_required(
    perm="aa_discord_announcements.basic_access",
    raise_exception=True,
)
def ajax_create_announcement(request: "WSGIRequest") -> HttpResponse:
    """
    Create the announcement

    :param request:
    :return:
    """

    context = {}

    if request.method == "POST":
        form = AnnouncementForm(data=json.loads(request.body))

        if form.is_valid():
            logger.info(msg="Discord announcement received")

            logger.debug("Announcement form data: %s", form.cleaned_data)

            # Get ping context
            announcement_context = get_announcement_context_from_form_data(
                form_data=form.cleaned_data
            )

            logger.debug("Announcement context: %s", announcement_context)

            # If we have a Discord webhook, ping it
            if announcement_context["announcement_channel"]["webhook"]:
                send_to_discord_webhook(
                    announcement_context=announcement_context, user=request.user
                )

            logger.info("Discord announcement created by user %s", request.user)

            context["announcement_context"] = render_to_string(
                template_name="aa_discord_announcements/partials/announcement/copy-paste-text.html",
                context=announcement_context,
            )
            context["success"] = True
        else:
            context["message"] = str(_("Form invalid. Please check your input."))
            context["success"] = False
    else:
        context["message"] = str(_("No form data submitted."))
        context["success"] = False

    return HttpResponse(content=json.dumps(context), content_type="application/json")
