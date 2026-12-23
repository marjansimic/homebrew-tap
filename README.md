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

Update the commit SHA and version in `Formula/psps.rb` together. The version must match `psps --version`. Run `brew test marjansimic/tap/psps` after installing the new version.
