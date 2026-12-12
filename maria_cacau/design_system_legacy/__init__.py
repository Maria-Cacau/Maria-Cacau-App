from importlib.resources import files


def asset(relative_path: str) -> str:
    """Resolve a path inside the package's assets folder to a filesystem path."""
    return str(files("maria_cacau.design_system_legacy") / "assets" / relative_path)
