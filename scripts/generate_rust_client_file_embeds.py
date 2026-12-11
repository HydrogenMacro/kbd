#!/usr/bin/env python3
from pathlib import Path
import mimetypes

# gens code and calcs frontend dist bundle size
def walk(current_dir: Path) -> tuple[str, int]:
    bytes = 0
    files = []
    subdirs = []
    for item in current_dir.iterdir():
        if item.is_file():
            bytes += item.stat().st_size
            mime_type, _ = mimetypes.guess_type(str(item.name))
            item_name = f"\"{str(item.name)}\""
            files.append(f"({item_name}, File::with_content_type(\"{mime_type}\", include_bytes!(\"{str(item.absolute())}\")))")
        if item.is_dir():
            subdir_code, subdir_size = walk(item)
            subdirs.append((item.name, subdir_code))
            bytes += subdir_size
    subdirs_code = [f"(\"{subdir_name}\", {subdir_contents})," for (subdir_name, subdir_contents) in subdirs]
    return (f"""Directory {{
            files: &[{", ".join(files)}],
            sub_directories: &[{", ".join(subdirs_code)}]
        }}""", bytes)

fs_val, bytes = walk(Path("frontend/dist/client"))
code = f"""
use picoserve::response::{{Directory, File}};
pub const FRONTEND_FILES: Directory = {fs_val};
"""
print(f"Frontend dist is {bytes // 1000} kb")

with open("firmware/src/generated/frontend_files.rs", "w") as out:
    out.write(code)