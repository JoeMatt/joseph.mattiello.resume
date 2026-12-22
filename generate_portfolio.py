from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
import yaml

base = Path(__file__).resolve().parent
root = base / "portfolio"
out = base / "output"
out.mkdir(exist_ok=True)
resume = yaml.safe_load((base / "resume.yaml").read_text(encoding="utf-8"))
c = Canvas(
    str(out / "portfolio.pdf"), pagesize=(840, 560), pageCompression=1, invariant=1
)
c.setTitle(resume["name"] + " | Selected engineering work")
c.setAuthor(resume["name"])
web = resume["contact"]["website"]
git = "https://github.com/"
n = 0


def line(x, y, s, size=13, f="Helvetica", col=None, url=None):
    w = pdfmetrics.stringWidth(s, f, size)
    assert x + w < 820, s
    c.setFillColor(HexColor(col or ink))
    c.setFont(f, size)
    c.drawString(x, y, s)
    if url:
        c.linkURL(url, (x, y - 4, x + w, y + size))


def page(title, cat, dark=False):
    global ink, accent, n
    if n:
        c.showPage()
    n += 1
    ink, accent, bg = (
        ("#f3f6fc", "#6ae0cd", "#111929") if dark else ("#112632", "#006859", "#f3f5f1")
    )
    c.setFillColor(HexColor(bg))
    c.rect(0, 0, 840, 560, fill=1, stroke=0)
    c.bookmarkPage(str(n))
    if n < 11:
        line(345, 26, "PROJECT INDEX  /  11", 10, "Helvetica-Bold", accent)
        c.linkRect("Project index", "11", (340, 18, 482, 42), thickness=0)
    c.addOutlineEntry(title, str(n))
    line(34, 520, resume["name"].upper(), 11, "Helvetica-Bold", accent, web)
    line(595, 520, cat, 10, "Helvetica-Bold", accent)
    line(776, 520, "%02d" % n, 11, "Helvetica-Bold", accent)
    c.setStrokeColor(HexColor(accent))
    c.setLineWidth(0.6)
    c.line(34, 506, 806, 506)
    line(34, 26, "joemattiello.dev", 11, "Helvetica-Bold", accent, web)
    line(
        688,
        26,
        "github.com/JoeMatt",
        11,
        "Helvetica-Bold",
        accent,
        resume["contact"]["github"],
    )


def pic(path, url, x=340, w=466, y=70, h=416):
    from io import BytesIO
    from PIL import Image

    with Image.open(root / path) as source:
        source.thumbnail((int(w * 2.5), int(h * 2.5)), Image.Resampling.LANCZOS)
        data = BytesIO()
        if "A" in source.getbands():
            source.save(data, format="PNG")
        else:
            source.convert("RGB").save(
                data, format="JPEG", quality=90, subsampling=0, optimize=True
            )
        data.seek(0)
        im = ImageReader(data)
    a, b = im.getSize()
    scale = min(w / a, h / b)
    a *= scale
    b *= scale
    x += (w - a) / 2
    y += (h - b) / 2
    c.drawImage(im, x, y, a, b, mask="auto")
    c.linkURL(url, (x, y, x + a, y + b))


def copy(title, paras, links):
    y = 438
    for s in title.split("|"):
        line(34, y, s, 30, "Helvetica-Bold")
        y -= 35
    y -= 7
    for p in paras:
        for s in simpleSplit(p, "Helvetica", 14, 273):
            line(34, y, s, 14)
            y -= 20
        y -= 13
    assert y > 80, title
    x = 34
    for s, url in links:
        line(x, 75, s, 11, "Helvetica-Bold", accent, url)
        x += pdfmetrics.stringWidth(s, "Helvetica-Bold", 11) + 32


pv = "https://provenance-emu.com/"
page("Provenance", "EMULATION   /   APPLE", True)
copy(
    "Provenance",
    [
        "Three screens. Two input models.",
        "I built Provenance around a shared library of games, ported dozens of C and C++ emulator cores to Swift Package Manager and optimized them for the ARM processors in Apple devices.",
        "On iPhone the skin places the controls around the game. On iPad it can frame the picture like an old CRT. On tvOS the player browses the library with the remote.",
    ],
    [("Project", pv), ("Source", git + "Provenance-Emu/Provenance")],
)
pic("iphone-famicom-skin.webp", pv, 331, 173, 108, 362)
pic("ipad-play.webp", pv, 520, 286, 262, 208)
pic("appletv-library-640w.webp", pv, 520, 286, 82, 150)
for x, y, label in [
    (354, 87, "iPhone  /  controller skin"),
    (530, 245, "iPad  /  CRT frame"),
    (530, 65, "Apple TV  /  library"),
]:
    line(x, y, label, 10, "Helvetica-Bold", accent, pv)
