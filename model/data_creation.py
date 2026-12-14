from pathlib import Path
import typing
import re
import csv

from config import configs as c

SizeLiteral = typing.Literal["KB", "MB", "GB"]

str_to_size = {
  "KB": 1 <<10,
  "MB": 1 << 20,
  "GB": 1 <<30
}

commtented_lines_chars = {
  "!", "#", ";", "["
}

def stream_large_file(filename: Path, chunk_size: str):
  if chunk_size[-2:] not in typing.get_args(SizeLiteral):
    raise ValueError(f"invalid chunk size {chunk_size}, must be one of {SizeLiteral}")
  if filename.exists() is False:
    return FileNotFoundError(f"file {filename} does not exists")
  number, unit = chunk_size[:-2], chunk_size[-2:]
  if not number.isdigit() or int(number) <= 0:
    raise ValueError(f"invalid chunk size{chunk_size}")

  chunk_size = str_to_size[unit] * int(number)
  print(chunk_size)


def line_cleaner(dirty_line: str):
  washed_line = re.sub(r'[^a-z0-9.-]', '', dirty_line.lower())
  # chopped: list = [piece for piece in washed_line.split(".") if len(piece) > 1]
  # return " ".join(chopped)
  return washed_line

def create_nsfw_domain_file(source_dir: Path):
  if source_dir.exists() is False:
    return f"file {source_dir} does not exists"

  c.FILTERED_SITES_DIR.mkdir(parents=True, exist_ok=True)
  c.NSFW_DATA_FILE.touch(exist_ok=True); c.NSFW_DATA_FILE.write_text("")

  with open(c.NSFW_DATA_FILE, 'a') as f_b:
    for source_file in source_dir.glob("*.txt"):
      with open(source_file, 'r', encoding='utf-8') as s_f:
        while (line := s_f.readline(1<<10)):
          if line[0] in commtented_lines_chars:
            continue
          
          line: str = line_cleaner(line)
          f_b.write(line + "\n")

def create_sfw_domain_file(source_dir: Path):
  c.FILTERED_SITES_DIR.mkdir(parents=True, exist_ok=True)
  c.SFW_DATA_FILE.touch(exist_ok=True); c.SFW_DATA_FILE.write_text("")

  nsfw = {nsfw_site.strip() for nsfw_site in open(c.NSFW_DATA_FILE, 'r', encoding="utf-8")}
  sfw = [row[1] for row in csv.reader(open(source_dir, 'r', encoding="utf-8")) if row[1] not in nsfw]

  intersection_found = [row[1] for row in csv.reader(open(source_dir, 'r', encoding="utf-8")) if row[1] in nsfw]
  print(f"found {len(intersection_found)} number of common sites")

  with open(c.SFW_DATA_FILE, 'w') as sfw_file:
    sfw_file.writelines(line + "\n" for line in sfw)

if __name__ == "__main__":
  # stream_large_file(Path(r"C:\Users\yasir\OneDrive\Documents\python_codes\dns-warden\nsfw_blacklist\nsfw_adblock.txt"), "1KB")
  create_nsfw_domain_file(Path(r"C:\Users\yasir\Documents\python_codes\dns-warden\nsfw_blacklist"))
  create_sfw_domain_file("top_sites/top-1m.csv")