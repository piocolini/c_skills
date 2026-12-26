from pathlib import Path

EXCLUDED_DIRS = {".git", "decks", ".obsidian", ".anki-research"}

def scan_vault(vault_path: Path) -> list[Path]:
    paths = []
    for item in vault_path.rglob(pattern="*.md"):
        if not EXCLUDED_DIRS.isdisjoint(item.relative_to(vault_path).parts) or not item.is_file():
            continue
        paths.append(item.relative_to(vault_path))
    return paths


if __name__ == "__main__":
    print(scan_vault(Path("D:\\Obsidian Vault")))
