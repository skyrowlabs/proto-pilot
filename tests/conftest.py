"""Shared fixtures and the environment-gate helper.

The one rule worth reading before writing a test: **a skip in CI is a failure**.
CI guarantees the environment, so "the service was not reachable" there means
the harness broke — and a harness that silently skips its whole suite reports
green, which is the single most expensive failure mode a test suite has.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

# Bootstrap only, and it runs before any test module is collected: put the
# package on sys.path so tests can import `scripts.paths`, which owns every
# path in the tree. A bare `pytest tests/` otherwise gets only `tests/`.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

#: Set by CI and by `pp test --ci`. Under it, an env-gate skip becomes a failure.
CI_FLAG = "PP_CI"


def in_ci() -> bool:
    return os.environ.get(CI_FLAG) == "1"


def require_or_skip(condition: bool, reason: str, *, requires: str | None = None) -> None:
    """Skip locally, **fail** in CI.

    Use for anything CI guarantees — services running, seed data present, a
    toolchain installed. Raw ``pytest.skip`` stays legitimate for genuine
    cross-environment conditions CI does not guarantee (a GPU, a paid API key).

        require_or_skip(services_up, "the app is not reachable", requires="services")
    """
    if condition:
        return
    detail = f"{reason} (requires: {requires})" if requires else reason
    if in_ci():
        pytest.fail(f"environment gate failed in CI: {detail}. CI guarantees this — the harness is broken.")
    pytest.skip(detail)


@pytest.fixture(scope="session")
def repo_root():
    """The project root, from the module that owns it — never re-derived here.

    A fixture that works this out for itself is a second answer to a question
    with one owner, and it is the answer a test would trust. See
    `scripts/paths.py`.
    """
    from scripts.paths import PROJECT_ROOT

    return PROJECT_ROOT


@pytest.fixture(autouse=True)
def _never_the_users_state(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> None:
    """Point the state root at a fresh directory for every test.

    Unset, it falls back to the user's real state under the home directory, so a
    test that forgot it would write there. A test that sets its own still wins,
    because autouse fixtures run first. stash.flow's incident: `stash-flow@c5544b3`.
    """
    from scripts.paths import STATE_ROOT_ENV

    monkeypatch.setenv(STATE_ROOT_ENV, str(tmp_path_factory.mktemp("state-root")))


@pytest.fixture(autouse=True)
def _never_the_users_browser(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fail a test that would open the user's real browser.

    A test that means to open one replaces it with a recorder, which wins
    because it is patched later. stash.flow's incident: `stash-flow@a2fe3b7`.
    """
    import webbrowser

    def refuse(name: str):
        def refused(*args, **kwargs):
            raise AssertionError(f"a test reached the real webbrowser.{name}{args!r}; replace it with a recorder")

        return refused

    for name in ("open", "open_new", "open_new_tab"):
        monkeypatch.setattr(webbrowser, name, refuse(name))


@pytest.fixture(autouse=True)
def _never_the_network(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep a unit test on loopback and away from every secret-shaped variable. See `tests/guards.py`.

    Other suites may reach real services by design. A test that patches the socket
    itself still wins, because it is patched later.
    """
    if request.node.get_closest_marker("unit") is None:
        return
    from tests.guards import hide_secrets, refuse_remote

    hide_secrets(monkeypatch)
    refuse_remote(monkeypatch)


@pytest.fixture(autouse=True)
def _never_the_shells_identity(monkeypatch: pytest.MonkeyPatch) -> None:
    """Drop inherited `IDENTITY_KEYS`: the shell refuses them, and a test is about the tree, not your shell."""
    from scripts.paths import IDENTITY_KEYS

    for name in IDENTITY_KEYS:
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def _never_a_forbidden_local_service(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep every test, in every suite, off the loopback ports `tests/guards.py` forbids."""
    from tests.guards import refuse_forbidden_loopback

    refuse_forbidden_loopback(monkeypatch)


# ── Your fixtures go below this line ──────────────────────────────────────────
#
# skeletor adds its fixtures and imports above this block and renders nothing
# below it, so a release's lines and yours are never adjacent and merge cleanly.
# Keep the imports your fixtures need below this line too, or inside the fixture
# that uses them: one placed among the template's imports conflicts there.
# The block itself is frozen. Asked for by proto.pilot, whose fixtures at the end
# of this file conflicted with the template's at v0.49.0 and again at v0.51.0.


# ── proto.pilot's own fixtures ──────────────────────────────────────────


# ── nothing here touches the operator's real state ───────────────────────


@pytest.fixture(autouse=True)
def isolated_registry(tmp_path, monkeypatch):
    """Point `PROTOPILOT_REGISTRY` at a throwaway file for **every** test.

    Any test that runs a real plan calls `registry.record`, which would write
    to the operator's own registry. Autouse and here, so no test file can
    forget it: the damage is to a file outside the repository nothing checks.
    """
    monkeypatch.setenv("PROTOPILOT_REGISTRY", str(tmp_path / "registry" / "projects.json"))


@pytest.fixture(autouse=True)
def _no_dream_pass_ran_out_of_script():
    """A script that stops short reads as a failed dream, so the test passes on a run it never made."""
    from fakes import FakeLLM
    from plan_script import DREAM_PASS_NAMES

    FakeLLM.ran_dry.clear()
    yield
    hidden = [label for label in FakeLLM.ran_dry if label in (*DREAM_PASS_NAMES, "repair")]
    assert not hidden, f"FakeLLM ran out at {hidden}: the script is short, and something swallowed the failure"
