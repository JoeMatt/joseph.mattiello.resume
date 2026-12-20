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


def pic(path, url, x=340, w=466):
    im = ImageReader(str(root / path))
    a, b = im.getSize()
    scale = min(w / a, 416 / b)
    a *= scale
    b *= scale
    x += (w - a) / 2
    y = 278 - b / 2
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
    assert y > 65, title
    x = 34
    for s, url in links:
        line(x, 75, s, 11, "Helvetica-Bold", accent, url)
        x += pdfmetrics.stringWidth(s, "Helvetica-Bold", 11) + 32


pv = "https://provenance-emu.com/"
page("Provenance", "EMULATION   /   APPLE", True)
copy(
    "Provenance",
    [
        "I built Provenance to run games from dozens of systems in one library. The App Store release has over 388,000 downloads.",
        "I ported dozens of C and C++ cores to Swift Package Manager, optimized them for ARM and connected the SwiftUI library to Spotlight so you can find a game by name. No library browsing required.",
    ],
    [("Project", pv), ("Source", git + "Provenance-Emu/Provenance")],
)
pic("provenance.webp", pv)
page("DriveManager and USBSmart", "STORAGE   /   macOS")
dm = git + "JoeMatt/DriveManager"
usb = git + "JoeMatt/usbsmart"
copy(
    "DriveManager",
    [
        "Which drive is on which hub? The Wiring view traces each disk back to the port on the Mac. For copies, I hash the source as it streams and read the destination back to verify it.",
        "The disk mounted. The SMART counters were missing. I wrote a read-only DriverKit extension for USBSmart that gets those counters from SATA drives behind USB bridges while leaving ordinary reads and writes on Apple’s storage path.",
    ],
    [("DriveManager", dm), ("USBSmart", usb)],
)
pic("drivemanager.png", dm)
page("Drobo DriverKit", "DRIVERS   /   THUNDERBOLT", True)
dr = git + "JoeMatt/drobo-driverkit"
copy(
    "Drobo DriverKit",
    [
        "The Drobo 8D relied on a kernel extension from a vendor that went out of business. I wrote a DriverKit replacement for Apple silicon Macs. System Integrity Protection stays on.",
        "The SwiftUI dashboard tracks each bay and shows rebuild progress. I keep two weeks of per-bay history and expose the same array status to scripts through the command line.",
    ],
    [("Driver and dashboard", dr)],
)
pic("drobo.png", dr)
page("Virtual Jaguar", "C++   /   CROSS-PLATFORM")
vj = git + "libretro/virtualjaguar-libretro"
copy(
    "Virtual Jaguar",
    [
        "I maintain the libretro core and wrote the desktop app for macOS, Windows and Linux. The debugger includes an audio scope (right).",
        "I set the architecture and regression tests for coding agents working on the emulator. Each pull request to my Jaguar 240p Test Suite builds a cartridge ROM, boots it in Virtual Jaguar for 60 frames and saves the last frame for inspection.",
    ],
    [
        ("Core and app", vj),
        ("Test suite", git + "JoeMatt/atari_jaguar_240p_test_suite"),
    ],
)
pic("jaguar.png", vj)
page("iFly and iCube", "GRAPHICS   /   iOS", True)
fly = "https://ifly-emu.com/"
cube = "https://icube-emu.com/"
copy(
    "iFly and iCube",
    [
        "Two different CPU constraints, both with Metal renderers.",
        "iFly (left) runs Dreamcast games on my Flycast fork without a JIT. The Apple Watch can double as the controller’s memory unit display.",
        "iCube (right) ports Dolphin to iPhone and iPad for GameCube and Wii games. It falls back to a cached interpreter when the JIT is unavailable.",
    ],
    [("iFly", fly), ("iCube", cube)],
)
pic("ifly.webp", fly, 340, 226)
pic("icube.webp", cube, 580, 226)
page("Citysense and CabSense", "ARCHIVE   /   2008–2010")
cab = "https://venturebeat.com/business/cabsense-finds-available-taxis/"
copy(
    "Sense Networks",
    [
        "I designed and built Citysense for the iPhone before Apple released the SDK. The map (left) shows activity in San Francisco. My work on the backend analysis also led to patents.",
        "CabSense helped people pick a street corner to hail a taxi. I built the Radar view (right) in Quartz with pre-rendered assets, and wrote reusable C and Cocoa libraries for developers working with the data.",
    ],
    [("CabSense coverage", cab)],
)
pic("citysense.png", web, 340, 226)
pic("cabsense.png", cab, 580, 226)
c.save()
