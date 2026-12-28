#!/usr/bin/env python3
"""
APGI Validation Cleanup Script

This script removes temporary files and output directories generated during validation processes.

Features:
- Removes Python cache files (__pycache__, *.pyc, .pytest_cache, .mypy_cache, etc.)
- Cleans build artifacts (build/, dist/, *.egg-info/)
- Cleans APGI-specific output directories and files
- Removes all temporary and debugging files
- Cleans LaTeX compilation artifacts
- Cleans editor backup files and lock files
- Preserves core functionality and important project files
- Supports dry-run and preview modes for safe testing
- APGI-specific options for selective cleanup

Cleaned Directories:
- __pycache__, .pytest_cache, .mypy_cache, .hypothesis, .tox, .nox, .ruff_cache
- htmlcov, .ipynb_checkpoints, build, dist, .cache, cache, tmp, temp
- test_reports, test_storage

Never deleted unless a pattern is passed explicitly:
- Git-tracked files and directories that contain them (always kept)
- Virtual environments (use --remove-venvs)
- Run data such as results/, progress/, backups/, .apgi_checkpoints/, *.npz, *.h5
  and xpr_memory.json (use --include-dir or --include-file)

Cleaned Files:
- Python: *.pyc, *.pyo, *.pyd, .coverage, coverage.xml
- Logs: *.log
- Temporary: *.tmp, *.temp, *~, *.swp, *.swo, *.bak
- Debug: debug_*.py, temp_*.py, *_debug.*, *_backup.*, *_copy.*
- LaTeX: *.dvi, *.aux, *.bbl, *.blg, *.synctex.gz
- APGI: apgi_analysis_report.html
- System: .DS_Store, Thumbs.db

Usage Examples:
  python delete_pycache.py                    # Standard cleanup
  python delete_pycache.py --dry-run          # Preview what will be removed
  python delete_pycache.py --preview          # Detailed preview with sizes
  python delete_pycache.py --apgi-only        # Only APGI-specific files
  python delete_pycache.py --keep-visualizations  # Keep *.png, *.html, *.svg
  python delete_pycache.py --keep-reports     # Keep *.json, *.html reports
  python delete_pycache.py --yes              # Skip confirmation prompt
  python delete_pycache.py --delete-logs      # Remove entire logs directory
"""

import argparse
import errno
import fnmatch
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple, Union

DEFAULT_DIR_NAMES = {
    # Python cache and compilation
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".hypothesis",
    ".coverage",
    "htmlcov",
    ".tox",
    ".nox",
    ".ruff_cache",
    # Jupyter
    ".ipynb_checkpoints",
    # Package tooling
    ".cache",
    # Build and distribution
    "build",
    "dist",
    # Scratch and cache output
    "tmp",
    "temp",
    "cache",
    "test_reports",
    "test_storage",
    "pycache",
}

# Run data (results/, progress/, backups/, .apgi_checkpoints/, figures/, ...) is
# deliberately absent: delete it only on request, with --include-dir.

DEFAULT_DIR_PATTERNS = [
    "*.egg-info",
    "pip-wheel-metadata",
    "__pycache__.*",
    ".coverage.*",
    "*.pytest_cache",
    ".mypy_cache.*",
    ".benchmarks",
]

DEFAULT_FILE_PATTERNS = [
    # Python bytecode files
    "*.pyc",
    "*.pyo",
    "*.pyd",
    # Coverage and testing
    ".coverage",
    "coverage.xml",
    ".coverage.*",
    # Logs and system
    "*.log",
    ".DS_Store",
    "Thumbs.db",
    # LaTeX compilation artifacts
    "*.dvi",
    "*.aux",
    "*.bbl",
    "*.blg",
    "*.fdb_latexmk",
    "*.fls",
    "*.synctex.gz",
    "*.toc",
    "*.out",
    "*.snm",
    "*.nav",
    "*.vrb",
    "*.figlist",
    "*.makefile",
    "*.xdv",
    "*.run.xml",
    # Debug and temporary Python files
    "debug_*.py",
    "temp_*.py",
    "*_temp.py",
    "*_debug.py",
    "*_backup.py",
    "*_copy.py",
    "*_old.py",
    "*_orig.py",
    "*_tmp.py",
    # APGI-specific output files
    "apgi_analysis_report.html",
]

