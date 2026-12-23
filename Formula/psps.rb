class Psps < Formula
  desc "Turn natural language requests into Git commands for review"
  homepage "https://github.com/marjansimic/psps"
  url "https://github.com/marjansimic/psps.git",
      revision: "f10287516de6687857d8b696b880115fe4717ee9"
  version "0.1.0"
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
