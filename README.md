# Marjan’s Homebrew tap

Sign in with a GitHub account that can read both this tap and [psps](https://github.com/marjansimic/psps). If HTTPS Git access already works, skip the first two commands.

```sh
gh auth login
gh auth setup-git
brew tap marjansimic/tap
brew trust --formula marjansimic/tap/psps
brew install marjansimic/tap/psps
psps --setup
```

To update, run `brew update` followed by `brew upgrade marjansimic/tap/psps`.

## Releasing psps

Update the commit SHA and version in `Formula/psps.rb` together. The version must match `psps --version`. Run `brew test marjansimic/tap/psps` after installing the new version.