DEFAULT_EXTRA_DIR_NAMES = {
    ".nox",
    ".ruff_cache",
    ".benchmarks",
}

DEFAULT_SKIP_TRAVERSE_DIRS = {".git", ".svn", ".hg"}

DEFAULT_EXTRA_FILE_PATTERNS = [
    # Standard temp/backup patterns
    "*.tmp",
    "*.temp",
    "*~",
    "*.swp",
    "*.swo",
    "*.bak",
    "*.orig",
    "#*#",
    ".#*",
    "*.debug",
    "*.test",
    "*.old",
    "*.copy",
    "*.backup",
    "*.save",
    "*.saved",
    "*.new",
    "*.rej",
    "*.merge",
    "*.merge_left",
    "*.merge_right",
    "*.working",
    "*.base",
    "*.remote",
    "*.mine",
    "*.theirs",
    # Additional Python cache files
    "*.pyc.*",
    "*.pyo.*",
    "*.pyd.*",
    ".pytest_cache.*",
    ".mypy_cache.*",
    "*.coverage.*",
    "coverage.*",
    # Python interpreter and environment files
    "*.pyp",
    # Additional editor/backup patterns
    "*.swn",
    "*.un~",
    ".*.swp",
    ".*.swo",
    ".*.swn",
    "4913",
]


