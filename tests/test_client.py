import httpx, pytest, respx
from sonrai.core.client import BaseClient
from sonrai.core.errors import APIError, APIRateLimitError, UnexpectedResponseError

@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr("sonrai.core.client.time.sleep", lambda s: None)

@respx.mock
def test_retries_then_succeeds():
    route = respx.get("https://example.test/x").mock(side_effect=[httpx.Response(503), httpx.Response(200, json={"ok": True}), ])
    c = BaseClient(base_url="https://example.test")
    assert c.get_json("/x") == {"ok": True}
    assert route.call_count == 2

@respx.mock
def test_404_is_not_retried():
    route = respx.get("https://example.test/x").mock(return_value=httpx.Response(404))
    with pytest.raises(APIError) as e:
        BaseClient(base_url="https://example.test").get("/x")
    assert e.value.status_code == 404 and route.call_count == 1

@respx.mock
def test_rate_limit_exhausted():
    respx.get("https://example.test/x").mock(return_value=httpx.Response(429, headers={"Retry-After": "1"}))
    with pytest.raises(APIRateLimitError):
        BaseClient(base_url="https://example.test", retries=1).get("/x")

@respx.mock
def test_non_json_raises_api_changed():
    respx.get("https://example.test/x").mock(return_value=httpx.Response(200, text="<html>"))
    with pytest.raises(UnexpectedResponseError):
        BaseClient(base_url="https://example.test").get_json("/x")

@respx.mock
def test_transport_error_then_success():
    respx.get("https://example.test/x").mock(side_effect=[
        httpx.ConnectTimeout("boom"), httpx.Response(200, json={"ok": True}),
    ])
    assert BaseClient(base_url="https://example.test").get_json("/x") == {"ok": True}