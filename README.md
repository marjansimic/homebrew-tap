# Marjan’s Homebrew tap

Install [psps](https://github.com/marjansimic/psps), a CLI that turns plain English into Git commands for review.

```sh
brew tap marjansimic/tap
brew trust --formula marjansimic/tap/psps
brew install marjansimic/tap/psps
psps --setup
```

To update, run `brew update` followed by `brew upgrade marjansimic/tap/psps`.

## Releasing psps

Publish a stable GitHub release in [psps](https://github.com/marjansimic/psps) with a tag such as `v0.5.2`. The version in both `package.json` and `psps.js` must match the tag.

[Update psps](https://github.com/marjansimic/homebrew-tap/actions/workflows/update-psps.yml) checks the latest stable release hourly and commits the formula version and pinned Git revision together. To sync immediately, select **Run workflow** on `main`. If GitHub disables the schedule after 60 days of inactivity, re-enable the workflow there.

After upgrading, run `brew test marjansimic/tap/psps` to check the installed CLI.
