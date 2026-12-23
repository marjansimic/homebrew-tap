class Psps < Formula
  desc "Turn natural language requests into Git commands for review"
  homepage "https://github.com/marjansimic/psps"
  url "https://github.com/marjansimic/psps.git",
      revision: "8fb6a5182ed041972106a12e05313a93be5d1aac"
  version "0.5.1"
  license "MIT"

  depends_on "node"

  def install
    libexec.install "psps.js", "package.json"
    bin.install_symlink libexec/"psps.js" => "psps"
  end

  test do
    assert_equal version.to_s, shell_output("#{bin}/psps --version").strip
    assert_match "cherry pick", shell_output("#{bin}/psps --help")
  end
end
