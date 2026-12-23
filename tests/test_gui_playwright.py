"""
End-to-end GUI tests for the APGI Experiment Runner.

These drive the real CustomTkinter window, so they need a display. On a
headless Linux machine run them under Xvfb::

    xvfb-run -a pytest tests/test_gui_playwright.py
"""

from __future__ import annotations

import os
import secrets
import time
from pathlib import Path
from typing import Any, Generator

import pytest

pytest.importorskip("tkinter", reason="GUI tests require tkinter")
pytest.importorskip("customtkinter", reason="GUI tests require customtkinter")
if not os.environ.get("DISPLAY"):
    pytest.skip(
        "GUI tests need a display (run under xvfb-run)", allow_module_level=True
    )

import GUI_auto_improve_experiments as gui  # noqa: E402

pytestmark = pytest.mark.slow

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RUNNERS = sorted(
    p
    for p in (PROJECT_ROOT / "experiments").glob("run_*.py")
    if p.name != "run_tests.py"
)


@pytest.fixture
def app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Generator[Any, None, None]:
    """A real GUI window; relative-path state files land in tmp_path."""
    monkeypatch.chdir(tmp_path)
    for key in ("APGI_AUDIT_KEY", "APGI_CONFIG_SECRET_KEY"):
        if not os.environ.get(key):
            monkeypatch.setenv(key, secrets.token_hex(32))
    monkeypatch.setenv(
        "APGI_OPERATOR_ROLE", os.environ.get("APGI_OPERATOR_ROLE", "operator")
    )
    window = gui.ExperimentRunnerGUI()
    window.update()
    yield window
    window.destroy()


class TestGUIBasic:
    """Start-up and discovery."""

    def test_gui_imports(self) -> None:
        assert issubclass(gui.ExperimentRunnerGUI, gui.ctk.CTk)

    def test_gui_initialization(self, app: Any) -> None:
        assert app.title()
        assert app.running_experiments == set()

    def test_gui_experiment_discovery(self, app: Any) -> None:
        scripts = [script for _, script in app.experiments]
        assert scripts == [f"experiments/{p.name}" for p in RUNNERS]


class TestGUIInteraction:
    """Widgets built for each experiment."""

    def test_menu_bar_creation(self, app: Any) -> None:
        for show in (app._show_file_menu, app._show_edit_menu, app._show_view_menu):
            show()
            app.update()
        popups = [w for w in app.winfo_children() if isinstance(w, gui.ctk.CTkToplevel)]
        assert len(popups) == 3

    def test_experiment_button_creation(self, app: Any) -> None:
        assert set(app.experiment_buttons) == {name for name, _ in app.experiments}

    def test_status_indicators(self, app: Any) -> None:
        assert set(app.status_indicators) == {name for name, _ in app.experiments}


class TestGUIVisualRegression:
    """Layout sanity."""

    def test_gui_window_has_usable_size(self, app: Any) -> None:
        assert app.winfo_width() >= 800
        assert app.winfo_height() >= 600


class TestGUIE2E:
    """A real experiment launched from the GUI."""

    def test_full_experiment_workflow(self, app: Any) -> None:
        name = "Stroop Effect"
        script = dict(app.experiments)[name]
        app._stop_all()  # must not break the runs that follow

        def poll(deadline: float) -> None:
            if name not in app.running_experiments or time.time() > deadline:
                app.quit()
            else:
                app.after(100, poll, deadline)

        def start() -> None:
            app._run_experiment(name, script)
            poll(time.time() + 120)

        app.after(100, start)
        app.mainloop()

        assert app.status_indicators[name].cget("text") == "Success"
        assert "accuracy" in app.experiment_results[name]


class TestGUIPerformance:
    """Coarse resource limits."""

    def test_gui_startup_time(self, app: Any) -> None:
        started = time.perf_counter()
        app._refresh_experiment_display()
        app.update()
        assert time.perf_counter() - started < 10.0

    def test_gui_memory_usage(self, app: Any) -> None:
        psutil = pytest.importorskip("psutil")
        process = psutil.Process()
        before = process.memory_info().rss
        app._refresh_experiment_display()
        app.update()
        assert process.memory_info().rss - before < 200 * 1024 * 1024
