"""Tests for the shared device info."""

from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.posta_slovenije.const import DOMAIN
from custom_components.posta_slovenije.device import build_device_info


def test_account_details_stay_out_of_the_device_name():
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Pošta Slovenije (user@example.com)",
        data={"source": "account", "username": "user@example.com"},
    )
    assert build_device_info(entry)["name"] == "Pošta Slovenije account"
