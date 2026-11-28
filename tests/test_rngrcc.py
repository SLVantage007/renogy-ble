"""Tests for Renogy BLE advertisement identification."""

from renogy_ble.identification import (
    DeviceType,
    identify_advertisement,
    name_matches_device_type,
)


def test_rngrcc_identification():
    """RNGRCC devices should be identified as controllers."""
    identity = identify_advertisement("RNGRCC123456")

    assert identity.supported is True
    assert identity.device_type == DeviceType.CONTROLLER


def test_rngrcc_is_controller():
    """RNGRCC name should match the controller device type."""
    assert name_matches_device_type(
        "RNGRCC123456",
        DeviceType.CONTROLLER.value,
    )


def test_rngrcc_is_not_battery():
    """RNGRCC should not be classified as a battery."""
    identity = identify_advertisement("RNGRCC123456")

    assert identity.device_type != DeviceType.BATTERY


def test_rngrcc_is_not_inverter():
    """RNGRCC should not be classified as an inverter."""
    identity = identify_advertisement("RNGRCC123456")

    assert identity.device_type != DeviceType.INVERTER


def test_rngrcc_is_not_shunt():
    """RNGRCC should not be classified as a shunt."""
    identity = identify_advertisement("RNGRCC123456")

    assert identity.device_type != DeviceType.SHUNT300
