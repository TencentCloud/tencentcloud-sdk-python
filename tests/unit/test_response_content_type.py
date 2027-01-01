import httpx
import pytest
import requests

from tencentcloud.common.credential import Credential
from tencentcloud.common.exception import TencentCloudSDKException
from tencentcloud.hunyuan.v20230901 import hunyuan_client, hunyuan_client_async, models


def stream_request():
    request = models.ChatCompletionsRequest()
    request.Stream = True
    return request


def test_chat_stream_with_charset(monkeypatch):
    client = hunyuan_client.HunyuanClient(Credential("id", "key"), "ap-guangzhou")
    response = requests.Response()
    response.status_code = 200
    response.headers["Content-Type"] = "text/event-stream; charset=utf-8"
    response._content = b"data: hello\n\n"
    response._content_consumed = True
    monkeypatch.setattr(client.request, "send_request", lambda req: response)

    assert list(client.ChatCompletions(stream_request())) == [{"data": "hello"}]


@pytest.mark.asyncio
async def test_async_chat_stream_with_charset(monkeypatch):
    async def send(request, stream):
        return httpx.Response(200, headers={"Content-Type": "Text/Event-Stream; charset=UTF-8"},
                              content=b"data: hello\n\n")

    async with hunyuan_client_async.HunyuanClient(Credential("id", "key"), "ap-guangzhou") as client:
        monkeypatch.setattr(client.http_client, "send", send)
        events = await client.ChatCompletions(stream_request())
        assert [event async for event in events] == [{"data": "hello"}]


@pytest.mark.asyncio
async def test_async_chat_json_error_with_charset(monkeypatch):
    async def send(request, stream):
        return httpx.Response(200, headers={"Content-Type": "application/json; charset=utf-8"},
                              json={"Response": {"Error": {"Code": "InvalidParameter", "Message": "bad input"},
                                                 "RequestId": "request-id"}})

    async with hunyuan_client_async.HunyuanClient(Credential("id", "key"), "ap-guangzhou") as client:
        monkeypatch.setattr(client.http_client, "send", send)
        with pytest.raises(TencentCloudSDKException) as exc:
            await client.ChatCompletions(stream_request())
        assert exc.value.code == "InvalidParameter"
