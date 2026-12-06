"""Tests for the offline ``flask detect-stellar`` command."""

import json

PLAIN_CARGO = """\
[package]
name = "plain"
version = "0.1.0"
edition = "2021"

[dependencies]
serde = "1"
"""

SOROBAN_CARGO = """\
[package]
name = "demo"
version = "0.1.0"
edition = "2021"

[dependencies]
soroban-sdk = "22"
"""

SOROBAN_LIB = """\
#![no_std]
use soroban_sdk::{contract, contractimpl};

#[contractimpl]
pub struct Demo;
"""

PLAIN_LIB = "pub fn add(a: i32, b: i32) -> i32 { a + b }\n"


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _runner(app):
    return app.test_cli_runner()


def test_plain_rust_crate_reports_none(app, tmp_path):
    _write(tmp_path / "Cargo.toml", PLAIN_CARGO)
    _write(tmp_path / "src" / "lib.rs", PLAIN_LIB)

    result = _runner(app).invoke(args=["detect-stellar", str(tmp_path)])

    assert result.exit_code == 0
    assert "confidence: none" in result.output


def test_soroban_crate_reports_likely_with_evidence(app, tmp_path):
    _write(tmp_path / "Cargo.toml", SOROBAN_CARGO)
    _write(tmp_path / "src" / "lib.rs", SOROBAN_LIB)

    result = _runner(app).invoke(args=["detect-stellar", str(tmp_path)])

    assert result.exit_code == 0
    assert "confidence: likely" in result.output
    assert "evidence:" in result.output
    assert "soroban" in result.output.lower()


def test_json_output_is_valid_and_stable(app, tmp_path):
    _write(tmp_path / "Cargo.toml", SOROBAN_CARGO)
    _write(tmp_path / "src" / "lib.rs", SOROBAN_LIB)

    result = _runner(app).invoke(args=["detect-stellar", str(tmp_path), "--json"])

    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data["confidence"] == "likely"
    assert data["is_soroban"] is True
    assert isinstance(data["evidence"], list)
    assert isinstance(data["network_hints"], list)


def test_missing_path_exits_3(app, tmp_path):
    missing = tmp_path / "does-not-exist"
    result = _runner(app).invoke(args=["detect-stellar", str(missing)])
    assert result.exit_code == 3
