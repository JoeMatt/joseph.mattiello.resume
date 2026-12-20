# Joseph Mattiello's Interactive Resume

## Quick Install

View my interactive resume in your terminal by running:

```bash
curl -fsSL https://raw.githubusercontent.com/JoeMatt/joseph.mattiello.resume/master/install.sh | bash
```

or

```bash
wget -qO- https://raw.githubusercontent.com/JoeMatt/joseph.mattiello.resume/master/install.sh | bash
```

### Swift-only Install

If you have Swift and Git installed, you can skip the installer script entirely:

```bash
git clone https://github.com/JoeMatt/joseph.mattiello.resume.git && cd joseph.mattiello.resume && swift run
```

Requirements: Swift 6.0+, ncurses (`brew install ncurses` on macOS), Git.



## ⌨️ Usage

Navigate the interactive resume using the following keyboard commands:

- **Tab Switching:**
  - `→` (Right Arrow) or `L` or `l`: Next tab
  - `←` (Left Arrow) or `H` or `h`: Previous tab
  - `1` through `5`: Directly jump to Overview, Experience, Skills, Projects, or Contributions tab respectively.

- **Content Scrolling:**
  - `↓` (Down Arrow) or `J` or `j`: Scroll down
  - `↑` (Up Arrow) or `K` or `k`: Scroll up
  - `Space` or `Page Down`: Page down
  - `b` or `Page Up`: Page up (Back a page)

- **Searching:**
  - `/`: Activate search mode. The footer will show `Search: _`.
  - Type your search term. It will appear in the footer.
  - `Enter`: Submit the search. Matched terms will be highlighted in the content.
  - `Esc`: Cancel search mode and clear the current search term.
  - If matches are found, the footer will display `Searched: [term] [Match X of Y]`.
  - `n`: Navigate to the next search match.
  - `N` or `p`: Navigate to the previous search match.

- **Quitting:**
  - `Q` or `q`: Quit the application.


# Joseph Mattiello

## 📬 Contact Information

