from agent import HelpdeskAgent

def test_leave():
    a = HelpdeskAgent()
    assert "12" in a.chat("leave balance")

def test_password():
    a = HelpdeskAgent()
    assert "IT-2045" in a.chat("password reset")

def test_vpn():
    a = HelpdeskAgent()
    assert "VPN" in a.chat("vpn not working")

def test_holiday():
    a = HelpdeskAgent()
    assert "Christmas" in a.chat("holiday list")
