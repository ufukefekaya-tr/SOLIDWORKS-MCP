"""Bu sürümdeki kaynak dosyalarını ve belgelenen sayıları çevrimdışı doğrular."""
from hashlib import sha256
from pathlib import Path
from io import BytesIO
import re
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = "fd03a7f78eba1071eb5b60ce809811db99a8137e"


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read(path):
    return path.read_text(encoding="utf-8")


files = git("ls-tree", "-r", "--name-only", BASE).decode().splitlines()
queries = "".join(f"{BASE}:{name}\n" for name in files).encode()
blobs = BytesIO(subprocess.check_output(
    ["git", "cat-file", "--batch"], cwd=ROOT, input=queries
))
for name in files:
    _, kind, size = blobs.readline().split()
    check(kind == b"blob", f"Kaynak nesnesi beklenmedik türde: {name}")
    original = blobs.read(int(size))
    check(blobs.read(1) == b"\n", "Git çıktısı eksik.")
    local = ROOT / ("README.en.md" if name == "README.md" else name)
    check(local.is_file() and local.read_bytes() == original,
          f"Kaynak dosya eksik veya değişmiş: {name}")
print(f"Kaynak ile aynı içerik: {len(files)} dosya")
print("README.en.md SHA-256:", sha256((ROOT / "README.en.md").read_bytes()).hexdigest())

catalog = read(ROOT / "docs/tools.md")
groups = re.findall(r"^## (\w+)$", catalog, re.M)
documented = re.findall(r"^### `(\w+)`", catalog, re.M)
tools = ROOT / "src/SolidWorksMcp.Server/Tools"
names = [name for p in tools.rglob("*.cs")
         for name in re.findall(r'\[McpServerTool\(Name = "(\w+)"', read(p))]
check(len(groups) == len(set(groups)) == 15, "Grup sayısını inceleyin.")
check(sorted(names) == sorted(documented) and len(names) == len(set(names)) == 161,
      "Katalog ve araç tanımları uyuşmuyor.")
print(f"{len(groups)} grup, {len(names)} araç. Katalog ve C# adları aynı.")

table = read(ROOT / "README.en.md").split("### Live test status")[1].split("### Known issues")[0]
rows = [int(x) for x in re.findall(r"\| (\d+) \|$", table, re.M)]
check(len(rows) == 21 and sum(rows) == 425, "Özgün README toplamını inceleyin.")

# Bu sürümde aynı dosyada çevrimdışı test sınıfları da var.
tests = ROOT / "tests/SolidWorksMcp.LiveTests"
classes = {}
for path in tests.glob("*LiveTests.cs"):
    for name, body in re.findall(
        r"^public class (\w+LiveTests)\(LiveFixture fx\) : LiveTest\(fx\)\s*\{(.*?)^\}",
        read(path), re.M | re.S
    ):
        classes[name] = tuple(len(re.findall(r"^\s*\[" + attr + r"\b", body, re.M))
                              for attr in ("Fact", "Theory", "InlineData"))
facts, theories, examples = map(sum, zip(*classes.values()))
check(len(classes) == 25 and (facts, theories, examples) == (423, 1, 2),
      "Canlı test sınıflarını inceleyin.")
check(classes["SimulationLiveTests"] == (17, 0, 0), "SimulationLiveTests sayısı değişti.")
print(f"README: {len(rows)} satır, toplam {sum(rows)}. Kaynak: {facts} Fact + {examples} InlineData.")
print("Statik kontrol tamamlandı. SOLIDWORKS ve canlı testler çalıştırılmadı.")
