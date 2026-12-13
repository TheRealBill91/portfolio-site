"""Compose the computer room and export aligned WebP and optional PNG layers."""

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs/computer-room/source"
PUBLIC = ROOT / "public/computer-room"

# Trace coordinates on the review images. All masks scale to the output together.
ROOMS = {
    "desktop": {
        "trace_size": (950, 617),
        "sizes": [(756, 491), (1512, 982)],
        "cat": [(18, 516), (25, 491), (41, 474), (65, 459), (93, 457),
                (113, 463), (130, 476), (151, 478), (154, 493), (148, 519),
                (129, 532), (106, 535), (36, 537), (19, 528)],
        "leaves": [(170, 197), (189, 201), (205, 196), (221, 214),
                   (207, 241), (197, 261), (185, 252), (184, 234)],
        "window": [(0, 0), (103, 0), (123, 29), (123, 378), (0, 418)],
        "window_spill": (0, 22, 466, 520),
        "screens": [[(359, 309), (518, 312), (518, 403), (359, 403)],
                    [(534, 311), (706, 308), (706, 402), (534, 401)]],
        "screen_spill": (314, 290, 748, 498),
        "shade": [(243, 346), (249, 337), (277, 325), (302, 320),
                  (314, 325), (309, 336), (281, 349), (252, 354)],
        "beam": [(248, 347), (310, 332), (415, 472), (164, 490)],
        "pool": (153, 416, 443, 515),
    },
    "phone": {
        "trace_size": (375, 820),
        "sizes": [(402, 874), (804, 1748)],
        "cat": [(4, 698), (9, 680), (23, 667), (41, 662), (55, 664),
                (70, 673), (84, 672), (97, 678), (99, 698), (92, 709),
                (76, 718), (28, 719), (10, 714)],
        "leaves": [(37, 171), (48, 173), (56, 188), (55, 209),
                   (49, 234), (37, 227), (37, 205)],
        "window": [(0, 20), (19, 69), (25, 429), (0, 421)],
        "window_spill": (0, 67, 157, 555),
        "screens": [[(156, 454), (344, 454), (344, 545), (156, 545)]],
        "screen_spill": (136, 429, 369, 623),
        "shade": [(78, 493), (86, 486), (102, 479), (122, 477),
                  (135, 479), (135, 487), (124, 496), (96, 503), (81, 503)],
        "beam": [(82, 500), (130, 484), (213, 614), (22, 633)],
        "pool": (23, 555, 225, 653),
    },
}


class Masks:
    def __init__(self, size, trace_size):
        self.size = size
        self.scale_x = size[0] / trace_size[0]
        self.scale_y = size[1] / trace_size[1]

    def point(self, x, y):
        return round(x * self.scale_x), round(y * self.scale_y)

    def polygon(self, *polygons, feather=0):
        mask = Image.new("L", self.size)
        draw = ImageDraw.Draw(mask)
        for polygon in polygons:
            draw.polygon([self.point(*point) for point in polygon], fill=255)
        return mask.filter(ImageFilter.GaussianBlur(feather * self.scale_x))

    def glow(self, bounds):
        left, top, right, bottom = bounds
        x, y = self.point(left, top)
        width, height = self.point(right - left, bottom - top)
        # A smooth falloff confined to the ellipse's bounds.
        distances = np.linspace(-1, 1, height)[:, None] ** 2
        distances = distances + np.linspace(-1, 1, width)[None, :] ** 2
        falloff = (1 - distances.clip(0, 1)) ** 2
        mask = Image.new("L", self.size)
        mask.paste(Image.fromarray((falloff * 255).astype("uint8")), (x, y))
        return mask


def tinted_layer(source, mask, strength):
    layer = source.convert("RGBA")
    layer.putalpha(mask.point(lambda value: round(value * strength)))
    return layer


def wash(size, color, opacity):
    return Image.new("RGBA", size, (*color, round(opacity * 255)))