def _tracked_paths(root_dir: Union[str, Path]) -> Set[Path]:
    """Return git-tracked files under ``root_dir`` and their parent directories.

    Empty when ``root_dir`` is not in a git repository or git is unavailable.
    """
    root = Path(root_dir).resolve()
    try:
        listing = subprocess.run(  # nosec B603 B607 - fixed arguments
            ["git", "-C", str(root), "ls-files", "-z"],
            capture_output=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return set()
    tracked: Set[Path] = set()
    for name in filter(None, os.fsdecode(listing).split("\0")):
        path = root / name
        tracked.add(path)
        tracked.update(p for p in path.parents if root in p.parents)
    return tracked


def _drop_protected(
    dirpath: str,
    dirnames: list,
    filenames: list,
    tracked: Set[Path],
    remove_venvs: bool,
    venv_names: Iterable[str],
) -> Tuple[list, list]:
    """Return the directories and files in ``dirpath`` that may be deleted.

    Kept virtual environments and VCS directories leave ``dirnames`` so the
    walk never enters them.
    """
    here = Path(dirpath).resolve()
    keep = set(DEFAULT_SKIP_TRAVERSE_DIRS)
    if not remove_venvs:
        keep |= set(venv_names)
        keep |= {d for d in dirnames if (here / d / "pyvenv.cfg").is_file()}
    dirnames[:] = [d for d in dirnames if d not in keep]
    return (
        [d for d in dirnames if here / d not in tracked],
        [f for f in filenames if here / f not in tracked],
    )


def matches_any(name: str, patterns: Iterable[str]) -> bool:
    for pat in patterns:
        if fnmatch.fnmatch(name, pat):
            return True
    return False


def _should_remove_directory(
    dirname: str,
    default_dir_names: set,
    default_dir_patterns: list,
    include_dir_patterns: Iterable[str],
    remove_node_modules: bool,
    remove_venvs: bool,
    venv_names: Iterable[str],
) -> bool:
    """Determine if a directory should be removed."""
    return (
        dirname in default_dir_names
        or matches_any(dirname, default_dir_patterns)
        or matches_any(dirname, include_dir_patterns)
        or (remove_node_modules and dirname == "node_modules")
        or (remove_venvs and dirname in set(venv_names))
    )


def _remove_directory(
    dirpath: str,
    dirname: str,
    dry_run: bool,
    verbose: bool,
    stats: dict,
    max_retries: int = 3,
    initial_delay: float = 0.1,
) -> None:
    """Remove a directory and update stats with retry logic for concurrent access."""
    full_d = Path(dirpath) / dirname
    if dry_run:
        if verbose:
            print(f"Would remove directory: {full_d}")
    else:
        # Retry logic with exponential backoff for concurrent access
        for attempt in range(max_retries):
            try:
                shutil.rmtree(full_d, ignore_errors=False)
                stats["dirs_removed"] += 1
                if verbose:
                    print(f"Removed directory: {full_d}")
                break
            except OSError as e:
                if (
                    e.errno in (errno.EBUSY, errno.EACCES, errno.ENOTEMPTY)
                    and attempt < max_retries - 1
                ):
                    # Concurrent access - wait and retry with exponential backoff
                    delay = initial_delay * (2**attempt)
                    if verbose:
                        print(
                            f"Concurrent access detected for {full_d}, retrying in {delay:.2f}s..."
                        )
                    time.sleep(delay)
                else:
                    stats["errors"] += 1
                    print(f"Error removing directory {full_d}: {e}")
                    break
            except Exception as e:
                stats["errors"] += 1
                print(f"Error removing directory {full_d}: {e}")
                break


def _remove_file(
    filepath: str,
    dry_run: bool,
    verbose: bool,
    stats: dict,
    max_retries: int = 3,
    initial_delay: float = 0.1,
) -> None:
    """Remove a file and update stats with retry logic for concurrent access."""
    if dry_run:
        if verbose:
            print(f"Would remove file: {filepath}")
    else:
        # Retry logic with exponential backoff for concurrent access
        for attempt in range(max_retries):
            try:
                os.remove(filepath)
                stats["files_removed"] += 1
                if verbose:
                    print(f"Removed file: {filepath}")
                break
            except OSError as e:
                if (
                    e.errno in (errno.EBUSY, errno.EACCES, errno.ENOENT)
                    and attempt < max_retries - 1
                ):
                    # Concurrent access or file not found - wait and retry with exponential backoff
                    delay = initial_delay * (2**attempt)
                    if verbose:
                        print(
                            f"Concurrent access detected for {filepath}, retrying in {delay:.2f}s..."
                        )
                    time.sleep(delay)
                elif e.errno == errno.ENOENT:
                    # File was deleted by another process - consider this a success
                    stats["files_removed"] += 1
                    if verbose:
                        print(f"File already removed: {filepath}")
                    break
                else:
                    stats["errors"] += 1
                    print(f"Error removing file {filepath}: {e}")
                    break
            except Exception as e:
                stats["errors"] += 1
                print(f"Error removing file {filepath}: {e}")
                break


def _process_directories(
    dirpath: str,
    dirnames: list,
    default_dir_names: set,
    default_dir_patterns: list,
    include_dir_patterns: Iterable[str],
    exclude_dir_patterns: Iterable[str],
    remove_node_modules: bool,
    remove_venvs: bool,
    venv_names: Iterable[str],
    dry_run: bool,
    verbose: bool,
    stats: dict,
) -> None:
    """Process directories in current path."""
    for d in list(dirnames):
        if d in DEFAULT_SKIP_TRAVERSE_DIRS or matches_any(d, exclude_dir_patterns):
            dirnames.remove(d)
            continue

        if _should_remove_directory(
            d,
            default_dir_names,
            default_dir_patterns,
            include_dir_patterns,
            remove_node_modules,
            remove_venvs,
            venv_names,
        ):
            _remove_directory(dirpath, d, dry_run, verbose, stats)
            if d in dirnames:
                dirnames.remove(d)


def _process_files(
    dirpath: str,
    filenames: list,
    default_file_patterns: list,
    include_file_patterns: Iterable[str],
    exclude_file_patterns: Iterable[str],
    dry_run: bool,
    verbose: bool,
    stats: dict,
) -> None:
    """Process files in current path."""
    for f in list(filenames):
        if matches_any(f, exclude_file_patterns):
            continue

        if matches_any(f, default_file_patterns) or matches_any(
            f, include_file_patterns
        ):
            full_f = Path(dirpath) / f
            _remove_file(full_f, dry_run, verbose, stats)


def _should_skip_directory(
    dirpath: str, root_dir: str, max_depth: Optional[int]
) -> bool:
    """Check if directory should be skipped based on depth."""
    if max_depth is None:
        return False
    rel = Path(dirpath).relative_to(Path(root_dir))
    depth = 0 if rel == Path(".") else len(rel.parts)
    if depth > max_depth:
        return True
    return False


def preview_deletions(
    root_dir: str,
    include_dir_patterns: Iterable[str] = (),
    include_file_patterns: Iterable[str] = (),
    exclude_dir_patterns: Iterable[str] = (),
    exclude_file_patterns: Iterable[str] = (),
    remove_node_modules: bool = False,
    remove_venvs: bool = False,
    venv_names: Iterable[str] = (".venv", "venv", ".env", "env"),
    follow_links: bool = False,
    max_depth: Optional[int] = None,
) -> dict:
    """Preview what would be deleted without actually deleting anything.

    Returns detailed information about files and directories that would be removed,
    including file sizes and directory counts for better decision making.
    """
    import os

    stats: Dict[str, Any] = {
        "dirs_to_remove": [],
        "files_to_remove": [],
        "total_files": 0,
        "total_size_bytes": 0,
        "errors": 0,
    }

    default_dir_names = set(DEFAULT_DIR_NAMES) | set(DEFAULT_EXTRA_DIR_NAMES)
    default_dir_patterns = list(DEFAULT_DIR_PATTERNS)
    default_file_patterns = list(DEFAULT_FILE_PATTERNS) + list(
        DEFAULT_EXTRA_FILE_PATTERNS
    )

    tracked = _tracked_paths(root_dir)
    for dirpath, dirnames, filenames in os.walk(
        root_dir, topdown=True, followlinks=follow_links
    ):
        if _should_skip_directory(dirpath, root_dir, max_depth):
            dirnames[:] = []
            continue

        candidates, filenames = _drop_protected(
            dirpath, dirnames, filenames, tracked, remove_venvs, venv_names
        )

        # Process directories for preview
        for d in candidates:
            if d in DEFAULT_SKIP_TRAVERSE_DIRS or matches_any(d, exclude_dir_patterns):
                continue

            if _should_remove_directory(
                d,
                default_dir_names,
                default_dir_patterns,
                include_dir_patterns,
                remove_node_modules,
                remove_venvs,
                venv_names,
            ):
                full_d = Path(dirpath) / d
                dirnames.remove(d)  # counted here; do not walk into it again
                try:
                    # Count files and calculate size in directory
                    dir_size = 0
                    file_count = 0
                    for root, dirs, files in os.walk(full_d):
                        for file in files:
                            file_path = Path(root) / file
                            try:
                                file_size = os.path.getsize(file_path)
                                dir_size += file_size
                                file_count += 1
                            except (OSError, IOError):
                                stats["errors"] += 1

                    stats["dirs_to_remove"].append(
                        {
                            "path": full_d,
                            "file_count": file_count,
                            "size_bytes": dir_size,
                            "size_mb": round(dir_size / (1024 * 1024), 2),
                        }
                    )
                    stats["total_files"] += file_count
                    stats["total_size_bytes"] += dir_size
                except (OSError, IOError):
                    stats["errors"] += 1

        # Process files for preview
        for f in list(filenames):
            if matches_any(f, exclude_file_patterns):
                continue

            if matches_any(f, default_file_patterns) or matches_any(
                f, include_file_patterns
            ):
                full_f = Path(dirpath) / f
                try:
                    file_size = os.path.getsize(full_f)
                    stats["files_to_remove"].append(
                        {
                            "path": full_f,
                            "size_bytes": file_size,
                            "size_kb": round(file_size / 1024, 2),
                        }
                    )
                    stats["total_files"] += 1
                    stats["total_size_bytes"] += file_size
                except (OSError, IOError):
                    stats["errors"] += 1

    return stats


def format_preview(stats: dict, verbose: bool = True) -> None:
    """Format and display deletion preview in a user-friendly way."""
    if verbose:
        print("\n" + "=" * 60)
        print("DELETION PREVIEW")
        print("=" * 60)

        # Summary
        total_size_mb = round(stats["total_size_bytes"] / (1024 * 1024), 2)
        print("\nSUMMARY:")
        print(f"  Files to delete: {len(stats['files_to_remove'])}")
        print(f"  Directories to delete: {len(stats['dirs_to_remove'])}")
        print(f"  Total files affected: {stats['total_files']}")
        print(f"  Total space to free: {total_size_mb} MB")

        if stats["errors"] > 0:
            print(f"  Errors encountered: {stats['errors']}")

        # Directories
        if stats["dirs_to_remove"]:
            print(f"\nDIRECTORIES TO DELETE ({len(stats['dirs_to_remove'])}):")
            for i, dir_info in enumerate(stats["dirs_to_remove"][:10]):  # Show first 10
                print(f"  {i + 1}. {dir_info['path']}")
                print(
                    f"     Files: {dir_info['file_count']}, Size: {dir_info['size_mb']} MB"
                )

            if len(stats["dirs_to_remove"]) > 10:
                print(f"  ... and {len(stats['dirs_to_remove']) - 10} more directories")

        # Files (show largest ones)
        if stats["files_to_remove"]:
            # Sort files by size (largest first)
            sorted_files = sorted(
                stats["files_to_remove"], key=lambda x: x["size_bytes"], reverse=True
            )

            print(
                f"\nLARGEST FILES TO DELETE (showing top 10 of {len(stats['files_to_remove'])}):"
            )
            for i, file_info in enumerate(sorted_files[:10]):
                print(f"  {i + 1}. {file_info['path']}")
                print(f"     Size: {file_info['size_kb']} KB")

        print("\n" + "=" * 60)
        print("Use --dry-run to see this preview without deleting")
        print("Use --yes to proceed with deletion")
        print("=" * 60)


def delete_temporary_items(
    root_dir: str,
    dry_run: bool = False,
    verbose: bool = True,
    include_dir_patterns: Iterable[str] = (),
    include_file_patterns: Iterable[str] = (),
    exclude_dir_patterns: Iterable[str] = (),
    exclude_file_patterns: Iterable[str] = (),
    remove_node_modules: bool = False,
    remove_venvs: bool = False,
    venv_names: Iterable[str] = (".venv", "venv", ".env", "env"),
    follow_links: bool = False,
    max_depth: Optional[int] = None,
) -> dict:
    """Delete common temporary directories and files under root_dir.

    - Removes directories in DEFAULT_DIR_NAMES and those matching DEFAULT_DIR_PATTERNS.
    - Removes files matching DEFAULT_FILE_PATTERNS.
    - Removes directories matching patterns (like '*.egg-info').
    - Specifically tailored for APGI validation app cleanup.

    This function avoids descending into removed directories by modifying dirnames in-place.
    Returns statistics about what was removed.
    """
    stats: Dict[str, Any] = {"dirs_removed": 0, "files_removed": 0, "errors": 0}
    default_dir_names = set(DEFAULT_DIR_NAMES) | set(DEFAULT_EXTRA_DIR_NAMES)
    default_dir_patterns = list(DEFAULT_DIR_PATTERNS)
    default_file_patterns = list(DEFAULT_FILE_PATTERNS) + list(
        DEFAULT_EXTRA_FILE_PATTERNS
    )

    tracked = _tracked_paths(root_dir)
    for dirpath, dirnames, filenames in os.walk(
        root_dir, topdown=True, followlinks=follow_links
    ):
        if _should_skip_directory(dirpath, root_dir, max_depth):
            dirnames[:] = []
            continue

        candidates, filenames = _drop_protected(
            dirpath, dirnames, filenames, tracked, remove_venvs, venv_names
        )

        kept = [
            d
            for d in dirnames
            if d not in candidates and not matches_any(d, exclude_dir_patterns)
        ]
        _process_directories(
            dirpath,
            candidates,
            default_dir_names,
            default_dir_patterns,
            include_dir_patterns,
            exclude_dir_patterns,
            remove_node_modules,
            remove_venvs,
            venv_names,
            dry_run,
            verbose,
            stats,
        )

        dirnames[:] = [d for d in dirnames if d in candidates or d in kept]

        _process_files(
            dirpath,
            filenames,
            default_file_patterns,
            include_file_patterns,
            exclude_file_patterns,
            dry_run,
            verbose,
            stats,
        )

    return stats


def prune_empty_dirs(
    root_dir: str, dry_run: bool = False, verbose: bool = True
) -> None:
    for dirpath, dirnames, filenames in os.walk(root_dir, topdown=False):
        # don't prune the root itself
        if dirpath == root_dir:
            continue
        try:
            if not os.listdir(dirpath):
                if dry_run:
                    if verbose:
                        print(f"Would remove empty directory: {dirpath}")
                else:
                    os.rmdir(dirpath)
                    if verbose:
                        print(f"Removed empty directory: {dirpath}")
        except Exception as e:
            print(f"Error pruning directory {dirpath}: {e}")


def _remove_logs_directory(
    log_dir: Union[str, Path], dry_run: bool, verbose: bool
) -> None:
    """Remove the entire logs directory."""
    if dry_run:
        if verbose:
            print(f"Would remove logs directory: {log_dir}")
    else:
        try:
            shutil.rmtree(log_dir, ignore_errors=False)
            if verbose:
                print(f"Removed logs directory: {log_dir}")
        except Exception as e:
            print(f"Error removing logs directory {log_dir}: {e}")


def _truncate_log_file(file_path: str, dry_run: bool, verbose: bool) -> None:
    """Truncate a log file to 0 bytes."""
    try:
        if dry_run:
            if verbose:
                print(f"Would clear file: {file_path}")
        else:
            with open(file_path, "w"):
                pass
            if verbose:
                print(f"Cleared: {file_path}")
    except Exception as e:
        print(f"Error clearing {file_path}: {str(e)}")


def clear_log_files(
    root_dir: str,
    delete_logs_dir: bool = False,
    dry_run: bool = False,
    verbose: bool = True,
) -> None:
    """Either truncate files under a `logs` dir, or delete the logs directory entirely.

    - If delete_logs_dir is True, the whole logs directory is removed.
    - If False, each file is truncated to 0 bytes.
    """
    log_dir = Path(root_dir) / "logs"

    if not os.path.exists(log_dir):
        if verbose:
            print(f"Log directory not found at: {log_dir}")
        return

    if delete_logs_dir:
        _remove_logs_directory(log_dir, dry_run, verbose)
        return

    for root, dirs, files in os.walk(log_dir):
        for file in files:
            file_path = os.path.join(root, file)
            _truncate_log_file(file_path, dry_run, verbose)


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Remove temporary files and folders from APGI validation project tree"
    )
    p.add_argument(
        "root",
        nargs="?",
        default=None,
        help="Root directory to clean (defaults to the repository root)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be removed without deleting",
    )
    p.add_argument(
        "--preview",
        action="store_true",
        help="Show detailed preview of what would be deleted",
    )
    p.add_argument("--yes", action="store_true", help="Don't prompt for confirmation")
    p.add_argument(
        "--delete-logs",
        action="store_true",
        help="Remove the entire logs directory instead of truncating files",
    )
    p.add_argument("--quiet", action="store_true", help="Reduce output")

    # Advanced controls
    p.add_argument(
        "--include-dir",
        action="append",
        default=[],
        help="Additional directory patterns to remove (glob). Can be passed multiple times.",
    )
    p.add_argument(
        "--include-file",
        action="append",
        default=[],
        help="Additional file patterns to remove (glob). Can be passed multiple times.",
    )
    p.add_argument(
        "--exclude-dir",
        action="append",
        default=[],
        help="Directory patterns to exclude from deletion (glob). Can be passed multiple times.",
    )
    p.add_argument(
        "--exclude-file",
        action="append",
        default=[],
        help="File patterns to exclude from deletion (glob). Can be passed multiple times.",
    )
    p.add_argument(
        "--remove-node-modules",
        action="store_true",
        help="Also remove node_modules directories",
    )
    p.add_argument(
        "--remove-venvs",
        action="store_true",
        help="Also remove common virtualenv directories (.venv, venv, .env, env)",
    )
    p.add_argument(
        "--venv-names",
        nargs="*",
        default=None,
        help="Override names considered virtualenvs (space-separated)",
    )
    p.add_argument(
        "--follow-links",
        action="store_true",
        help="Follow symbolic links during traversal (use with caution)",
    )
    p.add_argument(
        "--max-depth",
        type=int,
        default=None,
        help="Limit traversal depth relative to root (1 = only root level)",
    )
    p.add_argument(
        "--apgi-only",
        action="store_true",
        help="Only remove APGI-specific output files (apgi_*, cache, logs, etc.)",
    )
    p.add_argument(
        "--keep-visualizations",
        action="store_true",
        help="Keep visualization files (*.png, *.html, *.svg)",
    )
    p.add_argument(
        "--keep-reports",
        action="store_true",
        help="Keep report files (*.json, *.html)",
    )
    p.add_argument(
        "--prune-empty-dirs",
        action="store_true",
        help="Remove now-empty directories after cleanup",
    )
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    repo_root = str(Path(__file__).resolve().parents[1])
    root_directory = os.path.abspath(args.root) if args.root else repo_root

    # Validate root directory exists
    if not os.path.exists(root_directory):
        print(f"Error: Root directory does not exist: {root_directory}")
        return 1

    if not os.path.isdir(root_directory):
        print(f"Error: Root path is not a directory: {root_directory}")
        return 1

    dry_run = args.dry_run or args.preview
    verbose = not args.quiet

    # Handle preview option
    if args.preview:
        preview_stats = preview_deletions(
            root_directory,
            include_dir_patterns=args.include_dir,
            include_file_patterns=args.include_file,
            exclude_dir_patterns=args.exclude_dir,
            exclude_file_patterns=args.exclude_file,
            remove_node_modules=args.remove_node_modules,
            remove_venvs=args.remove_venvs,
            venv_names=(
                args.venv_names
                if args.venv_names is not None
                else (".venv", "venv", ".env", "env")
            ),
            follow_links=args.follow_links,
            max_depth=args.max_depth,
        )
        format_preview(preview_stats, verbose=True)
        return 0

    # Handle APGI-specific options
    include_dir_patterns = list(args.include_dir)
    include_file_patterns = list(args.include_file)
    exclude_dir_patterns = list(args.exclude_dir)
    exclude_file_patterns = list(args.exclude_file)

    if args.apgi_only:
        # Only remove APGI-specific files and directories
        include_dir_patterns.extend(
            [
                "apgi_*",
                "cache",
                "logs",
                "screenshots",
                "temp",
                "tmp",
                "output",
                "results",
                "figures",
                "plots",
                "backups",
            ]
        )
        include_file_patterns.extend(
            [
                "apgi_*",
                "debug_*",
                "temp_*",
                "*_temp.*",
                "*_debug.*",
                "*_backup.*",
                "*_copy.*",
                "*_old.*",
                "*_orig.*",
                "*_test.*",
                "*_tmp.*",
            ]
        )
        # Exclude core Python files and important project files
        exclude_file_patterns.extend(
            [
                "*.py",
                "requirements.txt",
                "README*",
                "setup.py",
                "*.md",
                "*.yaml",
                "*.yml",
                "*.cfg",
                "*.ini",
            ]
        )

    if args.keep_visualizations:
        # Keep visualization files
        exclude_file_patterns.extend(
            [
                "*.png",
                "*.jpg",
                "*.jpeg",
                "*.gif",
                "*.svg",
                "*.html",
            ]
        )

    if args.keep_reports:
        # Keep report files
        exclude_file_patterns.extend(
            [
                "*.json",
                "*.html",
                "*.pdf",
            ]
        )

    if not args.yes and not dry_run:
        print(f"About to clean temporary files under: {root_directory}")
        resp = input("Proceed? [y/N]: ").strip().lower()
        if resp not in ("y", "yes"):
            print("Aborted by user.")
            return 1

    if verbose:
        print("Starting cleanup process...")

    venv_names = (
        args.venv_names
        if args.venv_names is not None
        else (".venv", "venv", ".env", "env")
    )
    stats = delete_temporary_items(
        root_directory,
        dry_run=dry_run,
        verbose=verbose,
        include_dir_patterns=include_dir_patterns,
        include_file_patterns=include_file_patterns,
        exclude_dir_patterns=exclude_dir_patterns,
        exclude_file_patterns=exclude_file_patterns,
        remove_node_modules=args.remove_node_modules,
        remove_venvs=args.remove_venvs,
        venv_names=venv_names,
        follow_links=args.follow_links,
        max_depth=args.max_depth,
    )
    clear_log_files(
        root_directory,
        delete_logs_dir=args.delete_logs,
        dry_run=dry_run,
        verbose=verbose,
    )

    if args.prune_empty_dirs:
        prune_empty_dirs(root_directory, dry_run=dry_run, verbose=verbose)

    if verbose:
        print("\nCleanup completed")
        print(f"Directories removed: {stats['dirs_removed']}")
        print(f"Files removed: {stats['files_removed']}")
        if stats["errors"] > 0:
            print(f"Errors encountered: {stats['errors']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
