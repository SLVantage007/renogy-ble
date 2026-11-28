def test_rngrcc_identification():
    identity = identify_advertisement("RNGRCC123456")

    assert identity.supported is True
    assert identity.device_type == DeviceType.CONTROLLER
