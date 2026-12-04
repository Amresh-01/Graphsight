# Releasing the Python packages

The viewer and adapter ship together. The root `VERSION` contains the canonical Python release version. A tag named `v<VERSION>` starts `.github/workflows/release.yml`. Only the publish job receives an OIDC token.

## One-time setup on GitHub

Under **Amresh-01/Graphsight → Settings → Environments**, create the environment **pypi** before pushing a release tag. Add a required release reviewer and save the protection rules. Under deployment branches and tags, choose **Selected branches and tags**, then add a **tag** rule for `v*`. Check that the environment displays the saved reviewer and tag rule. The workflow references this environment; its YAML alone cannot configure reviewers.

## One-time setup on PyPI

Sign in as a project owner. Open each project's **Manage → Publishing → Add a new publisher → GitHub** form and save one entry per project.

| Setting | Viewer | Adapter |
|---|---|---|
| Existing PyPI project | [graphsight-pro](https://pypi.org/manage/project/graphsight-pro/settings/publishing/) | [graphsight-pro-langgraph](https://pypi.org/manage/project/graphsight-pro-langgraph/settings/publishing/) |
| Owner | `Amresh-01` | `Amresh-01` |
| Repository name | `Graphsight` | `Graphsight` |
| Workflow filename | `release.yml` | `release.yml` |
| Environment name | `pypi` | `pypi` |

Enter only the filename in the workflow field. PyPI matches all four GitHub fields when exchanging the job's OIDC identity for an upload credential. No PyPI password or API token is needed. [PyPI Trusted Publisher setup](https://docs.pypi.org/trusted-publishers/adding-a-publisher/)

## Cut a release

1. Update `VERSION` to a new, unpublished version and finalize both changelogs in a reviewed PR. Merge it and confirm CI passed.
2. From the intended main commit, run the following in a POSIX shell. Pushing the tag starts the release.

   ```sh
   git switch main
   git pull --ff-only origin main
   tag="v$(cat VERSION)"
   python scripts/check_release.py "$tag"
   git tag -a "$tag" -m "Release $tag"
   git push origin "refs/tags/$tag"
   ```

3. Review the tagged commit and the build job. It builds the bundled frontend, builds a wheel from each sdist, checks the four expected filenames and validates the distributions with Twine. Approve the pending **pypi** deployment once these checks pass.
4. Check both projects' release pages on PyPI. Verify the version, wheel and sdist, and the provenance for each file points to this repository and release workflow. The publisher generates attestations during upload. If an upload fails partway, inspect both PyPI file lists before retrying; PyPI filenames cannot be overwritten.