def lift_sprite(plate, mask):
    """Lift a sprite and reconstruct the small area behind it from neighboring pixels."""
    sprite = tinted_layer(plate, mask, 1)
    pixels = np.asarray(plate).copy()
    selection = np.asarray(mask)
    _, top, _, bottom = mask.getbbox()
    for y in range(top, bottom):
        span = np.flatnonzero(selection[y])
        if span.size:
            start, end = span[0], span[-1] + 1
            left = pixels[y, max(0, start - 2)]
            right = pixels[y, min(pixels.shape[1] - 1, end + 1)]
            pixels[y, start:end] = np.linspace(left, right, end - start)
    return Image.fromarray(pixels), sprite


def combine(size, layers):
    result = Image.new("RGBA", size)
    for layer in layers:
        result.alpha_composite(layer)
    return result


def render_room(name, room):
    size = room["sizes"][-1]
    original = Image.open(SOURCE / f"{name}.png").convert("RGB")
    original = original.resize(size, Image.Resampling.LANCZOS)
    masks = Masks(size, room["trace_size"])

    plate, cat = lift_sprite(original, masks.polygon(room["cat"]))
    plate, leaves = lift_sprite(plate, masks.polygon(room["leaves"]))
    geometry = {"room": plate.convert("RGBA"), "cat": cat, "leaves": leaves}

    cold = Image.new("RGB", size, (64, 119, 203))
    day = {
        "ambient": wash(size, (126, 180, 220), 0.045),
        "window": tinted_layer(cold, masks.glow(room["window_spill"]), 0.11),
    }

    moonlit = Image.blend(original, Image.new("RGB", size, (21, 63, 134)), 0.33)
    warm = Image.blend(original, Image.new("RGB", size, (255, 146, 43)), 0.21)
    amber = Image.new("RGB", size, (233, 139, 53))
    night = {
        "ambient": wash(size, (6, 12, 32), 0.81),
        "window": combine(size, [
            tinted_layer(moonlit, masks.polygon(room["window"], feather=0.9), 0.29),
            tinted_layer(cold, masks.glow(room["window_spill"]), 0.11),
        ]),
        "screens": combine(size, [
            tinted_layer(cold, masks.glow(room["screen_spill"]), 0.29),
            tinted_layer(moonlit, masks.polygon(*room["screens"], feather=0.6), 0.85),
        ]),
        "lamp": combine(size, [
            tinted_layer(warm, masks.glow(room["pool"]), 0.99),
            tinted_layer(amber, masks.polygon(room["beam"], feather=14), 0.09),
            tinted_layer(warm, masks.polygon(room["shade"], feather=0.9), 1),
        ]),
    }
    return geometry, {"day": day, "night": night}


def export_room(name, room, layer_root):
    geometry, themes = render_room(name, room)
    size = room["sizes"][-1]
    for theme, lighting in themes.items():
        frame = combine(size, [*geometry.values(), *lighting.values()]).convert("RGB")
        for width, height in room["sizes"]:
            path = PUBLIC / f"{name}-{theme}-{width}.webp"
            frame.resize((width, height), Image.Resampling.LANCZOS).save(
                path, "WEBP", quality=85, method=6
            )
            print(f"{path.name}  {width} × {height}  {path.stat().st_size:,} bytes")

    # Overlay only the unlit portion of the night plate when the lamp is off.
    night = themes["night"]
    unlit = combine(size, [*geometry.values(), night["ambient"], night["window"], night["screens"]])
    mask = night["lamp"].getchannel("A").point(lambda a: min(255, a * 32))
    unlit.putalpha(mask)
    unlit.save(PUBLIC / f"{name}-lamp-off.webp", "WEBP", quality=85, method=6)

    if layer_root:
        destination = layer_root / name
        destination.mkdir(parents=True, exist_ok=True)
        layers = {**geometry}
        for theme, lighting in themes.items():
            layers.update({f"{theme}-{label}": layer for label, layer in lighting.items()})
        for label, layer in layers.items():
            layer = layer.copy()
            transparent_pixels = layer.getchannel("A").point(lambda alpha: 0 if alpha else 255)
            layer.paste((0, 0, 0, 0), mask=transparent_pixels)
            layer.save(destination / f"{label}.png", optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layers", type=Path, help="Also export editable full-canvas PNG layers here")
    args = parser.parse_args()
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for name, room in ROOMS.items():
        export_room(name, room, args.layers)


if __name__ == "__main__":
    main()
