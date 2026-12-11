"""Tests for the Rucio storage Snakemake plugin."""

from __future__ import annotations

import asyncio
import json
import os
import time
from argparse import ArgumentParser
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING

import pytest
from snakemake.io import IOCache
from snakemake_interface_storage_plugins.registry import StoragePluginRegistry
from snakemake_interface_storage_plugins.settings import StorageProviderSettingsBase
from snakemake_interface_storage_plugins.storage_provider import (
    StorageProviderBase,
    StorageQueryValidationResult,
)
from snakemake_interface_storage_plugins.tests import TestStorageBase, logger

from snakemake_storage_plugin_rucio import (
    StorageObject,
    StorageProvider,
    StorageProviderSettings,
)

if TYPE_CHECKING:
    from collections.abc import Iterator


def _load_site_config() -> dict:
    """Load site specific configuration from site-config.json.

    The file should be located in the same directory as this module and allows
    for testing with a different Rucio server than the Rucio demo deployment
    used in CI.
    """
    # Default values as provided by the Rucio demo deployment.
    config = {
        "scope": "test",
        "file": "file1",
        "download_rse": "XRD1",
        "upload_rse": "XRD1",
        "upload_dataset": "dataset1",
        "streaming_protocol": "root",
    }
    traversible = Path(__file__).parent / "site-config.json"

    try:
        site_config = json.loads(traversible.read_text(encoding="utf-8"))
    except FileNotFoundError:
        pass
    else:
        for key, value in site_config.items():
            if key not in config:
                msg = f"Unknown key {key} in site-config.json"
                raise ValueError(msg)
            config[key] = value
    return config


SITE_CONFIG = _load_site_config()


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("rucio://test/file1.txt", True),
        ("rucio:/test/file1.txt", True),
        ("/scope/file1.txt", True),
        ("scope/file1.txt", True),
        ("root://xrd1:1094//rucio/test/7c/69/file1.txt", True),
        ("x:/y/z", False),
        ("rucio://scope", False),
        (1, False),
    ],
)
def test_query_validation(query: str, expected: bool) -> None:  # noqa: FBT001
    """Test query validation."""
    res = StorageProvider.is_valid_query(query)
    assert isinstance(res, StorageQueryValidationResult)
    assert bool(res) == expected


class TestStorageRucioBase(TestStorageBase):
    """Base class configuring the tests."""

    __test__ = False

    def get_storage_provider_cls(self) -> type[StorageProviderBase]:
        """Return the StorageProvider class of this plugin."""
        return StorageProvider

    def get_storage_provider_settings(
        self,
    ) -> StorageProviderSettingsBase:
        """Create StorageProviderSettings of this plugin for testing."""
        return StorageProviderSettings(
            download_rse=SITE_CONFIG["download_rse"],
            upload_rse=SITE_CONFIG["upload_rse"],
            upload_dataset=SITE_CONFIG["upload_dataset"],
            cache_scope=False,
            no_path_rewriting=True,
        )

    def get_storage_object(
        self,
        tmp_path: Path,
        query: str | None = None,
        **provider_kwargs,  # noqa: ANN003
    ) -> StorageObject:
        """Create a StorageObject for testing."""
        kwargs = {
            "logger": logger,
            "local_prefix": tmp_path / "local_prefix",
            "settings": self.get_storage_provider_settings(),
        }
        kwargs.update(provider_kwargs)
        provider = self.get_storage_provider_cls()(**kwargs)
        query = self.get_query(tmp_path) if query is None else query
        return provider.object(query)


