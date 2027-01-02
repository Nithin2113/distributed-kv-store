from app.node import Node


def test_node_information():
    node = Node(
        node_id="node-1",
        role="leader",
        port=8000,
        storage_path="test-data/node1/store.json",
    )

    info = node.get_info()

    assert info["node_id"] == "node-1"
    assert info["role"] == "leader"
    assert info["port"] == 8000
    assert info["is_alive"] is True

class _FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code


def test_replicate_delete_counts_404_as_success(tmp_path, monkeypatch):
    import app.node as node_module

    statuses = iter([200, 404])
    monkeypatch.setattr(
        node_module.httpx, "delete",
        lambda url, timeout: _FakeResponse(next(statuses)),
    )

    node = Node(
        node_id="node-1",
        role="leader",
        port=8000,
        storage_path=str(tmp_path / "store.json"),
        followers=["http://127.0.0.1:8001", "http://127.0.0.1:8002"],
    )
    result = node.replicate_delete("gone")

    assert result["successful_nodes"] == 3
    assert all(r["success"] for r in result["results"])


def test_replicate_delete_survives_down_follower(tmp_path, monkeypatch):
    import httpx

    import app.node as node_module

    def boom(url, timeout):
        raise httpx.ConnectError("down", request=httpx.Request("DELETE", url))

    monkeypatch.setattr(node_module.httpx, "delete", boom)

    node = Node(
        node_id="node-1",
        role="leader",
        port=8000,
        storage_path=str(tmp_path / "store.json"),
        followers=["http://127.0.0.1:8001"],
    )
    result = node.replicate_delete("gone")

    # Leader alone: quorum of 2 not reached, but no crash.
    assert result["successful_nodes"] == 1
    assert result["results"][0]["success"] is False
