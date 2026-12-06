"""Tests for the opt-in custom Stellar endpoint allow-list (#39)."""

import pytest

from app.services.stellar import (
    StellarError,
    normalise_allowed_hosts,
    resolve_network_config,
    validate_endpoint_url,
)

ALLOWED = normalise_allowed_hosts("192.168.1.50")


def test_custom_non_loopback_rejected_by_default():
    rpc = "http://192.168.1.50:8000/rpc"
    horizon = "http://dev-node.internal:8000"
    assert validate_endpoint_url(rpc, is_public=False) is False
    assert validate_endpoint_url(horizon, is_public=False) is False


def test_custom_loopback_still_allowed():
    assert validate_endpoint_url("http://localhost:8000", is_public=False) is True
    assert validate_endpoint_url("http://127.0.0.1:8000/rpc", is_public=False) is True


def test_custom_allowlisted_host_accepted():
    assert (
        validate_endpoint_url(
            "http://192.168.1.50:8000/rpc", is_public=False, allowed_hosts=ALLOWED
        )
        is True
    )


def test_allowlist_does_not_apply_to_public_networks():
    assert (
        validate_endpoint_url(
            "https://192.168.1.50", is_public=True, allowed_hosts=ALLOWED
        )
        is False
    )


def test_allowlist_still_requires_http_scheme():
    assert not validate_endpoint_url(
        "ftp://192.168.1.50", is_public=False, allowed_hosts=ALLOWED
    )


def test_normalise_accepts_commas_case_and_trailing_dot():
    assert normalise_allowed_hosts("Dev-Node.Internal, 10.0.0.5.") == frozenset(
        {"dev-node.internal", "10.0.0.5"}
    )
    assert normalise_allowed_hosts(None) == frozenset()
    assert normalise_allowed_hosts("") == frozenset()


def test_resolve_custom_endpoint_rejected_without_allowlist(app):
    with app.app_context():
        with pytest.raises(StellarError):
            resolve_network_config(
                network="custom",
                horizon_url="http://192.168.1.50:8000",
                rpc_url="http://192.168.1.50:8000/rpc",
            )


def test_resolve_custom_endpoint_allowed_with_config(app):
    app.config["STELLAR_ALLOWED_ENDPOINT_HOSTS"] = "192.168.1.50"
    with app.app_context():
        config = resolve_network_config(
            network="custom",
            horizon_url="http://192.168.1.50:8000",
            rpc_url="http://192.168.1.50:8000/rpc",
        )
    assert config.rpc_url == "http://192.168.1.50:8000/rpc"
    assert config.horizon_url == "http://192.168.1.50:8000"
    assert "192.168.1.50" in config.allowed_hosts


def test_soroban_client_allows_allowlisted_custom_endpoint(app):
    from app.services.soroban_rpc import SorobanRpcClient

    app.config["STELLAR_NETWORK"] = "custom"
    app.config["STELLAR_RPC_URL"] = "http://192.168.1.50:8000/rpc"
    app.config["STELLAR_ALLOWED_ENDPOINT_HOSTS"] = "192.168.1.50"
    with app.app_context():
        client = SorobanRpcClient()
    # The request-time guard must accept the allow-listed custom host.
    client._check_url("http://192.168.1.50:8000/rpc")
