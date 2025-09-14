import re
from copier import Worker # noqa: F401 (imported to document context)


package_name = "{{ package_name }}"
package_module = "{{ package_module }}"


if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", package_name):
    raise ValueError("package_name must be kebab-case, e.g. my-lib or awesome-tool")
if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", package_module):
    raise ValueError("package_module must be a valid Python identifier (snake_case)")