@pytest.mark.skipif(
    "RUCIO_CONFIG" not in os.environ,
    reason="requires a Rucio configuration",
)
class TestStorageNoRetrieve(TestStorageRucioBase):
    """Read tests."""

    __test__ = True
    retrieve_only = True  # set to True if the storage is read-only
    store_only = False  # set to True if the storage is write-only
    delete = False  # set to False if the storage does not support deletion

    def get_query(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query."""
        # If retrieve_only is True, this should be a query that
        # is present in the storage, as it will not be created.
        return f"rucio://{SITE_CONFIG['scope']}/{SITE_CONFIG['file']}"

    def get_query_not_existing(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query that is not present in the storage."""
        return f"rucio://{SITE_CONFIG['scope']}/abc.txt"

    def test_storage(self, tmp_path: Path) -> None:
        """Override the test_storage method to test just getting the URL."""
        obj = self.get_storage_object(tmp_path, retrieve=False)
        assert obj.query.startswith(f"{SITE_CONFIG['streaming_protocol']}://")
        assert obj.query.endswith(f"{SITE_CONFIG['file']}")
        assert obj.local_path() == obj.query


class TestStorageNoRetrieveWithScopeCache(TestStorageNoRetrieve):
    """Test retrieve=False with caching of the entire scope enabled."""

    def get_storage_provider_settings(
        self,
    ) -> StorageProviderSettingsBase | None:
        """Create StorageProviderSettings with cache_scope enabled."""
        return StorageProviderSettings(
            download_rse=SITE_CONFIG["download_rse"],
            upload_rse=SITE_CONFIG["upload_rse"],
            cache_scope=True,
        )


@pytest.mark.skipif(
    "RUCIO_CONFIG" not in os.environ,
    reason="requires a Rucio configuration",
)
class TestStorageRead(TestStorageRucioBase):
    """Read tests."""

    __test__ = True
    retrieve_only = True  # set to True if the storage is read-only
    store_only = False  # set to True if the storage is write-only
    delete = False  # set to False if the storage does not support deletion

    def get_query(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query."""
        # If retrieve_only is True, this should be a query that
        # is present in the storage, as it will not be created.
        return f"rucio://{SITE_CONFIG['scope']}/{SITE_CONFIG['file']}"

    def get_query_not_existing(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query that is not present in the storage."""
        return f"rucio://{SITE_CONFIG['scope']}/abc.txt"

    def test_inventory_not_existing(self, tmp_path: Path) -> None:
        """Test that inventory marks a file that does not exist as missing."""
        obj = self.get_storage_object(
            tmp_path,
            query=self.get_query_not_existing(tmp_path),
        )
        cache = IOCache(max_wait_time=10)
        asyncio.run(obj.inventory(cache))
        assert cache.exists_in_storage[obj.cache_key()] is False
        assert obj.cache_key() not in cache.mtime
        assert obj.cache_key() not in cache.size

    @pytest.mark.usefixtures("non_utc_timezone")
    def test_inventory_existing(self, tmp_path: Path) -> None:
        """Test that inventory stores the same information as the object."""
        obj = self.get_storage_object(tmp_path)
        cache = IOCache(max_wait_time=10)
        asyncio.run(obj.inventory(cache))
        key = obj.cache_key()
        assert cache.exists_in_storage[key] is True
        assert cache.size[key] == obj.size()
        assert cache.mtime[key].storage() == obj.mtime()


@pytest.fixture
def non_utc_timezone(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Run a test with a local timezone that is not UTC."""
    monkeypatch.setenv("TZ", "Pacific/Auckland")
    time.tzset()
    yield
    monkeypatch.undo()
    time.tzset()


@pytest.mark.skipif(
    "RUCIO_CONFIG" not in os.environ,
    reason="requires a Rucio configuration",
)
class TestStorageReadNoNetLoc(TestStorageRead):
    """Read tests for filenames that do not start with 'rucio://'."""

    def get_query(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query."""
        # If retrieve_only is True, this should be a query that
        # is present in the storage, as it will not be created.
        return f"/{SITE_CONFIG['scope']}/{SITE_CONFIG['file']}"

    def get_query_not_existing(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query that is not present in the storage."""
        return f"/{SITE_CONFIG['scope']}/abc.txt"


class TestStorageReadWithScopeCache(TestStorageRead):
    """Read test with caching of the entire scope."""

    def get_storage_provider_settings(
        self,
    ) -> StorageProviderSettingsBase | None:
        """Create StorageProviderSettings with cache_scope enabled."""
        return StorageProviderSettings(
            download_rse=SITE_CONFIG["download_rse"],
            upload_rse=SITE_CONFIG["upload_rse"],
            cache_scope=True,
        )


@pytest.mark.skipif(
    "RUCIO_CONFIG" not in os.environ,
    reason="requires a Rucio configuration",
)
class TestStorageWrite(TestStorageRucioBase):
    """Write tests."""

    __test__ = True
    retrieve_only = False  # set to True if the storage is read-only
    store_only = True  # set to True if the storage is write-only
    delete = False  # set to False if the storage does not support deletion

    def get_query(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query for a new file with a unique name."""
        file = f"snakemake-storage-plugin-test-{datetime.now(UTC):%Y%m%dT%H%M%S%f}.txt"
        return f"rucio://{SITE_CONFIG['scope']}/{file}"

    def get_query_not_existing(self, tmp_path: Path) -> str:  # noqa: ARG002
        """Return a query that is not present in the storage."""
        return f"rucio://{SITE_CONFIG['scope']}/abc.txt"

    def test_storage_no_overwrite(self, tmp_path: Path) -> None:
        """Test that an error is raised if a file already exists."""
        scope = SITE_CONFIG["scope"]
        file = SITE_CONFIG["file"]
        obj = self.get_storage_object(tmp_path, query=f"rucio://{scope}/{file}")
        obj.local_path().parent.mkdir()
        obj.local_path().write_text("content")
        with pytest.raises(
            ValueError, match=f'File "{scope}/{file}" already exists on Rucio'
        ):
            obj.store_object()

    def test_storage_no_dataset(self, tmp_path: Path) -> None:
        """Test that an error is raised if no dataset is specified."""
        settings = self.get_storage_provider_settings()
        settings.upload_dataset = None
        obj = self.get_storage_object(tmp_path, settings=settings)
        with pytest.raises(ValueError, match="Please specify the `upload_dataset`."):
            obj.store_object()

    def test_storage_no_rse(self, tmp_path: Path) -> None:
        """Test that an error is raised if no RSE is specified."""
        settings = self.get_storage_provider_settings()
        settings.upload_rse = None
        obj = self.get_storage_object(tmp_path, settings=settings)
        with pytest.raises(ValueError, match="Please specify the `upload_rse`."):
            obj.store_object()

    def test_no_delete(self, tmp_path: Path) -> None:
        """Test that deletion is not implemented."""
        obj = self.get_storage_object(tmp_path)
        with pytest.raises(
            NotImplementedError, match="Rucio does not support deleting files."
        ):
            obj.remove()

    def test_upload_with_different_local_filename(self, tmp_path: Path) -> None:
        """Test that upload uses self.file as did_name even when local path has different filename."""
        obj = self.get_storage_object(tmp_path)
        local_path = tmp_path / "local_file.txt"
        local_path.write_text("content")
        obj.set_local_path(local_path)

        obj.store_object()

        obj = self.get_storage_object(tmp_path, obj.query)
        assert obj.exists()

    def test_upload_twice(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Test that uploading the same file second time is detected."""
        caplog.set_level("DEBUG")
        obj = self.get_storage_object(tmp_path)
        obj.local_path().parent.mkdir()
        obj.local_path().write_text("content")

        obj.store_object()
        assert "already exists on Rucio" not in caplog.text
        obj.store_object()
        assert "already exists on Rucio" in caplog.text


@pytest.mark.skipif(
    "RUCIO_CONFIG" not in os.environ,
    reason="requires a Rucio configuration",
)
class TestStorageWriteWithPathRewrite(TestStorageRucioBase):
    """Write tests with path rewriting enabled."""

    def get_storage_provider_settings(
        self,
    ) -> StorageProviderSettingsBase:
        """Create StorageProviderSettings of this plugin for testing."""
        return StorageProviderSettings(
            download_rse=SITE_CONFIG["download_rse"],
            upload_rse=SITE_CONFIG["upload_rse"],
            upload_dataset=SITE_CONFIG["upload_dataset"],
            cache_scope=False,
            no_path_rewriting=False,
        )

    def test_path_rewriting(self, tmp_path: Path) -> None:
        """Test that forbidden characters in queries get replaced."""
        scope = SITE_CONFIG["scope"]
        obj = self.get_storage_object(
            tmp_path, query=f"rucio://{scope}/path/normally/not/allowed"
        )
        assert obj.file == "path-2F-normally-2F-not-2F-allowed"
        assert obj.local_path().name == "allowed"

        obj.local_path().parent.mkdir(parents=True)
        obj.local_path().write_text("content")

        obj.store_object()

        obj.local_path().unlink()

        obj = self.get_storage_object(
            tmp_path, query=f"rucio://{scope}/path/normally/not/allowed"
        )
        assert obj.exists()


def test_settings_timeout_is_int() -> None:
    """Test that a CLI timeout string is cast to int before reaching the client.

    Snakemake parses ``--storage-rucio-timeout`` as a string. If it is not cast
    back to the ``Optional[int]`` annotation of the Rucio client, every request
    fails with ``ValueError: Timeout value connect was 600, but it must be an
    int, float or None.``

    The test goes through the storage plugin registry, i.e. the same path
    snakemake takes when parsing its command line.
    """
    registry = StoragePluginRegistry()
    plugin = registry.get_plugin("rucio")
    parser = ArgumentParser()
    plugin.register_cli_args(parser, registry.get_plugin_type())
    args = parser.parse_args(["--storage-rucio-timeout", "600"])
    settings = plugin.get_settings(args)

    assert settings.get_settings(None).timeout == 600
