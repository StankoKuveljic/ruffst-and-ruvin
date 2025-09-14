import re
from copier import Worker # noqa: F401 (imported to document context)


slug = "{{ project_slug }}"
package = "{{ package_name }}"


if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
    raise ValueError("project_slug must be kebab-case, e.g. my-lib or awesome-tool")
if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", package):
    raise ValueError("package_name must be a valid Python identifier (snake_case)")