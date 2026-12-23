import requests

from secret import TOKEN

SETTINGS_URL = "https://mattermost.fysiksektionen.se/plugins/se.fysiksektionen.mattermost.bot-settings/bots/website-publisher/settings"

POSTABLE_CHANNELS = {}
LANG = {}
EMOJI_MAP = {}
NAMND_EMAIL_MAP = {}
NAMND_FORMATTED_NAME = {}
NAMND_FORMATTED_NAME_EN = {}
FEATURED_MEDIA = {}
AUTHENTICATED_USERS = {}


def refresh_configuration():
    response = requests.get(SETTINGS_URL, headers={"Authorization": f"Bearer {TOKEN}"})
    response.raise_for_status()
    settings = response.json()

    mappings = (
        (POSTABLE_CHANNELS, {channel["channel_id"]: channel["name"] for channel in settings["channels"]}),
        (LANG, {channel["name"]: channel["language"] for channel in settings["channels"]}),
        (EMOJI_MAP, {committee["emoji"]: committee["key"] for committee in settings["committees"]}),
        (NAMND_EMAIL_MAP, {committee["key"]: committee["email"] for committee in settings["committees"]}),
        (NAMND_FORMATTED_NAME, {committee["key"]: committee["name_sv"] for committee in settings["committees"]}),
        (NAMND_FORMATTED_NAME_EN, {committee["key"]: committee["name_en"] for committee in settings["committees"]}),
        (FEATURED_MEDIA, {committee["key"]: committee["featured_media"] for committee in settings["committees"]}),
        (AUTHENTICATED_USERS, {
            committee["key"]: set(committee["authenticated_users"])
            for committee in settings["committees"]
        }),
    )
    for target, values in mappings:
        target.clear()
        target.update(values)
