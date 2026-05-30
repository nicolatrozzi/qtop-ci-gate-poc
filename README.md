# qtop CI gate proof of concept

This repository is a small provider-neutral proof of concept for the CI shape
used in the qtop Challenge #6 proposal.

The important property is that GitHub Actions, GitLab CI, and local developers
all call the same repository-owned command:

```bash
make ci
```

The CI providers stay thin. The validation policy lives in the repository.

