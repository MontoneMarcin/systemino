"""Colour maths used by the generators and the verifier. No dependencies."""
import math, re

def parse(hex_):
    h = hex_.strip().lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    if not re.fullmatch(r'[0-9a-fA-F]{6}', h): raise ValueError(f'not a hex colour: {hex_!r}')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def to_hex(rgb):
    return '#' + ''.join(f'{max(0, min(255, round(c * 255))):02x}' for c in rgb)

def _lin(c): return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def _gam(c): return 12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055

def luminance(hex_):
    r, g, b = (_lin(c) for c in parse(hex_))
    return .2126 * r + .7152 * g + .0722 * b

def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)

def mix(a, b, t):
    """t = share of a (0..1), in sRGB, like CSS color-mix(in srgb)."""
    ra, rb = parse(a), parse(b)
    return to_hex(tuple(x * t + y * (1 - t) for x, y in zip(ra, rb)))

def to_oklch(hex_):
    r, g, b = (_lin(c) for c in parse(hex_))
    l = .4122214708 * r + .5363325363 * g + .0514459929 * b
    m = .2119034982 * r + .6806995451 * g + .1073969566 * b
    s = .0883024619 * r + .2817188376 * g + .6299787005 * b
    l, m, s = (x ** (1 / 3) for x in (l, m, s))
    L = .2104542553 * l + .7936177850 * m - .0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s
    B = .0259040371 * l + .7827717662 * m - .8086757660 * s
    C = math.hypot(A, B); H = math.degrees(math.atan2(B, A)) % 360
    return L, C, (H if C > 1e-4 else 0.0)

def from_oklch(L, C, H):
    A, B = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + .3963377774 * A + .2158037573 * B) ** 3
    m = (L - .1055613458 * A - .0638541728 * B) ** 3
    s = (L - .0894841775 * A - 1.2914855480 * B) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + .2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s
    b = -.0041960863 * l - .7034186147 * m + 1.7076147010 * s
    return to_hex(tuple(_gam(max(0, min(1, c))) for c in (r, g, b)))

def oklch_css(hex_):
    L, C, H = to_oklch(hex_)
    return f'oklch({L:.3f} {C:.3f} {H:.1f})'

def readable_on(bg, light='#ffffff', dark='#18181b'):
    return light if contrast(light, bg) >= contrast(dark, bg) else dark

def reach_contrast(colour, against, target=4.5, lighten=True):
    """Move lightness in OKLCH (hue kept) until the colour reaches the target contrast against a surface."""
    L, C, H = to_oklch(colour)
    for _ in range(100):
        cur = from_oklch(L, C, H)
        if contrast(cur, against) >= target: return cur
        L += .01 if lighten else -.01
        if not 0 <= L <= 1: break
        C *= .997
    return from_oklch(max(0, min(1, L)), C, H)
