import json

import pytest

import knowledge_runtime as runtime


def test_feature_switches_are_independent_and_default_safe(tmp_path, monkeypatch):
    config = tmp_path / "knowledge_runtime.json"
    monkeypatch.setattr(runtime, "CONFIG", config)
    state = runtime.load_config()
    assert state["features"]["library"]["enabled"] is True
    assert state["features"]["index"]["enabled"] is True
    assert state["features"]["ingestor"]["enabled"] is True

    assert runtime.require_enabled("ingestor")["features"]["ingestor"]["enabled"] is True
    runtime.set_feature("ingestor", False)
    with pytest.raises(RuntimeError, match="APAGADO"):
        runtime.require_enabled("ingestor")
    runtime.set_feature("ingestor", True)
    runtime.set_feature("library", False)
    assert runtime.load_config()["features"]["ingestor"]["enabled"] is True
    with pytest.raises(RuntimeError, match="APAGADO"):
        runtime.require_enabled("library")


def test_invalid_feature_config_is_rejected(tmp_path, monkeypatch):
    config = tmp_path / "knowledge_runtime.json"
    config.write_text(json.dumps({"features": {"unknown": {"enabled": True}}}))
    monkeypatch.setattr(runtime, "CONFIG", config)
    with pytest.raises(ValueError, match="desconocidos"):
        runtime.load_config()


def test_only_one_heavy_job_can_hold_lock(tmp_path, monkeypatch):
    lock = tmp_path / "runtime.lock"
    monkeypatch.setattr(runtime, "LOCK", lock)
    first = runtime.exclusive_job()
    try:
        with pytest.raises(RuntimeError, match="Otro trabajo"):
            runtime.exclusive_job()
    finally:
        first.close()
    second = runtime.exclusive_job()
    second.close()


def test_limits_reject_unsafe_values(tmp_path, monkeypatch):
    config = tmp_path / "knowledge_runtime.json"
    config.write_text(json.dumps({
        "features": runtime.DEFAULTS,
        "limits": {"max_parallel_jobs": 2}
    }))
    monkeypatch.setattr(runtime, "CONFIG", config)
    with pytest.raises(ValueError, match="max_parallel_jobs"):
        runtime.load_config()



def test_library_retrieval_is_blocked_when_library_switch_is_off(tmp_path, monkeypatch):
    import knowledge_library

    config = tmp_path / "knowledge_runtime.json"
    config.write_text(json.dumps({
        "features": {
            "library": {"enabled": False},
            "ingestor": {"enabled": True},
            "index": {"enabled": True}
        },
        "limits": runtime.LIMITS
    }))
    monkeypatch.setattr(runtime, "CONFIG", config)
    with pytest.raises(RuntimeError, match="library.*APAGADO"):
        knowledge_library.search_knowledge(
            query_embedding=[], embedding_model="local-test"
        )
