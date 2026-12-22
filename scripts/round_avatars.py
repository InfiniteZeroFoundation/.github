"""Make crisp circular avatars for the org profile README.

Reads profile/avatars/contributors.txt, downloads each GitHub avatar at
192px, masks it to an anti-aliased circle with a transparent background,
and writes profile/avatars/<login>.png. Run by .github/workflows/avatars.yml.
"""
import io
import pathlib
import urllib.request

from PIL import Image, ImageDraw

SIZE = 192
SUPER = 4  # supersample the mask so the circle edge is smooth
ROOT = pathlib.Path(__file__).resolve().parent.parent / "profile" / "avatars"


def logins():
    for line in (ROOT / "contributors.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            yield line


def circle(img):
    img = img.convert("RGBA").resize((SIZE, SIZE), Image.LANCZOS)
    mask = Image.new("L", (SIZE * SUPER, SIZE * SUPER), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, SIZE * SUPER - 1, SIZE * SUPER - 1), fill=255)
    mask = mask.resize((SIZE, SIZE), Image.LANCZOS)
    out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def main():
    for login in logins():
        url = f"https://github.com/{login}.png?size={SIZE}"
        req = urllib.request.Request(url, headers={"User-Agent": "avatar-workflow"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        circle(Image.open(io.BytesIO(data))).save(ROOT / f"{login}.png", optimize=True)
        print("wrote", login)


if __name__ == "__main__":
    main()
