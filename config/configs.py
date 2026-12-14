from pathlib import Path as p

HERE = p(__file__).parent
ROOT = HERE.parent

TOP_SITES_DIR = p.joinpath(ROOT, "top_sites")
NSFW_SITES_DIR = p.joinpath(ROOT, "nsfw_blacklist")

FILTERED_SITES_DIR = p.joinpath(ROOT, "data")
SFW_DATA_FILE = p.joinpath(FILTERED_SITES_DIR, "sfw.txt")
NSFW_DATA_FILE = p.joinpath(FILTERED_SITES_DIR, "nsfw.txt")