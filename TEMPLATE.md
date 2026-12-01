# Using this template

This repository is the winplaybox-npm template for **Python / PyPI** packages. Create a new repository from it under the `winplaybox-npm` organization:

```sh
gh repo create winplaybox-npm/<repo> --public --template winplaybox-npm/template-python-pypi
```

The publish workflow does nothing in the template itself. It only runs once the repository is created from the template.

## Checklist

1. Check the package name is free: `curl -s -o /dev/null -w "%{http_code}" https://pypi.org/pypi/<name>/json` must print 404.
2. Replace every `my-package` / `my_package` placeholder: `grep -rn "my-package\|my_package" .`
   Files: `pyproject.toml`, `README.md`, `.github/workflows/*.yml`, and rename `src/my_package/`.
3. Write the README description, usage and API sections, and the first `CHANGELOG.md` entry.
4. Replace the example code and tests with the real package.
5. Enable vulnerability alerts and private vulnerability reporting:
   `gh api -X PUT repos/winplaybox-npm/<repo>/vulnerability-alerts` and
   `gh api -X PUT repos/winplaybox-npm/<repo>/private-vulnerability-reporting`
6. Set the repo description, topics and homepage (the registry page).
1. Create the GitHub environment: `gh api -X PUT repos/winplaybox-npm/<repo>/environments/pypi`.
2. On pypi.org → Publishing, add a pending publisher: owner `winplaybox-npm`, repository `<repo>`, workflow `publish.yml`, environment `pypi`.
3. Create the GitHub release `v0.1.0`.
Delete this file once the checklist is done.
