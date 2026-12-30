"""9:16 film. At zoom 1 a portrait frame shows 3840 x 6827 world px; each fact is one station on a 3-column grid."""
from engine import BigText, Card, Counter, Film, GeoMap, Print, Stamp, XMarker

GOLD = (240, 184, 48)
WHITE, INK = (245, 242, 235), (34, 32, 30)
DX, DY = 5600, 7600
# (column, row) in snake order, so every camera move is to a neighbour
ORDER = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (1, 3)]
P = [(c * DX, r * DY) for c, r in ORDER]


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="charcoal")

    def photo(key, i, w, t, rot=-1.0, dy=0, **kw):
        pr = film.add(Print(key, P[i][0], P[i][1] + dy, w, rot=rot, t_in=t, **kw))
        return pr.size_from(doc.meta)[1]

    def title(text, i, y, t, size=520, rgb=GOLD):
        film.add(BigText(text, P[i][0], P[i][1] + y, size, t, rgb=rgb))

    def odisha(i, t, dy=0):
        return film.add(GeoMap(doc.map("od"), 30000, origin=(P[i][0], P[i][1] + dy), t_in=t, margin=0.008))

    def pin(m, place, t, side="left"):
        x, y = m.place(place)
        film.add(XMarker(x, y, place.upper(), t, side=side, size=1.8, label_size=160, label_rgb=(24, 22, 20), shadow=False))

    # 1 black tiger
    h = photo("P01", 0, 3500, 0.15)
    title("ODISHA", 0, -h / 2 - 450, 0.2, 850)
    film.add(Stamp("BLACK TIGER", 500, h / 2 + 100, size=360, t_in=W(1, "black") - 0.05))
    # 2 map
    m = odisha(1, -1)
    title("SIMILIPAL", 1, -2500, L(2), 600)
    pin(m, "Similipal", W(2, "Similipal") + 0.2)
    title("ONLY KNOWN WILD POPULATION", 1, 2500, W(2, "only"), 200, WHITE)
    # 3-4 Konark
    h = photo("P02", 2, 3100, L(3) - 0.1, rot=0.8)
    title("KONARK", 2, -h / 2 - 650, L(3), 750)
    title("13TH CENTURY", 2, -h / 2 - 200, W(3, "temple"), 300, WHITE)
    h = photo("P03", 3, 3500, L(4) - 0.2, rot=-1.2)
    film.add(Counter(P[3][0], P[3][1] - h / 2 - 350, 1100, 24, W(4, "twenty") - 0.1, dur=0.9, rgb=GOLD))
    title("STONE WHEELS", 3, h / 2 + 600, W(4, "wheels"), 440)
    # 5-6 Puri
    h = photo("P04", 4, 2900, L(5) - 0.2)
    title("PURI", 4, -h / 2 - 300, L(5), 900)
    title("A NEW FLAG. DAILY.", 4, h / 2 + 500, W(5, "every"), 310)
    h = photo("P07", 5, 3500, L(6) - 0.2, rot=1.0)
    title("RATH YATRA", 5, -h / 2 - 400, W(6, "Rath"), 540)
    title("REBUILT EVERY YEAR", 5, h / 2 + 600, W(6, "new"), 300)
    # 7 Chilika (the dolphin photo is not from Chilika, so it says so)
    h = photo("P05", 6, 3300, L(7) - 0.2, rot=-0.8, dy=-900, label="SPECIES PHOTO")
    title("CHILIKA", 6, -900 - h / 2 - 400, L(7), 700)
    m = odisha(6, L(7), dy=2300)
    pin(m, "Chilika", W(7, "dolphins") - 0.2, "left")
    # 8 turtles
    h = photo("P08", 7, 3500, L(8) - 0.2, rot=0.8, label="HABALIKHATI NESTING SITE")
    title("OLIVE RIDLEY", 7, -h / 2 - 400, W(8, "turtles"), 450)
    title("MASS NESTING", 7, h / 2 + 650, W(8, "nest"), 460)
    # 9 hockey: card only, no free photo of the Rourkela stadium
    x, y = P[8]
    film.add(Card(x, y, 3400, 3000, L(9) - 0.1, title="ROURKELA", lines=["Birsa Munda Hockey Stadium", "Guinness World Record"],
                  accent=GOLD, title_size=440, body_size=200))
    film.add(Counter(x, y + 900, 800, 20011, W(9, "biggest") - 0.1, dur=1.2, rgb=INK))
    title("SEATS", 8, 1350, W(9, "seated"), 300, INK)
    # 10 rasagola
    h = photo("P06", 9, 3500, L(10) - 0.2, rot=-0.8)
    title("RASAGOLA", 9, -h / 2 - 400, L(10), 600)
    film.add(Stamp("GI TAG · 2019", P[9][0] + 300, P[9][1] + h / 2 + 250, size=380, t_in=W(10, "tag") - 0.1))
    # 11 language province
    odisha(10, L(11) - 0.3, dy=800)
    title("1936", 10, -1500, W(11, "nineteen") - 0.1, 1450)
    title("1 APRIL", 10, -2850, W(11, "nineteen") + 0.2, 340, WHITE)
    title("ODIA", 10, 3300, W(11, "Odia") - 0.1, 850)

    # camera: land on each station just after its line starts, drift until the line ends
    for i, line in enumerate(range(1, 12)):
        x, y = P[i]
        rot = 0.5 if i % 2 else -0.5
        film.shot(0.0 if line == 1 else L(line) + 0.35, x, y, 0.94, rot=rot, radius=4200, strength=0.5)
        film.shot(E(line), x, y, 1.0, rot=rot * 0.4, radius=4200, strength=0.5)
    # pull back to the whole board
    film.shot(L(12) + 0.9, DX, DY * 1.5, 0.215, radius=40000, strength=0.05)
    film.shot(film.duration, DX, DY * 1.5, 0.2, radius=40000, strength=0.05)
    return film
