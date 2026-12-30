#!/usr/bin/env python3
"""Static validation for audiovisual skills and their generic support files."""
from __future__ import annotations
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILLS=[
 "cinematic-3d-drone-film","geospatial-city-reconstruction","immersive-spatial-web",
 "hybrid-vfx-matchmove","character-continuity-multishot","narration-driven-motion-essay",
 "procedural-animation-sound","generative-animation-pipeline","optical-illusion-vfx",
 "spatial-video-4dgs","ai-film-production-governance","rust3d-agent-studio"
]
errors=[]
for folder in SKILLS:
 path=ROOT/folder/"SKILL.md"
 if not path.is_file(): errors.append(f"Missing skill: {path.relative_to(ROOT)}"); continue
 text=path.read_text(encoding="utf-8")
 if len(text.splitlines())>500: errors.append(f"Skill exceeds 500 lines: {path.relative_to(ROOT)}")
 if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
  errors.append(f"Invalid frontmatter: {path.relative_to(ROOT)}")

# Parse JSON fixtures and compile first-party Python without importing runtime dependencies.
for path in ROOT.glob("**/*.json"):
 if ".git" in path.parts: continue
 try: json.loads(path.read_text(encoding="utf-8"))
 except Exception as exc: errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

python_roots=[
 ROOT/"geospatial-city-reconstruction",
 ROOT/"cinematic-3d-drone-film",
 ROOT/"rust3d-agent-studio",
 ROOT/"tools",
]
for base in python_roots:
 for path in base.glob("**/*.py"):
  try: compile(path.read_text(encoding="utf-8"),str(path),"exec")
  except Exception as exc: errors.append(f"Python syntax {path.relative_to(ROOT)}: {exc}")

# Scan only the modules introduced/maintained by this audiovisual change.
# The wider repository has independent test fixtures that intentionally contain
# fake credential strings to test their own redaction logic.
scan_roots=[ROOT/name for name in SKILLS]
scan_roots += [
 ROOT/"upstream", ROOT/"agents"/"ts-video-producer", ROOT/"agents"/"ts-spatial-experience-director",
 ROOT/"mcps", ROOT/"workflows", ROOT/"video-production-engine",
 ROOT/"audio-sound-design", ROOT/"motion-design", ROOT/"motion-systems"
]
secret_patterns=[
 re.compile(r"(?i)(?:api[_-]?key|access[_-]?token|secret)\s*[:=]\s*['\"][A-Za-z0-9_-]{24,}"),
 re.compile(r"(?i)\bsk-[A-Za-z0-9]{20,}\b"),
 re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
 re.compile(r"\b4dg_[0-9a-f]{40}\b"),
]
suffixes={".md",".py",".json",".ts",".tsx",".js",".yaml",".yml",".sh"}
for base in scan_roots:
 if not base.exists(): continue
 candidates=[base] if base.is_file() else base.rglob("*")
 for path in candidates:
  if not path.is_file() or path.suffix.lower() not in suffixes: continue
  content=path.read_text(encoding="utf-8",errors="ignore")
  if any(pattern.search(content) for pattern in secret_patterns):
   errors.append(f"Possible embedded credential: {path.relative_to(ROOT)}")

required=[
 "upstream/mromidev/claude-blender-skills/LICENSE",
 "upstream/vargHQ/skills/LICENSE",
 "upstream/worldlabsai/skills/LICENSE",
 "upstream/Kotohibi/ai-wide-area-modeling/LICENSE",
 "upstream/EL4CTEO/blender-skills/LICENSE",
 "upstream/snmzzcenk/4dgspl-tools/LICENSE",
 "upstream/eedali/Rust3D/LICENSE-MIT",
 "upstream/eedali/Rust3D/LICENSE-APACHE",
]
for relative in required:
 if not (ROOT/relative).is_file(): errors.append(f"Missing upstream license: {relative}")

if errors:
 print("\n".join(errors))
 raise SystemExit(1)
print(f"Validated {len(SKILLS)} TS audiovisual skills, JSON fixtures, first-party Python and upstream license files.")
