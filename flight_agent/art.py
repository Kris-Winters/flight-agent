"""Pixel art and colours, taken from the concept art in docs/images.

Every sprite is a list of rows. Each character is one pixel: '.' is
transparent and any other character is a colour from PALETTE.
"""

PALETTE = {
    # bird
    "K": "#152946",  # dark outline, used by every sprite
    "I": "#4344a2",
    "B": "#3370d4",
    "C": "#39d5e0",
    "L": "#a4fff3",
    "W": "#fff9dc",
    "O": "#ffb636",
    "Y": "#ffda83",
    "G": "#fffbd4",  # glint
    # cloud
    "w": "#fffcea",
    "c": "#c8f4f4",
    "d": "#d6fbf9",
    # mountain
    "m": "#80d7e5",
    "n": "#5cbad9",
    "s": "#ecffef",
    "t": "#b2eff1",
    # pine
    "p": "#277b91",
    "q": "#389b9d",
    # stone
    "S": "#40547a",
    "T": "#7188a5",
    "U": "#a5baca",
    "V": "#526b8b",
    # moss
    "g": "#178064",
    "h": "#62c64c",
    "j": "#d1ed6a",
    # capstone
    "X": "#465579",
    "Z": "#8293ae",
    "z": "#bcd4d8",
    "k": "#157353",
    "l": "#74cc44",
    "b": "#b6ed6b",
}

# Sky bands from top to bottom: (first row, colour).
SKY_BANDS = [
    (0, "#56bbef"),
    (28, "#62c9f4"),
    (56, "#76d8f6"),
    (84, "#8de1f6"),
    (112, "#b7eef5"),
]
HAZE = "#b7eef5"  # far mountains are mixed with this to look further away
HILL = "#46abb7"
TRAIL_DOT = "#fff9ce"
TRAIL_SHADOW = "#35759b"

# Text and panels.
NAVY = "#152946"
PANEL_FILL = "#40547a"
PANEL_LIGHT = "#a5baca"
CREAM = "#fffce2"
GOLD = "#fff099"
AMBER = "#ffc450"
TITLE_COLORS = (CREAM, CREAM, GOLD, GOLD, AMBER)  # one colour per row of the font
TEXT_COLORS = (CREAM, CREAM, CREAM, CREAM, CREAM)

# The wing is down right after a flap.
BIRD_FLAP = [
    ".......KK..KK.........",
    ".......KIKKIK.........",
    "........KBBBK.KK......",
    "......KKBBBCKKCCK.....",
    ".....KBBCCCCCCCCKK....",
    "....KBCCCCLLLLCCBBK...",
    "...KBBCCCLLWWWLKWWK...",
    "KK.KBKKKKLWWWWKKWWK...",
    "KIKKKCCLLKWWWWKKWWKK..",
    ".KKCCCBBBKCWWWWWKKOOOK",
    ".KCBBIBBKWWWWWWWWKKK..",
    ".KBBIIIKBCWWWWWWYYK...",
    ".KKKIIKIIBCWWWWYYK....",
    "...KKK.KKIBYYYYKK.....",
    ".........KKKKKK.......",
]

# The wing is spread while gliding.
BIRD_GLIDE = [
    ".......KK..KK.........",
    "...KKKKKIKKIK.........",
    "..KKCCCKKBBBK.KK......",
    ".KCCBBBBKKBCKKCCK.....",
    ".KBBIIIBBBKCCCCCKK....",
    "..KKIIIIBBBKLLCCBBK...",
    "...KKKKIIBBKWWLKWWK...",
    "KK.KBBBKKKKKWWKKWWK...",
    "KIKKIBBBCCWWWWKKWWKK..",
    ".KBBKIBBCCCWWWWWKKOOOK",
    "..KKIIBBCWWWWWWWWKKK..",
    "..KBBKIBBCWWWWWWYYK...",
    ".KKIIKKIIBCWWWWYYK....",
    "...KK..KKIBYYYYKK.....",
    ".........KKKKKK.......",
]

GLINT = [
    "..G..",
    "..G..",
    "GGGGG",
    "..G..",
    "..G..",
]

CLOUD = [
    "................wwwwww.....................",
    "................wwwwwwww...................",
    ".............wwwwwwwwwww...................",
    ".............wwwwwwwwwwwww.................",
    ".............wwwwwwwwwwwww.................",
    "...........wwwwwwwwwwwwccw....wwww.........",
    "...........wwwwwwwwwcccccwwwwwwwww.........",
    "......wwwwwwwwwwwwwwccccwwwwwwwwwwww.......",
    "......wwwwwwwwwwccccccccccccccwwwwwc.......",
    "...wwwwwwwwccccccccccccccccccccccccccccc...",
    "...ccccccccccccccccccccccccccccccccccccc...",
    "...........................................",
    "ddddddddddddd..................dddddddddddd",
]

SUMMIT = [
    ".........................ssss...........................",
    ".........................sstt...........................",
    ".......................sssstttt.........................",
    ".......................sssstttt.........................",
    ".......................sssstttt.........................",
    "....................sssssssttttttt......................",
    "....................sssssssssstttt......................",
    "....................ssssssnnnstttt......................",
    ".................sssssssssnnnsssttttt...................",
    ".................smmsssmnnnnnnnnssttt...................",
    ".................smmsssmnnnnnnnnssttt...................",
    ".............mmmmmmmsssmnnnnnnnnnnnnnnnn................",
    ".............mmmmmmmmmmmmmmmnnnnnnnnnnnn................",
    ".............mmmmmmmmmmmmmmmnnnnnnnnnnnn................",
    "..........mmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnn.............",
    "..........mmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnn.............",
    "..........mmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnn.............",
    ".......mmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnn.........",
    ".......mmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnn.........",
    "....mmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnn.........",
    "....mmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnnn.....",
    "....mmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnnn.....",
    "mmmmmmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnnn.....",
    "mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnnnnn",
    "mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmnnnnnnnnnnnnnnnnnnnnnnnn",
]

PINE = [
    "...p...",
    "...q...",
    "..pqp..",
    "..qqp..",
    ".ppppp.",
    "..ppp..",
    ".pqqpp.",
    "pqqpppp",
    "ppppppp",
]

# One block of a gate pillar.
STONE = [
    "KUUUUUUUSUUK",
    "KUUTTTTTSSSK",
    "KUUTTTTTSSSK",
    "KUUTTTTTSVVK",
    "KUUTTVVTSVVK",
    "KTTTVTTTSSSK",
    "KSSSSSSSSSSK",
    "KKKKKKKKKKKK",
]

# The mossy cap on top of the bottom pillar.
MOSS = [
    "KKKKKKKKKKKKKKKK",
    "KjjjjjjjjhhjjjgK",
    "KjjjhhhhhhhhhhgK",
    "KhhhhhgggghhgggK",
    "KgghhhgggggggggK",
    "KggggggKKKKKgKKK",
    "KKKKgggKKKKKgK..",
    "...KgKKK...KgK..",
    "...KgK.....KKK..",
    "...KgK..........",
    "...KKK..........",
]

# The slab at the bottom of the top pillar, with moss hanging from it.
CAPSTONE = [
    "KKKKKKKKKKKKKKKK",
    "KzllkZZZZZZkkXXK",
    "KzllkZZZZZZkkXXK",
    "KXllkXXXXXXXXXXK",
    "KKKkkKKKKKKKKKKK",
    "...bk...........",
    "...k............",
    "...k............",
]
