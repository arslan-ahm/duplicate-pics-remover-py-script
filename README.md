<div align="center">
  <h1>🖼️ PCIS Duplicate Remover</h1>
  <p><strong>Scan · Detect · Clean · Rename</strong></p>

  <p>
    <img src="https://img.shields.io/badge/python-3.11%2B-blue?style=flat&logo=python&logoColor=white" alt="Python 3.11+">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat" alt="License MIT">
    <img src="https://img.shields.io/badge/deps-Pillow-ff69b4?style=flat" alt="Deps">
    <img src="https://img.shields.io/badge/platform-windows%20%7C%20linux%20%7C%20macos-lightgrey" alt="Platform">
  </p>

  <p>A lightweight Python utility that <b>removes exact duplicate images</b> from a folder and <b>renames the survivors sequentially</b> — perfect for cleaning up extracted sprites, assets, or photo collections.</p>

  <hr style="max-width: 600px;">
</div>

---

## ✦ At a Glance

| What | How |
|------|-----|
| **🔍 Detect** | MD5 hash of raw pixel data — only exact visual dupes |
| **🗑️ Clean** | Duplicates are deleted automatically |
| **🏷️ Rename** | Survivors become `character_001.png`, `character_002.png` … |
| **📂 Formats** | PNG · JPG · JPEG · BMP · WebP |
| **🛡️ Safety** | Corrupted files are skipped gracefully |

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/arslan-ahm/duplicate-pics-remover-py-script.git
cd duplicate-pics-remover-py-script

# 2. Install (choose one)
uv sync
# or
pip install -r requirements.txt

# 3. Drop your images into ./photo/
# 4. Run
uv run main.py
```

> 💡 **No edits needed** — the script points to `./photo/` by default.  
> To use a different folder, change the path in `main.py`:
> ```python
> deduplicate_images("./your-folder")
> ```

---

## 📸 Before & After

```
📂 photo/                           📂 photo/
 ┣ 🖼️ sprite_01.png                 ┣ 🖼️ character_001.png
 ┣ 🖼️ sprite_01_copy.png   ← dup   ┣ 🖼️ character_002.png
 ┣ 🖼️ sprite_02.png                 ┗ 🖼️ character_003.png
 ┣ 🖼️ duplicate_of_2.png   ← dup
 ┗ 🖼️ unique_sprite.png
```

---

## ⚙️ How It Works

```
                    ┌──────────┐
                    │  Start   │
                    └────┬─────┘
                         ↓
              ┌──────────────────┐
              │  Scan directory   │
              │  for images       │
              └────────┬─────────┘
                       ↓
              ┌──────────────────┐
              │  Open & convert   │
              │  to RGB bytes     │
              └────────┬─────────┘
                       ↓
              ┌──────────────────┐
              │  MD5 hash pixels  │
              └────────┬─────────┘
                       ↓
               ┌───────┴───────┐
               │  Hash seen?    │
               └───────┬───────┘
              ┌────────┴────────┐
              ↓                 ↓
      ┌─────────────┐   ┌──────────────┐
      │  Delete file │   │  Keep & log  │
      │  (duplicate) │   │  hash        │
      └─────────────┘   └──────────────┘
              ↓                 ↓
      ┌────────────────────────────┐
      │  Rename survivors →        │
      │  character_001, 002, …     │
      └────────────────────────────┘
              ↓
            ✅ Done
```

---

## 📁 Project Structure

```
duplicate-pics-remover-py-script/
├── main.py             # ⚡ Entry point — deduplication logic
├── pyproject.toml      # 📦 Project metadata & dependencies
├── README.md           # 📖 You are here
├── .gitignore          # 🙈 Ignores photo/ & virtual envs
└── photo/              # 🖼️ Your images (gitignored)
```

---

## 🧰 Built With

| Tool | Why |
|------|-----|
| [Python 3.11+](https://python.org) | Runtime |
| [Pillow](https://python-pillow.org) | Image loading & pixel access |
| `hashlib` (stdlib) | MD5 hashing of pixel bytes |
| `os` (stdlib) | File operations & renaming |

---

## 📌 Notes

- **Exact match only** — two images with different compression levels or dimensions are treated as unique, even if they look the same to the eye.
- The `photo/` folder is gitignored — your images stay local and safe.
- You can point the script at **any** directory — just change the argument to `deduplicate_images()`.

---

<div align="center">
  <sub>Built with ☕ & Python · Open source · Free to use & modify</sub>
</div>