page("Hearst Digital News", "PUBLISHING   /   2012–2018")
tour = "https://extras.mysanantonio.com/img/iPad%20_tour.pdf"
copy(
    "Hearst on iPad",
    [
        "Tap the corner of the front page and the sections fan out. Swipe across them to find Metro or Sports.",
        "I led development of the newspaper-style iPad apps for four Hearst titles. I split the shared code into base and UI libraries and later led development of the universal app for iPhone and iPad.",
        "After the move to ARC, crash reports fell by over 80% and memory use dropped 30%.",
    ],
    [
        ("2013 iPad tour", tour),
        (
            "2015 release",
            "https://www.expressnews.com/news/local/article/Check-out-our-new-iPad-app-6666500.php",
        ),
    ],
)
for x, path, num in [(334, "news-000.png", 2), (578, "news-001.jpg", 3)]:
    pic(path, tour + "#page=" + str(num), x, 228, 142, 308)
line(
    334,
    119,
    "San Antonio Express-News   /   Front page and section browser",
    11,
    "Helvetica-Bold",
    accent,
    tour,
)
line(
    334,
    98,
    "Source   /   Express-News iPad guided tour, pp. 2–3",
    10,
    "Helvetica",
    ink,
    tour,
)
page("Knewz", "NEWS CORP   /   2020", True)
k = "https://newscorp.com/2020/01/29/start-spreadin-the-knewz/"
copy(
    "Knewz",
    [
        "My team at News Corp launched Knewz in 2020.",
        "One story, multiple headlines. We grouped coverage by story so readers could compare how different publishers described the same event before opening an article.",
        "I led the iOS platform team across eight regions. Knewz was one of the products we took from the first build through launch.",
    ],
    [("Launch announcement", k)],
)
pic("knewz-newscorp.webp", k, 340, 225)
pic("knewz2.webp", k, 580, 225)
fly = "https://ifly-emu.com/"
cube = "https://icube-emu.com/"
for title, url, cat, paras, main, phone, tv, dark in [
    (
        "iFly",
        fly,
        "DREAMCAST   /   METAL",
        [
            "I built iFly around my fork of Flycast. It runs Dreamcast games on iPhone, iPad and Apple TV without a JIT.",
            "The Dreamcast controller had a second screen in its memory unit. I put that display on Apple Watch, so you can glance at it without covering the game.",
            "The phone and watch below show the same VMU readout, including the ship’s speed and shield level.",
        ],
        "ifly-crazy-taxi-2.webp",
        "ifly.webp",
        "fly-tv.webp",
        False,
    ),
    (
        "iCube",
        cube,
        "GAMECUBE + WII   /   METAL",
        [
            "I ported Dolphin to iOS for GameCube and Wii games. The renderer uses Metal.",
            "The CPU path depends on the device setup. I restored JIT support on iOS 26. When the recompiler is unavailable, iCube falls back to the cached interpreter.",
            "On iPhone the performance controls open over the running game. On Apple TV the library takes focus.",
        ],
        "icube-super-smash-bros-melee.webp",
        "icube.webp",
        "cube-tv.webp",
        True,
    ),
]:
    page(title, cat, dark)
    copy(
        title,
        paras,
        [
            (title + " website", url),
            (
                "Releases",
                git
                + (
                    "JoeMatt/iFly-releases"
                    if title == "iFly"
                    else "Provenance-Emu/iCube"
                )
                + "/releases",
            ),
        ],
    )
    pic(main, url, 334, 472, 242, 244)
    pic(phone, url, 334, 83, 80, 147)
    pic(
        "watch.webp" if title == "iFly" else "performance-controls.webp",
        url,
        428,
        89,
        80,
        147,
    )
    pic(tv, url, 532, 274, 80, 147)
    for x, label in [
        (340, "iPhone"),
        (427, "Watch VMU" if title == "iFly" else "Performance"),
        (538, "Apple TV"),
    ]:
        line(x, 63, label, 10, "Helvetica-Bold", accent, url)


vj = "https://virtualjaguar.org/app.html"
test_suite = git + "JoeMatt/atari_jaguar_240p_test_suite"
page("Virtual Jaguar", "C++   /   CROSS-PLATFORM")
copy(
    "Virtual Jaguar",
    [
        "Blue Lightning runs from Jaguar CD. I maintain the libretro core and wrote the desktop app for macOS, Windows and Linux.",
        "The audio scope runs inside the emulator. For testing video output I also maintain a separate cartridge, the Jaguar port of the 240p Test Suite.",
        "I set the regression tests. When a coding agent changes the test suite, CI builds the cartridge from the pull request, boots it in Virtual Jaguar for 60 frames and saves the last frame for inspection.",
    ],
    [("Desktop app", vj), ("Test suite", git + "JoeMatt/atari_jaguar_240p_test_suite")],
)
pic("virtual-jaguar-blue-lightning.webp", vj, 340, 466, 228, 258)
for x, path, label, dest in [
    (340, "jaguar.png", "Audio debugger", vj),
    (578, "jaguar-240p-smpte-bars.webp", "240p Test Suite  /  color bars", test_suite),
]:
    pic(path, dest, x, 228, 86, 130)
    line(x, 67, label, 10, "Helvetica-Bold", accent, dest)