📧 Email: mail [at] joemattiello [dot] com
📱 Phone: +1 xxx-xxx-xxxx
🌐 Website: [joemattiello.dev](https://joemattiello.dev/?for=hire)
👔 LinkedIn: [](https://www.linkedin.com/in/joemattiello/)
[Engineering portfolio (PDF)](https://github.com/JoeMatt/joseph.mattiello.resume/releases/latest/download/portfolio.pdf)
💻 GitHub: [JoeMatt](https://github.com/JoeMatt)

## 📝 Summary

Software engineer and architect with 17+ years shipping on Apple platforms, starting before the iPhone SDK existed, and a range that runs well below the app layer: DriverKit drivers, USB and Thunderbolt protocol reverse engineering, emulator cores in C and C++, Metal renderers, and CI and release infrastructure. Creator of Provenance (App Store, 388k+ downloads, 6.4k GitHub stars), iFly and iCube. At Wayfair I work on App Infrastructure: a video compression and caching change worth about $2M a year in bandwidth, plus MCP servers and Claude tooling used by 60+ mobile engineers. Before that, Director of iOS Platform at NewsCorp, leading teams across eight regions. I now build mostly by directing coding agents. I set the architecture and the tests, and breadth across hardware, operating systems and languages is what lets me ship in areas where I am not the specialist, such as 68000 assembly or a cross-platform C++ desktop app. Three US patents.

## 💼 Experience

### L4 Mobile Engineer — App Infrastructure | Wayfair | New York, NY (Remote)

*09/2025 - Present*

**Responsibilities:**
- Shipped MP4 compression and caching strategy producing ~$2M/year in recurring bandwidth savings.
- Built custom MCP servers, Claude skills/plugins, and n8n automation for 60+ mobile engineers.
- Designed bootup task performance tracking system with Datadog dashboards surfacing release-over-release regressions.
- Integrated Datadog RUM into the iOS app for real-time per-release visibility into user-experience metrics.

### L4 Mobile Engineer — Product Discovery | Wayfair | New York, NY (Remote)

*01/2025 - 09/2025*

**Responsibilities:**
- Led and contributed to the development and enhancement of the product discovery feature-set, improving user engagement and conversion.
- Spearheaded initiatives to optimize application startup performance and reduce network overhead, resulting in a faster and more responsive user experience.
- Revamped homepage layout and implemented modern UI elements, including shimmer effects for loading states, to improve visual appeal and perceived performance.
- Collaborated on the design and implementation of new UI components for upcoming features, ensuring a consistent and intuitive user interface.
- Proactively identified and addressed performance bottlenecks across multiple application modules and teams, driving significant improvements in overall app stability and speed.

### Founder | Matti Media LLC | New York, NY

*05/2021 - None*

**Responsibilities:**
- Creator of Provenance-EMU, a multi-platform video game console emulator for iOS/tvOS/macOS, built entirely in Swift. 100k+ downloads in first few months.
- Ported dozens of C/C++ emulators to Swift Package Manager, optimized for ARM platforms, and applied various performance and compatibility patches.
- Developed a full SwiftUI user interface and integrated native iOS features like Spotlight, QuickLook, FileProvider, Stickers, and Siri extensions.
- Shipped iFly (Dreamcast) and iCube (GameCube/Wii) for iOS and tvOS with Metal renderers. Restored the JIT recompiler on iOS 26 by working with the Trusted Execution Monitor's page rules.
- Wrote two macOS DriverKit drivers that run with SIP on and no kext: a Thunderbolt driver for the Drobo 8D array, replacing the defunct vendor's kernel extension, and a SCSI peripheral driver that reads SMART data through USB bridges. Each ships with a SwiftUI app and a command-line tool.
- Maintain the Virtual Jaguar libretro core and wrote its desktop app for macOS, Windows and Linux in C++17 (SDL3, Dear ImGui, OpenGL). Reverse-engineered the Jaguar Voice Modem protocol by disassembling a retail ROM.
- Built the Claude Code harness these projects run on: per-issue agent guides, worktree-parallel agents, AI review, and regression gates across 23 CI workflows. It shipped five Virtual Jaguar releases in 24 days.

### Contract iOS Engineer | Fitness AI | New York, NY

*04/2021 - 05/2021*

**Responsibilities:**
- Improved project organization and code structure.
- Implemented comprehensive crash and console logging with breadcrumbs for improved error tracking.
- Developed new UI features, including drag-and-drop reordering for table view items.
- Addressed performance bottlenecks and enhanced application stability.

### Principal iOS Engineer | Cameo | New York, NY

*10/2020 - 03/2021*

**Responsibilities:**
- Served as the first native iOS Engineer on a mature ReactNative stack, bridging native capabilities with cross-platform development.
- Integrated HD asynchronous video compression, significantly improving video quality while reducing bandwidth and AWS costs.
- Implemented AR filter support, enhancing visual quality and user experience based on feedback from top talent.
- Focused on optimizing performance and ensuring seamless feature integration.
- Reduced memory overhead, improved startup and login times, and optimized network usage.
- Migrated and consolidated CI/CD pipelines from shell scripts/CircleCI to GitHub Actions, achieving over 10x speed improvements in PR validation.

### Director iOS Platform (Global HQ) | NewsCorp Inc. | New York, NY

*04/2019 - 02/2020*

**Responsibilities:**
- As iOS Platform Lead in the central NewsCorp app platform team (one of 8 core members), directed and managed internal, sub-brand, and contract developers working on platform and brand-specific applications.
- Managed iOS developers across multiple global regions (NYC, Argentina, London, Ukraine, Russia, Hong Kong, Sydney & Bangalore) working in parallel on various apps.
- Led the team that built the core SDK foundation used by all NewsCorp brands (e.g., DowJones, NYPost, The Australian, Barrons, Times UK) for their mobile applications. Directly managed platform SDK codebase, pull requests, and internal engineering resources loaned to brand app teams.
- Fostered a private "open source" model for SDKs, enabling internal and brand developers to contribute feature requests and pull requests, with rapid integration via platform town halls.
- Responsibilities included establishing CI/CD for brand apps, creating documentation, tutorials, code samples, and app templates for developers.
- Established and staffed a new full-time iOS satellite team in Barcelona; also responsible for restaffing and training existing teams in Argentina (Spark), Bangalore (NTS), and Ukraine/Russia (EPAM).
- Hired, trained, and led the iOS team for the new Knewz app, a high-profile project overseen by CEO Robert Thomson and Chairman Rupert Murdoch. Secured an unsolicited App Store promotion from Apple. Maintained a 4.5+ star rating during tenure.

### Lead Developer | Salido Inc. | New York, NY

*08/2018 - 04/2019*

**Responsibilities:**
- As Lead Developer, managed the front-end development team, coordinated with back-end and other front-end teams on feature development, and led architectural design for new technical business relationships and 3rd-party vendor integrations.
- Developed the first Swift-native XML-SOAP framework with full Codable support while integrating with legacy vendors. Refactored the monolithic project into independent frameworks and separate repositories, streamlining global team coordination using CI/CD tools (CircleCI, Fastlane, Carthage, Rome, custom scripts) to mitigate QA and merge conflicts.
- Actively created development tools, documentation, and templates to promote improved organization and coding standards. Introduced the team to modern development practices including Promises, RxSwift, MVVM-C, Clean Architecture, and Objective-C to Swift interoperability.

### Lead Mobile Architect / Team Lead | Hearst Digital News | New York, NY

*05/2012 - 06/2018*

**Responsibilities:**
- As Lead Developer, responsibilities included code review, peer training, ticket delegation, build submission, and release scheduling in collaboration with project managers. Managed a team of dedicated mobile developers with occasional cross-development with web and back-end teams.
- Maintained a 4+ star App Store rating through multiple update releases. Initiated conversion of the codebase to Objective-C 2.0 and ARC, resulting in an 80%+ reduction in crash reports and a 30% reduction in memory footprint. Refactored the shared codebase across four apps into a tiered build system of shared base and UI libraries, enabling future mobile/desktop app development and code sharing across Hearst teams.
- From Summer 2015, led the architecture and development of a new universal app (iOS 8+) using Swift 2.0, Objective-C, CoreData, CoreText, and Storyboards with size classes. Supported Apple Watch, Today Screen, and Force Touch extensions. Served as lead architect and developer, supported by two freelance developers. Example: San Antonio Express-News.
- Assumed role of network and security engineer, establishing office/colo infrastructure: intranet, firewalls, VPN, file/printer sharing, OS X Collaboration services (iCal, Address Book, WIKI). Built, tested, and deployed Hadoop systems for analytics.

### Software Engineer (iOS/macOS) | Sooloos (Roonlabs) | New York, NY

*05/2010 - 04/2012*

**Responsibilities:**
- Linked existing C#/Mono audio decoders and playback functionality to native Core Audio, contributing significantly to the Novell MonoMac project for missing Cocoa frameworks.
- Developed native event and UI code for OS X for a cross-platform C#/OpenGL desktop application. Duties included native font rendering, window/menu management, mouse/keyboard events, native text entry, and process forking. Developed MonoMac patches and gained deep knowledge of NSApplication runloop, event handling, and OpenGL compositing.
- Developed an iOS app for two-way syncing and playback of Sooloos media libraries, interfacing with a cross-platform C toolkit for network communication and database management. Sole Objective-C coder and UI designer for this project.
- Overhauled the iPad remote control software, Core Control (formerly Sooloos), originally built in LUA with iPhone Wax. Involved extensive UI modifications, new layouts, expanded network protocol, and new functionality. Primarily LUA with performance-critical sections in Objective-C & C. Achieved 4.5+ star rating.

### Software Engineer (iOS/DevOps) | Sense Networks, Inc. | New York, NY

*03/2008 - 03/2010*

**Responsibilities:**
- Designed and developed Citysense for iPhone pre-official SDK, leveraging API hacking expertise. Managed full codebase and design. Named on patents for contributions to backend data analysis systems. Featured on GigaOM & NY Times.
- Assumed role of network and security engineer, establishing office/colo infrastructure: intranet, firewalls, VPN, file/printer sharing, OS X Collaboration services (iCal, Address Book, WIKI). Built, tested, and deployed Hadoop systems for analytics.
- As a software engineer, created utilities for managing large datasets and authored significant patches for GNUstep's PBXBuild tool (XCode to GNUstep Makefile conversion), becoming an official FSF/GNU project developer.
- Developed CabSense for iPhone, contributing to design and development with the Android team. Created pre-rendered assets and the Quartz 'Radar' view. Ensured secure server/client communication. Created reusable C/Cocoa libraries for third-party CabSense data interaction. Featured on VentureBeat, ZDNet, NY Times.

### Security Consultant (Contract) | People Security | New York, NY

*10/2007 - 12/2007*

**Responsibilities:**
- Researched and developed training materials for an online "secure coding practices" school in direct partnership with Dr. Hugh Thompson.
- Covered topics such as avoiding "stack overflows," "nop sleds," "off-by-one" errors, other "buffer overflow" attacks, and advanced attacks against randomized stack/library addresses.

### Associate Producer / Researcher | AT&T Tech Channel | Bedminster, NJ

*08/2007 - 11/2007*

**Responsibilities:**
- Researched and consulted on guests and topics for the AT&T Tech Channel. Managed bookings and discussion topics with prominent figures including Emanuel Goldstein (2600), Whit Diffie (RSA), Bill Cheswick (Firewalls), Jack Dorsey (Twitter), and H.D. Moore (Metasploit).
- Worked out of the main Bedminster, NJ, former Bell Labs research facility.

## 🛠️ Skills

### Programming Languages

| Skill | Proficiency |
| --- | --- |
| C | ⭐⭐⭐⭐⭐ |
| Objective-C | ⭐⭐⭐⭐⭐ |
| Swift | ⭐⭐⭐⭐⭐ |
| C++ | ⭐⭐⭐⭐ |
| JavaScript | ⭐⭐⭐⭐ |
| C# | ⭐⭐⭐ |
| LUA | ⭐⭐⭐ |
| Python | ⭐⭐⭐ |
| Ruby | ⭐⭐⭐ |

### Tools & Platforms

| Skill | Proficiency |
| --- | --- |
| AI/LLM Tooling (MCPs, Skills, Plugins, Agents) | ⭐⭐⭐⭐⭐ |
| GitHub Actions / CI/CD | ⭐⭐⭐⭐⭐ |
| Datadog (RUM, Dashboards, APM) | ⭐⭐⭐⭐ |
| Jira Automation | ⭐⭐⭐⭐ |
| n8n (Workflow Automation) | ⭐⭐⭐⭐ |

### SDKs & APIs

| Skill | Proficiency |
| --- | --- |
| Core Audio | ⭐⭐⭐⭐⭐ |
| Core MIDI | ⭐⭐⭐⭐⭐ |
| Realm | ⭐⭐⭐⭐⭐ |
| SwiftUI | ⭐⭐⭐⭐⭐ |
| UIKit | ⭐⭐⭐⭐⭐ |
| XCTest | ⭐⭐⭐⭐⭐ |
| iOS/tvOS SDK | ⭐⭐⭐⭐⭐ |
| AVFoundation | ⭐⭐⭐⭐ |
| AppKit | ⭐⭐⭐⭐ |
| Combine | ⭐⭐⭐⭐ |
| Core Animation | ⭐⭐⭐⭐ |
| Core Location / MapKit | ⭐⭐⭐⭐ |
| DriverKit | ⭐⭐⭐⭐ |
| RxSwift | ⭐⭐⭐⭐ |
| StoreKit | ⭐⭐⭐⭐ |
| Max/MSP | ⭐⭐⭐ |
| Metal | ⭐⭐⭐ |
| OpenGL/ES | ⭐⭐⭐ |
| React Native | ⭐⭐⭐ |

## 🎓 Education

### BS, Computer Science | University at Buffalo

## 🔄 Open Source Contributions

### UTM

Contributed a pull request to UTM, a popular virtual machine host for iOS and macOS.

**Links:**
- [Project Link](https://getutm.app/)
- [PR #3055](https://github.com/utmapp/UTM/pull/3055)

### RetroArch

Wrote the AVFoundation camera driver for iOS/macOS/tvOS, credited by name in the commit that upstreamed it. Also authored and merged four more PRs directly, the CoreMIDI, CoreLocation, and CoreAudio microphone drivers (iOS/macOS, plus a later macOS-specific split).

**Links:**
- [Project Link](https://www.retroarch.com/)
- [PR #17657 (AVFoundation camera driver credit)](https://github.com/libretro/RetroArch/pull/17657)
- [PR #17569 (CoreMIDI driver)](https://github.com/libretro/RetroArch/pull/17569)
- [PR #17591 (CoreLocation driver)](https://github.com/libretro/RetroArch/pull/17591)
- [PR #17590 (CoreAudio microphone driver)](https://github.com/libretro/RetroArch/pull/17590)
- [PR #17990 (macOS CoreAudio microphone split)](https://github.com/libretro/RetroArch/pull/17990)

### reicast

Contributed UIKit UI to reicast, a popular emulator for the Sega Dreamcast.

**Links:**
- [Project Link](https://github.com/skmp/reicast-emulator)
- [Flycast (Successor)](https://github.com/flyinghead/flycast)

### RxRealm (RxSwiftCommunity)

Maintainer and contributor to RxRealm, providing RxSwift bindings for Realm Swift within the RxSwiftCommunity.

**Links:**
- [Project Repository](https://github.com/RxSwiftCommunity/RxRealm)

### XMLCoder

Contributed multiple significant pull requests to XMLCoder, a Swift library for encoding and decoding XML using Codable, including attributed intrinsic value coding and dynamic node encoding enhancements.

**Links:**
- [Project Link](https://github.com/MaxDesiatov/XMLCoder/)
- [PR #73 (Attributed Intrinsic Value Coding)](https://github.com/CoreOffice/XMLCoder/pull/73)
- [PR #70 (Dynamic Node Encoding & Fixes)](https://github.com/CoreOffice/XMLCoder/pull/70)

### GLideN64

Contributed to GLideN64, an open-source graphics plugin for N64 emulators.

**Links:**
- [Project Link](https://github.com/gonetz/GLideN64)

### SideJITServer

Contributed to SideJITServer, a project enabling JIT for sideloaded iOS applications, by improving documentation clarity (PR

**Links:**
- [Project Repository](https://github.com/nythepegasus/SideJITServer)
- [Pull Request #150](https://github.com/nythepegasus/SideJITServer/pull/150)

### Mono

Authored C# wrappers by hand for CoreMIDI, CoreAudio, and other Apple Foundation frameworks for MonoMac (now part of Xamarin/MAUI), including key contributions merged via pull requests.

**Links:**
- [Project Link](https://www.mono-project.com/)
- [MonoMac PR #20 (CoreAudio, CoreMIDI)](https://github.com/mono/monomac/pull/20)
- [MonoMac PR #4 (AppKit, Foundation, etc.)](https://github.com/mono/monomac/pull/4)

### MultiPatch

Submitted a pull request (PR #19) to MultiPatch, a versatile ROM patching tool, with proposed enhancements/fixes. (Pending Merge)

**Links:**
- [Project Repository](https://github.com/Sappharad/MultiPatch)
- [PR #19](https://github.com/Sappharad/MultiPatch/pull/19)

### OSSSpeechKit

Added Swift Package Manager (SwiftPM) support to OSSSpeechKit, enabling easier integration for iOS, tvOS, and macCatalyst projects (PR #34).

**Links:**
- [Project Repository](https://github.com/AppDevGuy/OSSSpeechKit)
- [PR #34 (SwiftPM Support)](https://github.com/AppDevGuy/OSSSpeechKit/pull/34)

### sReto

Contributed to sReto, a P2P framework for real-time collaboration in Swift.

**Links:**
- [Project Link](https://github.com/ls1intum/sReto)

### UIForLumberjack

Contributed to UIForLumberjack, an iOS UI library for displaying CocoaLumberjack logs.

**Links:**
- [Project Link](https://github.com/burczyk/UIForLumberjack)

### Play! Framework

Contributed a pull request to the Play! Framework, a high-velocity web framework for Java and Scala.

**Links:**
- [Project Link](https://github.com/jpd002/Play--Framework)
- [PR #44](https://github.com/jpd002/Play--Framework/pull/44)

### EGYWebViewController

Contributed to EGYWebViewController, an in-app browser component for iOS.

**Links:**
- [Project Link](https://github.com/iMokhles/EGYWebViewController)

### PokeMini

Contributed to the PokeMini Libretro core, an emulator for the Pokémon Mini handheld, including a fix for buffer overflows with long filename paths (PR #17).

**Links:**
- [Project Link](https://github.com/libretro/PokeMini)
- [PR #17 (Buffer Overflow Fix)](https://github.com/libretro/PokeMini/pull/17)

### OBD2Connect

Added Swift Package Manager (SwiftPM) support, GitHub Actions validation, and addressed deprecations for OBD2Connect, a Swift library for OBD-II communication (PR #4).

**Links:**
- [Project Repository](https://github.com/Wisors/OBD2Connect)
- [PR #4 (SwiftPM Support & Enhancements)](https://github.com/Wisors/OBD2Connect/pull/4)

### PINCache.Swift (Fork)

Maintained a fork of PINCache.Swift, a fast, non-deadlocking parallel object cache for iOS, tvOS and macOS.

**Links:**
- [GitHub Repository](https://github.com/JoeMatt/PINCache.Swift)

## 🚀 Personal Projects

### Provenance

tvOS & iOS multi-platform emulator. Author and PM.

**Links:** [Website](https://provenance-emu.com)

### iFly

Dreamcast, Naomi and Atomiswave emulator for iPhone, iPad and Apple TV, built on my Flycast fork with a Metal renderer. Runs without JIT. In public beta on TestFlight and by sideload.
Controller support, Metal shaders, save states, and an Apple Watch VMU. Game imports from self-hosted Emulation Server and RomM libraries are in development.


**Links:** [Website](https://ifly-emu.com) | [Releases](https://github.com/JoeMatt/iFly-releases)

### iCube

GameCube and Wii emulator for iPhone and iPad, a Dolphin port with a Metal renderer. Open source, in alpha.
Brought the JIT recompiler back on iOS 26: the Trusted Execution Monitor will not run a freshly written code page until a debugger has touched it, so iCube has an attached broker touch its 288 MB code region once at startup. Falls back to the cached interpreter when no broker is attached, so it never needs JIT to run.


**Links:** [Website](https://icube-emu.com) | [GitHub](https://github.com/Provenance-Emu/iCube)

### Drobo DriverKit

DriverKit driver for the Drobo 8D Thunderbolt array on Apple silicon Macs, replacing the defunct vendor's kernel extension. No kext, no Reduced Security, SIP stays on.
Ships with a SwiftUI dashboard and menu bar app (drive bays, capacity, rebuild progress, two weeks of per-bay history, alerts to notifications or a webhook) and a `drobo` command for scripts and Prometheus-style monitoring. The management protocol was reverse-engineered from the original software. As far as I know it is the only open driver for the direct-attached Thunderbolt Drobos.


**Links:** [Project page](https://joemattiello.dev/drobo-driverkit/) | [GitHub](https://github.com/JoeMatt/drobo-driverkit)

### USBSmart

SMART data for SATA drives in USB docks on Apple silicon Macs, through a read-only DriverKit driver. No kext, no Reduced Security.
macOS gives user programs no way to send ATA commands to a disk behind a USB bridge, so smartctl fails there. USBSmart subclasses Apple's SCSI peripheral driver from user space, so the disk mounts and performs as before while the driver answers IDENTIFY and SMART requests. Includes a `usbsmart` command, a smartctl hand-off, and remote scans of a paired Mac.


**Links:** [Project page](https://joemattiello.dev/usbsmart/) | [GitHub](https://github.com/JoeMatt/usbsmart)

### DriveManager

macOS dashboard for external drives: which drive is on which port and hub, its volumes, speed and free space. Verified copies between drives. Signed and notarized.
SwiftUI app with three views of the same inventory (Rack, Wiring, Wall), live plug and unplug updates, a speed test, and a copy engine that checksums with SHA-256 while reading and reads the destination back to verify. Shows SMART health from USBSmart and bay data from Drobo DriverKit, and manages drives on a paired Mac through DriveLink, my Swift package for Bonjour discovery, code pairing and an encrypted channel (X25519, HKDF-SHA256, ChaCha20-Poly1305).


**Links:** [Project page](https://joemattiello.dev/DriveManager/) | [GitHub](https://github.com/JoeMatt/DriveManager) | [DriveLink](https://github.com/JoeMatt/drivelink)

### Virtual Jaguar (libretro)

Maintainer of the hard-forked Atari Jaguar core and author of its desktop app for macOS, Windows and Linux (v3.9.0). The first cross-platform open-source Jaguar CD emulation and the first shipped Jaguar Voice Modem emulation; 1,559 commits since v2.3.2.
Revived from an abandoned upstream. All 10 locally-available CD titles boot to game code under both HLE and real BIOS. The Voice Modem protocol was reverse-engineered by disassembling the retail Ultra Vortek ROM, and Ultra Vortek modem netplay is verified on two physical iOS devices. Also JagLink/CatBox link play over TCP and RetroArch netplay, 2x internal resolution with real supersampling, full-precision gouraud rendering, JagGD cartridge support, and Team Tap / Pro Controller / 6D peripherals.
v3.9.0 (October 2026) added a standalone desktop app for the same core (virtualjaguar.org/app.html): ~15k lines of C++17 over SDL3, Dear ImGui and OpenGL 3.3, driving the core through the same retro_* API RetroArch uses, so every core option and save state behaves the same in both. It has a game library identified by CRC32 against the No-Intro and Redump databases with box art, RetroArch .slangp shaders through librashader, cheats, RetroAchievements with a hardcore mode, save states with thumbnails, per-device and per-game input remapping, and link-cable netplay over LAN. One reusable CI workflow builds and verifies every package: a universal macOS .app (Apple Silicon + Intel), a Windows installer and portable zip, Linux AppImage and .deb for x86_64 and aarch64, each listed in SHA256SUMS.txt, the macOS app Developer ID-signed and notarized in CI, and Homebrew, winget, Scoop and Flatpak manifest templates rendered on every run.
Development ran on a purpose-built Claude Code harness: per-issue agent guides, a custom debug skill routing 105 headless probes and harnesses, worktree-parallel agents, and AI review alongside an acid-test regression gate across 23 CI workflows. The same process published a falsified hypothesis and a retraction: the experimental DRAM/bus timing model closes ~0% of the measured Doom pacing gap, and an earlier +2.0% figure was withdrawn once the bus model was found to double-count the 68000's own cycle. 1,559 commits from v2.3.2 to v3.9.0.


**Links:** [GitHub](https://github.com/libretro/virtualjaguar-libretro) | [Releases](https://github.com/libretro/virtualjaguar-libretro/releases) | [Desktop app](https://virtualjaguar.org/app.html)

### Atari Jaguar 240p Test Suite

Maintainer of the Atari Jaguar fork of the 240p Test Suite (BitJag's port of Artemio Urbina's suite): 31 PRs merged and 12 releases (v0.6.4 to v1.3.1) between April 19 and 28, 2026.
Calibration patterns, lag and scroll tests, audio sweeps and hardware probes on one bare-metal cart ROM, in C and Jaguar assembly. Built with Claude Code; Copilot or Qodo reviewed every merged PR. Added PAL/NTSC region switching across 10 procedural pattern functions, EEPROM, Jaguar CD, JagLink and TOM video-mode probes, and a CI smoke test that builds the Virtual Jaguar libretro core and boots each PR's ROM for 60 frames, uploading the last frame as an artifact.


**Links:** [GitHub](https://github.com/JoeMatt/atari_jaguar_240p_test_suite) | [Releases](https://github.com/JoeMatt/atari_jaguar_240p_test_suite/releases) | [Screenshots](https://github.com/JoeMatt/atari_jaguar_240p_test_suite#screenshots)

### Hero Transitions

Maintained and contributed to Hero, a library for building custom view controller transitions in Swift.

**Links:** [GitHub](https://github.com/HeroTransitions/Hero)

### RxReachability

Took over maintenance for RxReachability, a RxSwift wrapper for Apple's Reachability framework.

**Links:** [GitHub](https://github.com/RxSwiftCommunity/RxReachability/)

### Bass Station 2 for Max/MSP

Developed a Max for Live device to control the Novation Bass Station II synthesizer.

**Links:** [GitHub](https://github.com/JoeMatt/BassStationIIMaxForLive)

### iPhreak

Created a native DTMF generator for the original iPhone (Objective-C/GPL) pre-SDK as part of early iPhone software hacking efforts.

**Links:** [Google Code (Original - Inactive)](http://iphreak.googlecode.com)

### Question of the Day

Contracted to add features to an existing iPhone application, "Question of the Day."

**Links:** [App Store](https://apps.apple.com/us/app/qotd-question-of-the-day/id6472935809) | [App Store Link](https://apps.apple.com/us/app/qotd-question-of-the-day/id6472935809)

### MixMan DM2 USB/MIDI driver for OS X

(unofficial, reverse engineered protocol) Home, MacUpdate Reviews (C and C++ mix for driver. Obj-C and Quartz Composer for front-end)

**Links:** [GitHub Releases](https://github.com/JoeMatt/dm2usbmididriver/releases)

### OS X driver for Starr Labs USB Guitar

Developed an OS X USB driver for Starr Labs MIDI guitars (Objective-C & C).

**Links:** [Starr Labs Support](https://www.starrlabs.com/support/) | [Ztar Product Page](https://www.starrlabs.com/ztar-midi-guitar/)

### OS X driver for Aurora Mixer

Created an OS X driver for the Aurora digital audio mixer (Objective-C & C), hosted on GitHub.

**Links:** [GitHub Repository](https://github.com/joematt/aurora-mixer-drivers)

### Pbxbuild

Submitted major patches to the Pbxbuild tool, enabling conversion of complex Xcode projects to Linux/Windows compatible GNU Makefiles for cross-platform compilation.

**Links:** [Patch Discussion (Mailing List)](https://lists.gnu.org/archive/html/gnustep-dev/2009-11/msg00046.html)

---

*Last updated: December 20, 2026*

*This README was automatically generated from my [resume.yaml](resume.yaml) file.*

*Contact information has been obfuscated to prevent automated scraping.*