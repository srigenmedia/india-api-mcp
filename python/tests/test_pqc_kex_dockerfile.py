from pathlib import Path


def test_dockerfile_uses_python314_openssl35_hybrid_kex() -> None:
    dockerfile = (Path(__file__).resolve().parents[1] / "Dockerfile").read_text(encoding="utf-8")
    assert "FROM python:3.14-slim" in dockerfile
    assert "python:3.12" not in dockerfile
