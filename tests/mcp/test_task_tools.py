from starlette import status


def test_list_tasks_without_filter(mcp_client):
    response = mcp_client.rpc(
        "tools/call",
        {"name": "filter_task_by_type_task_list_get", "arguments": {}},
        id=3,
    )

    assert response.status_code == status.HTTP_200_OK

    body = response.json()

    assert body["result"]["isError"] is False
    assert isinstance(body["result"]["structuredContent"]["result"], list)

    print(response.text)
