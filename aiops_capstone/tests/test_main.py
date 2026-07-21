from app.main import home


def test_home_endpoint():
    response = home()
    assert "AI Ops" in response["message"]
