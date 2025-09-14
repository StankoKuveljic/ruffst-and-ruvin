from importlib.metadata import version, PackageNotFoundError


try:
    __version__ = version("{{ project_slug }}")
except PackageNotFoundError: # during local dev
    __version__ = "0.0.0"