page("Sense Networks", "LOCATION DATA   /   2008–2010", True)
cab = "https://venturebeat.com/business/cabsense-finds-available-taxis/"
patent = "https://patents.google.com/patent/US8224766B2/en"
copy(
    "Sense Networks",
    [
        "I designed and built the entire Citysense iPhone app myself, starting before Apple released the SDK. It mapped activity in San Francisco.",
        "Both apps used our location analytics. For CabSense I built the Quartz radar view that helped New Yorkers pick a street corner to hail a taxi.",
        "I also helped deploy and maintain the Hadoop infrastructure our team used for big data analysis, including work on de-anonymizing cellular location records with hashed IDs.",
    ],
    [("US Patent 8,224,766", patent), ("CabSense coverage", cab)],
)
pic("citysense.png", "https://www.wired.com/2009/03/theres-gold-in/", 340, 226)
pic("cabsense.png", cab, 580, 226)
ip = git + "JoeMatt/iphreak"
page("iPhreak", "ORIGINAL IPHONE   /   2007")
copy(
    "iPhreak",
    [
        "My first iPhone project predates the SDK. I wrote Objective-C against reverse-engineered headers and built the controls out of Photoshop layers.",
        "I wanted the buttons to look like parts of a real piece of equipment. The labels, shadows and separate pressed states were all in the artwork.",
        "The two Coin Return images show what changed under your thumb. Both states and the original Photoshop layers are still in the repository.",
    ],
    [("Source and artwork", ip)],
)
pic("iphreak-launch-screen.webp", ip, 340, 219)
pic("buttons.png", ip, 568, 240, 204, 285)
for x, asset, label in [
    (568, "CoinReturn.png", "Released"),
    (694, "CoinReturn_Down.png", "Pressed"),
]:
    pic(asset, ip, x, 112, 126, 54)
    line(x, 111, label, 10, "Helvetica-Bold", accent, ip)
page("Sooloos", "AUDIO   /   2010–2012", True)
sool = "https://apps.apple.com/us/app/sooloos/id348003289"
copy(
    "Sooloos",
    [
        "I rebuilt the iPad remote for a networked music system. The album wall and track list here are from July 2011.",
        "The remote ran in Lua. I kept the layout code in Lua with Wax, extended the network protocol and moved the performance-sensitive parts into Objective-C and C so the iPad could keep up with the music library.",
        "On the Mac I connected the existing C# decoders to Core Audio and implemented native event handling for the OpenGL desktop client.",
    ],
    [("Sooloos", sool), ("Mono", git + "mono/mono")],
)
pic("sooloos-grid.jpg", sool, 337, 305, 134, 275)
pic("sooloos-album.jpg", sool, 656, 150, 134, 275)
line(
    338,
    114,
    "Core Control   /   Landscape and portrait on iPad",
    11,
    "Helvetica-Bold",
    accent,
    sool,
)
page("Max for Live", "AUDIO   /   MIDI")
hawk = git + "JoeMatt/Hawk800_Max4Live"
bass = git + "JoeMatt/BassStationIIMaxForLive"
copy(
    "Max for Live",
    [
        "I built MIDI patch editors for hardware synths in Ableton Live.",
        "The upper panel is for Korg Poly-800 and EX-800 synths fitted with the Hawk-800 modification. The lower one is for the Novation Bass Station II.",
        "Putting the envelope curves next to the controls lets you see the shape of the sound while you edit it.",
    ],
    [("Hawk-800", hawk), ("Bass Station II", bass)],
)
pic("hawk-800-max-for-live.webp", hawk, 340, 466, 280, 204)
pic("bass-station-ii-max-for-live.webp", bass, 340, 466, 66, 204)
page("Project index", "SELECTED WORK   /   INDEX", True)
line(34, 448, "Project index", 30, "Helvetica-Bold")
for i, (title, detail) in enumerate(
    [
        ("Provenance", "Controller skins across Apple devices"),
        ("Hearst on iPad", "Four newspaper apps"),
        ("Knewz", "Comparing coverage of a story"),
        ("iFly", "Dreamcast VMU on Apple Watch"),
        ("iCube", "GameCube and Wii on iOS"),
        ("Virtual Jaguar", "Jaguar CD and regression testing"),
        ("Sense Networks", "Hadoop and location data privacy"),
        ("iPhreak", "Before the iPhone SDK"),
        ("Sooloos", "Networked audio and playback"),
        ("Max for Live", "MIDI editors for hardware synths"),
    ]
):
    x = 34 + 393 * (i // 5)
    y = 399 - 54 * (i % 5)
    line(x, y, f"{i+1:02}", 11, "Helvetica-Bold", accent)
    line(x + 32, y, title, 15, "Helvetica-Bold")
    line(x + 32, y - 18, detail, 12)
    c.linkRect(title, str(i + 1), (x, y - 25, x + 365, y + 18), thickness=0)
line(34, 114, "MORE ON GITHUB   /   MAC STORAGE", 10, "Helvetica-Bold", accent)
for x, title, repo in [
    (34, "DriveManager", "DriveManager"),
    (192, "USBSmart", "usbsmart"),
    (323, "Drobo DriverKit", "drobo-driverkit"),
]:
    line(x, 83, title, 14, "Helvetica-Bold", ink, git + "JoeMatt/" + repo)
c.save()
