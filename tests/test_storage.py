from app.storage import KeyValueStore


def test_put_and_get(tmp_path):
    store = KeyValueStore(tmp_path / "store.json")

    store.put("name", "Nithin")

    assert store.get("name") == "Nithin"


def test_delete(tmp_path):
    store = KeyValueStore(tmp_path / "store.json")

    store.put("name", "Nithin")
    store.delete("name")

    assert store.get("name") is None


def test_missing_key(tmp_path):
    store = KeyValueStore(tmp_path / "store.json")

    assert store.get("unknown") is None

def test_data_survives_reopen(tmp_path):
    path = tmp_path / "store.json"
    store = KeyValueStore(path)
    store.put("city", "Bengaluru")
    store.put("temp", "29")
    store.delete("temp")

    reopened = KeyValueStore(path)
    assert reopened.get("city") == "Bengaluru"
    assert reopened.get("temp") is None


def test_save_leaves_no_temp_file(tmp_path):
    path = tmp_path / "store.json"
    store = KeyValueStore(path)
    store.put("k", "v")

    assert path.exists()
    assert not (tmp_path / "store.json.tmp").exists()
