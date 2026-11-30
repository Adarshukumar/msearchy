# Connect GitHub to PyPI for msearchy

This bundle adds a GitHub Actions workflow and a Python version checker. It does not authenticate your accounts or publish automatically until you complete setup.

## 1. Add the files to your repository

Extract this ZIP and copy `.github/` and `scripts/` into your local `msearchy` GitHub checkout. Preserve existing files and include hidden files. The full updated project is in the earlier `msearchy-pypi-release.zip` under `source/`; use that if you also need its packaging and README corrections. Review those changes before committing.

Run from the repository root:

```bash
git status
git add .github/workflows/publish.yml scripts/verify_release.py
git diff --cached
git commit -m "Add automatic PyPI publishing"
git push origin main
```

Use your actual branch name instead of `main` if different. If you are also adding the updated project source, stage and review those files too before committing. Never commit credentials.

## 2. Configure PyPI Trusted Publishing

No PyPI token is needed for this workflow. Sign in to PyPI as the project owner.

- If `msearchy` has **not** been published: your PyPI account → **Publishing** → add a **pending publisher** for GitHub Actions. A pending publisher does not reserve the name.
- If `msearchy` **already exists** and you own it: Your projects → **msearchy → Manage → Publishing** → add a GitHub publisher.

Use these exact values for your `Adarshukumar/msearchy` repository:

| Setting | Value |
| --- | --- |
| PyPI project name (pending only) | `msearchy` |
| Owner | `Adarshukumar` |
| Repository | `msearchy` |
| Workflow filename | `publish.yml` |
| GitHub environment | `pypi` |

In your GitHub repository's Settings → Environments, configure an environment named `pypi`. Add tag/branch restrictions and required reviewers if available and appropriate. If you use a different repository, use its actual owner and name on PyPI. See the [PyPI Trusted Publishers documentation](https://docs.pypi.org/trusted-publishers/).

## 3. Publish version 2.0.0

If `2.0.0` has **not** already been published, and the updated source and workflow are committed and pushed, create and push this tag from the commit you intend to release:

```bash
git tag v2.0.0
git push origin v2.0.0
```

Open GitHub → **Actions → Publish to PyPI** to check the build and publication. If the environment requires approval, approve the run. Then verify the PyPI project page. The workflow builds a wheel and source distribution; it does not run tests. No release happens on an ordinary commit alone.

## 4. Future releases

If `2.0.0` is already on PyPI, do not use that version again. For a new release such as `2.0.1`:

1. Change the version to `2.0.1` in **both** `pyproject.toml` and `searchy/__init__.py`; update the hard-coded Wikipedia User-Agent version in `searchy/providers/wikipedia.py` and any release notes as needed.
2. Review the changes, commit and push your branch.
3. Create and push the matching tag:

   ```bash
   git tag v2.0.1
   git push origin v2.0.1
   ```

The tag must match both package version declarations or the workflow stops. PyPI does not permit overwriting an uploaded distribution; if an upload partially fails, inspect PyPI before retrying. Users must explicitly upgrade with `python -m pip install --upgrade msearchy`.

This workflow was prepared but has not been connected to your accounts or exercised against PyPI. Always check the GitHub Actions log and the PyPI project page.
