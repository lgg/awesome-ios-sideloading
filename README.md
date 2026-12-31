<p align="center">
  <img src="docs/assets/logo.svg" alt="Awesome iOS Sideloading logo" width="200"/>
</p>

<h1 align="center">Awesome iOS Sideloading</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"/></a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey" alt="License: CC0 1.0"/>
  </a>
  <a href="https://github.com/lgg/awesome-ios-sideloading/commits/master">
    <img src="https://img.shields.io/github/last-commit/lgg/awesome-ios-sideloading" alt="Last Commit"/>
  </a>
  <a href="CONTRIBUTING.md">
    <img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs Welcome"/>
  </a>
</p>

> A curated list of tools and resources for sideloading apps on iOS, iPadOS, and tvOS: installers, signing utilities, self-hosted servers, JIT, pairing tools, and app sources.

**[Find a tool](#start-here)** · **[Projects](#projects)** · **[Compatibility](COMPATIBILITY.md)** · **[Contribute](CONTRIBUTING.md)**

This list focuses on **the sideloading ecosystem itself** and closely related native execution environments with documented sideloading or JIT workflows, not general app collections or modified or pirated IPA files. Links prefer original developers and primary documentation. Inclusion is **not an endorsement or a security audit**. Project availability, signing restrictions, iOS support, and maintenance can change.

_Last catalog review: 2026-10-25. Android-host and pairing entries reviewed: 2026-11-28. Start here, SideInstaller, siboot, StikDebug, AltKeeper and local VPN alternatives reviewed: 2026-12-29. Emulation and compatibility layers reviewed: 2026-12-29. AltKeeper signing identity export reviewed: 2026-12-30. Project descriptions are based on upstream documentation unless stated otherwise; entries are **not independently security-audited or tested on all physical devices**._

## Contents

- [Start here](#start-here)
- [Projects](#projects)
  - [App installers and managers](#app-installers-and-managers)
  - [Emerging on-device signers](#emerging-on-device-signers)
  - [Hosted signing front ends](#hosted-signing-front-ends)
  - [Desktop installers and setup](#desktop-installers-and-setup)
  - [Android-host sideloading](#android-host-sideloading)
  - [Refresh, AltServer, and self-hosting](#refresh-altserver-and-self-hosting)
  - [Signing and IPA tooling](#signing-and-ipa-tooling)
  - [Signing and authentication libraries](#signing-and-authentication-libraries)
  - [IPA inspection and authorized research](#ipa-inspection-and-authorized-research)
  - [TrollStore ecosystem](#trollstore-ecosystem)
  - [JIT and local networking](#jit-and-local-networking)
  - [Emulation and compatibility layers](#emulation-and-compatibility-layers)
    - [Operating systems and application runtimes](#operating-systems-and-application-runtimes)
    - [PC gaming](#pc-gaming)
    - [Console emulators](#console-emulators)
  - [Device pairing and developer infrastructure](#device-pairing-and-developer-infrastructure)
  - [App sources and discovery](#app-sources-and-discovery)
  - [Hosted developer beta distribution](#hosted-developer-beta-distribution)
  - [Self-hosted distribution and app sources](#self-hosted-distribution-and-app-sources)
  - [Projects in development](#projects-in-development)
  - [Apple TV and legacy devices](#apple-tv-and-legacy-devices)
- [Region-specific marketplaces](#region-specific-marketplaces)
- [Documentation](#documentation)
- [Research notes and scope](#research-notes-and-scope)
- [Communities and support](#communities-and-support)
- [Safety and limitations](#safety-and-limitations)
- [License](#license)
- [Contributing](#contributing)

## Start here

For routine sideloading with a free Apple Account, use [LiveContainer](https://github.com/LiveContainer/LiveContainer) as the single installed host and [SideInstaller](https://github.com/FrizzleM/SideInstaller) inside it to manage installations, updates and signing. Choose the initial setup based on your iOS version.

### iOS 17.4–26.x: set up once from a computer

1. Install [AltKeeper](https://github.com/BartolomeoRusso9/altkeeper/releases) **v0.7.0 or newer** on Windows, macOS or Linux. Connect the iPhone, trust the computer, enable Developer Mode if prompted, sign in with your Apple Account, save its password on the host and export the pairing file. For iOS 26.4 and later in this range, use a [compatible remote pairing record](https://github.com/FrizzleM/SideInstaller#ios-264-to-26x-a-remote-pairing-file); [iloader](https://github.com/nab138/iloader) can generate one if needed.
2. In AltKeeper, add the official LiveContainer source and install **LiveContainer** (the standalone app, not the combined build).

   ```text
   https://github.com/LiveContainer/LiveContainer/releases/download/nightly/apps_nightly.json
   ```

3. In AltKeeper, open Settings → Apple ID → **Export signing certificate (.p12)**, choose a password and select Download ([requirements and export instructions](COMPATIBILITY.md#exporting-the-altkeeper-signing-identity)). Transfer the exported signing identity and pairing file privately to the iPhone. In LiveContainer, open Settings → Import Certificate, select the file and enter its password; run [JIT-less Mode Diagnose → Test JIT-Less Mode](https://livecontainer.github.io/docs/installation/standalone#jit-less-mode).
4. In LiveContainer, open Sources and add the official SideInstaller source. Install SideInstaller **inside LiveContainer**.

   ```text
   https://raw.githubusercontent.com/FrizzleM/SideInstaller/main/frizzlem.json
   ```

5. Open SideInstaller, sign in with the same Apple Account and developer team, import the pairing file and the matching certificate from Tools → Certificates. Allow local network access. With a compatible computer-generated Lockdown record, first try the [direct connection](https://github.com/FrizzleM/SideInstaller#couldnt-connect-to-this-iphone) over Wi-Fi. For remote-only pairing, or if the direct route fails with a supported record, set up WireGuard:

   - Install [WireGuard](https://apps.apple.com/app/id1441195209) from the App Store.
   - In SideInstaller → Settings → Backup connection, share `Loopback.conf` to WireGuard ([official config](https://sideinstaller.net/loopback)).
   - Enable Loopback in WireGuard, then return to SideInstaller. Keep Wi-Fi on; see [connection requirements](#local-loopback-vpn).
6. In SideInstaller, add the official LiveContainer source.

   ```text
   https://github.com/LiveContainer/LiveContainer/releases/download/nightly/apps_nightly.json
   ```

7. Back up your LiveContainer data before replacing the host. Install LiveContainer from that source **over your existing installation**, retaining its bundle ID, developer team and app data. SideInstaller may close while iOS replaces its host. This step gives SideInstaller the IPA it needs to manage future updates and refreshes.
8. Reopen LiveContainer; if needed, reimport the same certificate and re-run the JIT-less test. Reopen SideInstaller → My Apps → LiveContainer and test Refresh. Confirm the guest apps and their data still open.

**Result:** one of the three active free-account app slots is occupied by LiveContainer; two remain free, provided you have no other separately sideloaded apps. Subsequent installs, updates and refreshes can be managed on the iPhone.

### iOS 27 and newer: set up directly on the iPhone

1. Install [a-Shell mini](https://apps.apple.com/app/id1543537943) (or [a-Shell](https://apps.apple.com/app/id1473805438)) and [WireGuard](https://apps.apple.com/app/id1441195209) from the App Store.
2. Download the [official Loopback.conf](https://sideinstaller.net/loopback), import it into WireGuard (Add a tunnel → Create from file or archive) and activate Loopback. Follow the [official siboot setup instructions](https://github.com/FrizzleM/siboot/tree/main/ashell#running-it). Developer Mode, Wi-Fi and local network access are required. Open a-Shell and install siboot:

   ```sh
   curl -fsSL https://raw.githubusercontent.com/FrizzleM/siboot/main/ashell/install.sh | sh
   ```

3. In siboot, select Install → SideInstaller → Install and complete the initial pairing in iOS Settings when prompted. Alternatively, run the following command and follow the [official SideInstaller installation guide](https://sideinstaller.net/install.html):

   ```sh
   siboot install sideinstaller
   ```

4. Open SideInstaller and sign in with the same Apple Account used by siboot. The initial install hands off the pairing record and signing certificate. In SideInstaller, add the official LiveContainer source and install **LiveContainer** (standalone).

   ```text
   https://github.com/LiveContainer/LiveContainer/releases/download/nightly/apps_nightly.json
   ```

5. From SideInstaller → Tools → Certificates, export the active signing certificate as a `.p12`. Import it in LiveContainer → Settings → Import Certificate and complete the [JIT-less mode test](https://livecontainer.github.io/docs/installation/standalone#jit-less-mode).
6. In LiveContainer, open Sources and add the official SideInstaller source. Install SideInstaller **inside LiveContainer**.

   ```text
   https://raw.githubusercontent.com/FrizzleM/SideInstaller/main/frizzlem.json
   ```

7. Open the copy of SideInstaller inside LiveContainer. Sign in with the same Apple Account and developer team; import the pairing file and matching signing certificate. Keep WireGuard Loopback active and use only the nested SideInstaller for the remaining steps; close siboot and the standalone SideInstaller so only one app serves the local tunnel.
8. In that copy of SideInstaller, add the official LiveContainer source.

   ```text
   https://github.com/LiveContainer/LiveContainer/releases/download/nightly/apps_nightly.json
   ```

9. Back up any existing LiveContainer data. Install LiveContainer over the existing installation without changing its bundle ID or signing team. Reopen LiveContainer, reimport the certificate and test JIT-less if needed.
10. Open the copy of SideInstaller inside LiveContainer → My Apps → LiveContainer and verify Refresh and your guest apps. Only then remove the separately installed SideInstaller.

**Result:** one active sideloaded-app slot is occupied by LiveContainer, leaving two free on a free Apple Account if there are no other sideloaded apps. No computer is needed for either setup or subsequent refreshes.

### Local loopback VPN

- **SideInstaller and siboot:** [WireGuard](https://apps.apple.com/app/id1441195209) with [Loopback.conf](https://sideinstaller.net/loopback). A compatible computer-generated Lockdown record may work directly without a VPN; self-pairing and remote-only records use loopback on Wi-Fi. See [connection details](COMPATIBILITY.md#local-loopback-vpn-alternatives).
- **StikDebug:** [Clash Mi](https://apps.apple.com/app/id6744321968) with its [official loopback.yaml](https://github.com/StikDebug/StikDebug/blob/main/loopback.yaml). In StikDebug, open Settings → Set Up Loopback VPN, then select the profile in Clash Mi and activate it.
- **LocalDevVPN:** removed from the App Store in December 2026. Existing installations may still work; previous users can try their purchase history. It is not a prerequisite for either recommended workflow.

Install the VPN companion directly from the App Store, not inside LiveContainer. Its system VPN extension needs native iOS registration and entitlements; neither App Store VPN app occupies a sideloaded-app slot. Only one loopback VPN should be active at a time.

### Find a tool by task

| I want to… | Recommended starting points (in priority order) |
| --- | --- |
| Install IPAs using a free Apple Account | [SideInstaller](https://github.com/FrizzleM/SideInstaller), [AltKeeper](https://github.com/BartolomeoRusso9/altkeeper) |
| Refresh apps directly on my iPhone | [SideInstaller](https://github.com/FrizzleM/SideInstaller), [siboot](https://github.com/FrizzleM/siboot) |
| Set up from Windows, macOS or Linux | [AltKeeper](https://github.com/BartolomeoRusso9/altkeeper), [iloader](https://github.com/nab138/iloader), [Impactor](https://github.com/claration/impactor) |
| Set up directly on my iPhone (iOS 27+) | [siboot](https://github.com/FrizzleM/siboot) + [SideInstaller](https://github.com/FrizzleM/SideInstaller) |
| Install apps from Android | [iDroidLoader](https://github.com/AvianJay/idroidloader), [iloader-android](https://github.com/Souitou-iop/iloader-android) |
| Install apps on another iPhone from my iPhone | [SideInstaller — Tools → Side by Side](https://github.com/FrizzleM/SideInstaller) |
| Sign apps using my own certificate | [SideInstaller](https://github.com/FrizzleM/SideInstaller), [Feather](https://github.com/claration/feather), [Ksign](https://github.com/Nyasami/Ksign) |
| Run multiple guest apps inside one signed host | [LiveContainer](https://github.com/LiveContainer/LiveContainer) |
| Automatically renew signatures from a computer or home server | [AltKeeper](https://github.com/BartolomeoRusso9/altkeeper) |
| Install apps without the 7-day limit on compatible iOS versions | [TrollStore](https://github.com/opa334/TrollStore) (iOS 14.0 beta 2–16.6.1, 16.7 RC — build 20H18, 17.0) |
| Enable JIT in compatible apps | [SideInstaller](https://github.com/FrizzleM/SideInstaller), [StikDebug](https://github.com/StikDebug/StikDebug), [SideJITServer](https://github.com/nythepegasus/SideJITServer) |
| Set up a local loopback VPN for sideloading or JIT | [WireGuard](https://apps.apple.com/app/id1441195209) (SideInstaller/siboot); [Clash Mi](https://apps.apple.com/app/id6744321968) (StikDebug) |
| Inspect installed provisioning profiles and their expiration dates | [SideInstaller](https://github.com/FrizzleM/SideInstaller), [StikDebug — Tools → App Expiry](https://github.com/StikDebug/StikDebug) |
| Create and export device pairing records | [AltKeeper](https://github.com/BartolomeoRusso9/altkeeper), [iloader](https://github.com/nab138/iloader), [idevice_pair](https://github.com/jkcoxson/idevice_pair) |

See [COMPATIBILITY.md](COMPATIBILITY.md) for signing, device and connection requirements. Keep pairing records and signing keys private.

## Projects

Short descriptions deliberately keep this page readable. Technical prerequisites, refresh behavior, and compatibility caveats belong in [COMPATIBILITY.md](COMPATIBILITY.md) or the upstream documentation.

### App installers and managers

- **[AltStore Classic](https://github.com/altstoreio/AltStore)** — Open-source app manager that signs IPAs through an Apple Account, with Remote AltServer support since 2.3. [Website](https://altstore.io/). The [2.3.1 release notes](https://github.com/altstoreio/FAQ/blob/main/release-notes/altstore.md) document October 2026 fixes for `-80045`, 2FA and background refresh.
- **[AltLoad](https://github.com/mirazbakis/AltLoad)** — Experimental on-device installer for AltStore, SideStore and LiveContainer. Its author documents iOS 27+ self-pairing; iOS 18–26 requires a pairing file from a computer. Avoid relying on third-party shared certificates/DNS install shortcuts.
- **[Apparition](https://github.com/illixion/Apparition)** — Experimental on-device IPA/DEB signing, install and refresh for iPhone/iPad, Apple TV and **Apple Vision Pro**, with desktop-assisted pairing, optional LocalDevVPN (delisted), and JIT methods claimed on supported firmware. First installation requires a computer; inspect supported hardware and app requirements.
- **[Feather](https://github.com/claration/feather)** — Open-source, on-device IPA signing, installation, and source management using developer certificates.
- **[Ksign](https://github.com/Nyasami/Ksign)** — Open-source on-device IPA signer and installer.
- **[LiveContainer](https://github.com/LiveContainer/LiveContainer)** — Runs guest iOS apps inside one signed container. Its [official installation guide](https://livecontainer.github.io/docs/installation) explicitly **does not support Sideloadly or most online signers** for installing LiveContainer; setup and guest compatibility vary.
- **[MultiStore](https://github.com/lungustefan/MultiStore)** — Community SideStore fork that associates apps with multiple Apple Accounts and refreshes them per account; each account still has Apple's limits.
- **[NexStore](https://github.com/NexSideloading/NexStore)** — Open-source, certificate-based on-device app signer and AltStore-source-compatible manager.
- **[RyukSign](https://github.com/faroukbmiled/RyukSign)** — Feather-derived signer with on-device tweak management, local file transfer, and app-source support.
- **[Scarlet](https://usescarlet.com/)** — Proprietary on-device app installer and source manager with direct-install, certificate-based and computer-assisted methods; shared certificates can be revoked. [Developer's GitHub page](https://github.com/DebianArch64/Scarlet).
- **[SideKick](https://github.com/huzaifah1530-bot/SideKick)** — SideStore-derived iOS app manager with IPA library, GitHub Releases/Actions update tracking, multiple Apple Account identities and LiveContainer integration. **Early prerelease v0.10.0:** maintainer explicitly says many advanced functions are still being integrated/tested; requires SideStore-compatible signing and device setup.
- **[DLiPA](https://github.com/AhmedBafkir/DLiPA)** — On-device iOS 13+ App Store client for authorized Apple Account downloads, older versions, storefront choice and multiple accounts. [v1.4](https://github.com/AhmedBafkir/DLiPA/releases/tag/v1.4) ships an IPA; **App Store FairPlay/entitlements still apply** and the maintainer warns that its direct-install workflow may not preserve normal update behavior.
- **[siboot](https://github.com/FrizzleM/siboot)** — SideInstaller's official port to the App Store terminals a-Shell and a-Shell mini: on-device IPA signing, installation, renewal and pairing management without using an additional sideloaded-app slot. iOS 27+ self-pairing; earlier iOS requires a computer-generated pairing file and is **not yet verified on a real iPhone by upstream**. Uses WireGuard loopback or compatible direct connectivity. [Setup and test status](https://github.com/FrizzleM/siboot/tree/main/ashell).
- **[SideInstaller](https://github.com/FrizzleM/SideInstaller)** — On-device IPA installation and refresh using an Apple Account or your own certificate/profile; includes sources, JIT, profile diagnostics, pairing management and Side by Side installation onto another iPhone. Runs inside LiveContainer; import an existing app's IPA before refreshing it. Self-pairing on iOS 27+; earlier supported versions require a compatible pairing file. Supports [WireGuard loopback or compatible direct connection](https://github.com/FrizzleM/SideInstaller#couldnt-connect-to-this-iphone). [Official download site](https://sideinstaller.net/).
- **[SideStore](https://github.com/SideStore/SideStore)** — AltStore-derived sideloading manager that installs and refreshes apps on-device after setup. **Avoid 0.6.4 and earlier for current sign-in:** [0.6.4 release notes](https://github.com/SideStore/SideStore/releases/tag/0.6.4) explicitly warn authentication is broken; later alpha/nightly builds may still have issues.
- **[TrollStore](https://github.com/opa334/TrollStore)** — Installs IPAs persistently via a CoreTrust vulnerability on iOS 14.0 beta 2–16.6.1, 16.7 RC (20H18), and 17.0 on compatible devices.

### Emerging on-device signers

These smaller or newer projects offer interesting functionality, but **activity and a public repository do not demonstrate security, installation reliability, or successful auto-updates**. Prefer original releases and review how certificates and manifests are handled.

- **[BatSign](https://github.com/8yy/BatSign)** — Feather-derived IPA signer claiming background update checks and automated installation; independently verify background operation and iOS prompts.
- **[EnSign](https://github.com/cc158999/EnSign)** — On-device signing manager with source support, tweak injection, and update features; consult its Chinese-language documentation.
- **[ForgeSign](https://github.com/Mesutcydev/ForgeSign-iOS)** — On-device IPA re-signer with certificate management and loopback OTA installation.
- **[Signa](https://github.com/zwsn/Signa)** — Open-source SwiftUI IPA signer for iOS 17+ with local signing, Keychain credential storage, custom certificate support, AltStore v2 sources, and OTA installation via a self-hostable manifest worker.
- **[SignOs](https://github.com/ihateios/SignOs)** — Feather-derived on-device signer claiming scheduled updates, app cloning and background signing. **Feature claims need independent verification:** the first published IPA is v1.0.0 (Sep 2026) and iOS background install prompts/certificate expiry remain subject to platform restrictions.
- **[SwiftIPA](https://github.com/xsxs18-dev/SwiftIPA)** — Swift on-device signer with IPA inspection, tweak injection, source support, and an optional public manifest relay; check its network/privacy model.
- **[Wax](https://github.com/dylldev/wax-signer)** — Small open-source on-device IPA signing and installation project; early-stage, compatibility not independently verified.

### Hosted signing front ends

**Sensitive trust boundary:** these websites send your IPA and/or **private signing materials** to a remote signing service. A public repository for the website is **not proof that its signing backend is trustworthy**. Prefer local signing where practical, and **never upload your primary development certificate or Apple Account credentials to an untrusted operator**.

- **[Feather Installer](https://github.com/yodaluca23/Feather-Installer)** — Web front end that fetches Feather releases and uses the **third-party ipasign.cc API** to sign/install them; its documentation explicitly says the `.p12`, mobile provisioning profile, and password are transmitted to the service.
- **[Purple Installer](https://github.com/username252510/Purple-Installer)** — Browser-based installer for Feather, Ksign and SideInstaller; sends signing credentials to the **separate Daisuke Signer API**, not just to the front-end website.

### Desktop installers and setup

- **[althea](https://github.com/vyvir/althea)** — Linux GUI for AltServer-Linux with x86_64/ARM support; upstream calls it early-stage.
- **[AppRestore](https://github.com/J3ckJ/AppRestore)** — Windows/macOS USB tool to restore **previously acquired** offloaded or removed App Store apps using your own Apple Account, or to install eligible existing IPA files. Does not defeat FairPlay or make unavailable paid apps free; GUI release archives are unsigned and should be checked against upstream SHA-256 sums.
- **[iloader](https://github.com/nab138/iloader)** — Cross-platform graphical installer for SideStore and IPAs, with pairing-file, certificate, and App ID management.
- **[iloader Fedora COPR packaging](https://github.com/anudeepd/iloader-fedora-copr-ci)** — Fedora x86_64 community packaging and scheduled upstream version checks for iloader, distributed via **COPR**, not official Fedora repositories. Rewraps upstream binary RPM rather than compiling from source; follow upstream signing/trust guidance.
- **[Ferrie](https://github.com/leo1394/homebrew-ferrie)** — Cross-platform Windows/macOS/Linux CLI that **installs already signed/eligible IPAs** on connected iOS devices (using go-ios or Apple CoreDevice), as well as Android packages. Supports local files and URLs, but **does not sign IPAs or bypass FairPlay**; released v0.2.8.
- **[Catapult](https://github.com/byrvr/catapult)** — macOS 14+ signing/install workspace for iPhone, iPad and Apple TV, with planned renewal before seven-day expiry and **optional encrypted IPA sync** between your own Macs. Developer-reported functionality; private sessions and sync keys require protection.
- **[Impactor](https://github.com/claration/impactor)** — Cross-platform iOS/iPadOS/tvOS sideloading application (formerly PlumeImpactor).
- **[ipaverse](https://github.com/bahattinkoc/ipaverse)** — Apple Silicon macOS app for IPA acquisition, inspection, re-signing, and device installation; downloaded FairPlay-encrypted packages are not automatically re-signable.
- **[iPASide](https://github.com/pwnapplehat/iPASide)** — Open-source Windows-focused IPA installer using an Apple Account.
- **[DenizSigner](https://github.com/LaFAirs/DenizSigner)** — Local-first Windows x64 IPA signer/USB installer using Tauri, Rust and Apple Account authentication; v0.1.0 publishes installer/MSI/portable releases. **Early-stage, Windows-only**, with some device-workflow screenshots explicitly marked pending; credentials and pairing files remain sensitive.
- **[iOS App Signer](https://github.com/DanTheMan827/ios-app-signer)** — macOS utility for re-signing apps and producing installable IPA files.
- **[IPAForge](https://github.com/IPAForge/ipaforge)** — Cross-platform desktop installer for SideStore, LiveContainer+SideStore and personal-account IPA signing/refresh. **Alpha 0.1.0-alpha.7** with official Linux/Windows/macOS release assets and Sigstore attestations; not independently tested, and desktop notarization/code signing is incomplete.
- **[IPASIGN](https://github.com/CyberTKR/IpaSigner)** — Qt 6 macOS GUI/CLI for local IPA re-signing with zsign and optional App Store Connect provisioning; early-stage project.
- **[Lodestar](https://github.com/asroya/lodestar)** — Experimental native Rust macOS Apple Account sideloader for iPhone/iPad/tvOS. Maintainer reports actual USB iPhone and already-paired Apple TV 4K installs; **refresh is manual**, initial Apple TV pairing and some JIT/OS paths unverified.
- **[ModStaller](https://github.com/Crafttino21/ModStaller)** — Early-stage Linux/Windows IPA installer with Apple Account signing, Wi-Fi renewal and JIT; upstream claims iOS 27 and tvOS support, but Android-host installation is **planned, not available**.
- **[ios-deploy](https://github.com/ios-control/ios-deploy)** — macOS command-line installation and debugging of apps on physical iOS devices; older development workflow, check recent device support.
- **[RestoreAppStore](https://github.com/freeon1989/RestoreAppStore)** — Open-source Windows x64 tool for downloading previously acquired Apple-signed IPAs and optional USB installation; not a signer. **Unsigned releases; Apple Account secrets are passed to ipatool-cpp via process arguments.**
- **[Sidelight](https://github.com/second-light/sidelight)** — Open-source macOS, Windows and Linux IPA installer for Apple devices, including Apple TV, with automatic refresh over USB, Wi-Fi or Tailscale, automatic app updates from GitHub releases, and custom certificate support. Windows builds are unsigned.
- **[Sideloadly](https://sideloadly.io/)** — Windows/macOS sideloading utility with Wi-Fi installation and optional automatic refresh. Proprietary; official website.
- **[Sideloader](https://github.com/Dadoum/Sideloader)** — Open-source cross-platform IPA installation alternative, including Linux.
- **[Splice](https://github.com/franklintra/splice)** — Sideloader fork adding cross-platform, multi-account refresh scheduling and installation management; community-maintained, check supported versions.

### Android-host sideloading

These unofficial projects explore using Android as the installation or pairing host rather than a desktop. Distinguish first-time pairing, IPA signing, and installing an already-signed IPA. None is independently verified here on physical iOS devices.

- **[iDroidLoader](https://github.com/AvianJay/idroidloader)** — Community Android port of [iloader](https://github.com/nab138/iloader) with signed ARM64 [nightly APKs](https://github.com/AvianJay/idroidloader/releases/tag/nightly), Apple Account signing and Wi-Fi IPA installation. Its [Android guide](https://github.com/AvianJay/idroidloader/blob/main/ANDROID.md) documents initial wireless RemotePairing on iOS 27+, but earlier iOS needs an existing compatible pairing record and Wi-Fi connectivity configured beforehand. No root required; upstream reports emulator and protocol tests, not a complete physical-device installation test.
- **[iloader-android](https://github.com/Souitou-iop/iloader-android)** — Separate unofficial experimental port of [iloader](https://github.com/nab138/iloader) targeting direct Android-to-iPhone USB-OTG installation with built-in usbmuxd. **Upstream explicitly says it has not been tested on a real iPhone.**
- **[Termux-usbmuxd](https://github.com/usedoperative-sudo/termux-usbmuxd)** — Rootless Termux wrapper for usbmuxd using Termux:API USB access; documents USB-OTG pairing with `idevicepair` and device communication. It is a transport/pairing building block, not a standalone Apple Account signer; modern RemotePairing and end-to-end SideStore bootstrap are not independently verified.

### Refresh, AltServer, and self-hosting

- **[AltDaemonModern](https://github.com/emp0ry/AltDaemonModern)** — Rootless-jailbreak-specific AltStore/AltDaemon adaptation for on-device signing; **not** a no-jailbreak alternative.
- **[KeepAlive](https://github.com/oli-zr/keepalive)** — macOS menu-bar app that rebuilds and re-installs **your own Xcode projects** before free developer profiles expire via `xcodebuild` and `devicectl`; requires macOS 14+, Xcode 15+ and a periodically reachable iPhone. **Not a generic IPA refresher.**
- **[iPhoneLoadly](https://github.com/lemehavit/iPhoneLoadly)** — Experimental **Debian 13 amd64** self-hosted Rust signer with Apple Account/2FA, one-time USB pairing, Wi-Fi installation and scheduled renewal before free-signing expiry. [v0.3.0-alpha.5](https://github.com/lemehavit/iPhoneLoadly/releases/tag/v0.3.0-alpha.5) ships Linux tarball and checksum; **requires an always-on host**, and pairing/auth data must stay behind private authenticated HTTPS.
- **[AltKeeper](https://github.com/BartolomeoRusso9/altkeeper)** — Cross-platform IPA signing, source-based installation, pairing export and independent provisioning-profile renewal over USB or Wi-Fi, with a web UI, Docker and built-in Anisette V3. [v0.7.0](https://github.com/BartolomeoRusso9/altkeeper/releases/tag/v0.7.0) adds native password-protected `.p12` export of the existing signing identity for LiveContainer and SideInstaller. Direct renewal is separate from AltServer discovery; unattended renewal uses stored Apple Account credentials.
- **[AltServer macOS 27 Anisette Fix](https://github.com/kimziro/altserver-macos27-anisette-fix)** — **Unofficial experimental** patched AltServer for **Apple Silicon macOS 27**, addressing specific Anisette identity/`machineID` installation failures. v1.3.3 includes a companion AltStore build; only a narrow USB install scenario is reported tested, **not unattended refresh or all Apple login errors**.
- **[AltServer-Linux](https://github.com/NyaMisty/AltServer-Linux)** — Linux port of the AltServer protocol/CLI; review current compatibility and maintenance before deployment.
- **[anisette-v3-server](https://github.com/Dadoum/anisette-v3-server)** — Self-hosted Anisette v1/v3 identity service compatible with SideStore-style signing and AltServer-Linux; Apple authentication changes can break compatibility.
- **[SideStore Anisette server list](https://github.com/SideStore/anisette-servers)** — Official recommended Anisette endpoints and contribution criteria, with machine-readable server metadata; server inclusion does not establish credential trust.
- **[omnisette-server](https://github.com/SideStore/omnisette-server)** — SideStore-maintained HTTP wrapper around Omnisette supporting Anisette v1/v3 protocols.
- **[SideStore Auto Refresh](https://github.com/NRG-Wardog/sidestore-auto-refresh)** — Community project combining LiveContainer and SideStore with an automatic-refresh workflow; check upstream prerequisites.
- **[Sideloop](https://github.com/filippofinke/sideloop)** — Self-hosted Linux/macOS service to re-sign and reinstall IPAs over local Wi-Fi before free provisioning expires; host must remain available and the iPhone unlocked for refresh.
- **[SignTools](https://github.com/SignTools/SignTools)** — Self-hosted web service for signing and installing apps using a macOS signing builder.
- **[Sideloadly Monitor](https://github.com/recallsangel/sideloadly-monitor)** — Experimental macOS launchd monitor for Sideloadly's renewal daemon with Telegram alerts, status and conditional restart. Reads Sideloadly's internal SQLite state, so compatibility may break after Sideloadly updates.
- **[SignTools GitHub Actions Builder](https://github.com/maxexcloo/signtools-builder)** — Community-maintained macOS Actions worker for SignTools using Tailscale and reusable Apple authentication sessions; requires tightly scoped repository secrets and a private signing backend.
- **[SignTools CI (official)](https://github.com/SignTools/SignTools-CI)** — Official GitHub Actions/Semaphore signing-worker template for self-hosted SignTools. **SignTools 3.0+ does not support free developer accounts** according to this project's README; use a private repo and protect CI tokens/sessions.
- **[SignTools Builder (official)](https://github.com/SignTools/SignTools-Builder)** — First-party standalone worker for your own Mac, instead of an external CI provider. **No built-in HTTPS**; its README warns that other devices on the network may be able to run commands through the service. Keep isolated and protect credentials.
- **[Torch](https://github.com/trollzem/torch)** — Experimental macOS menu-bar app for free-account signing and 6-day re-installation of iPhone, iPad and Apple TV IPAs; host must remain available for refresh.
- **[tvsign](https://github.com/esalwey/tvsign)** — Self-hosted Apple TV (and supported iOS/iPadOS) IPA signer/renewal tool with **Windows tray app or Docker on Linux/NAS/Raspberry Pi**; uses free Apple Account and local network pairing, with periodic renewal. Requires an always-on host; isolate its web UI and Apple session.
- **[IPA Signer (self-hosted)](https://github.com/aoyn1xw/ipa-signer)** — Node.js/Docker web interface and API for re-signing IPAs with zsign and serving OTA links; **self-host it privately**, as uploaded certificates and app packages reach the server.

**Related:** AltStore Classic 2.3 introduced [Remote AltServer support](https://github.com/altstoreio/AltStore/releases); it is no longer accurate to describe every AltStore setup as requiring a continuously running desktop AltServer.

### Signing and IPA tooling

- **[altsign-cli](https://github.com/xhzq233/altsign-cli)** — macOS CLI for provisioning and re-signing an IPA or .app through a free Apple Account, with managed certificates and 2FA.
- **[IPAID](https://github.com/shplash/IPAID)** — On-device editor for IPA bundle identifiers and app metadata (not a standalone signing service).
- **[ipatool](https://github.com/majd/ipatool)** — Official cross-platform App Store IPA/PKG downloader; **v2.7.0 (9 Oct 2026)** succeeds the older SAP authentication-transition workarounds. Downloaded App Store IPAs may remain FairPlay-encrypted and are **not** automatically sideloadable or redistributable.
- **[ipatool-rs](https://github.com/Kosthi/ipatool-rs)** — Rust CLI/TUI for account-authorized App Store search, licensing and IPA downloads, with 2FA, download queue and resumable transfers. **Independent implementation**, published v0.1.8; signing, DRM removal and device installation are outside its scope.
- **[IPATool GUI](https://github.com/a23bc/ipatool-gui)** — Cross-platform Electron frontend for `ipatool`, with App Store search, multiple accounts, version selection and resumable downloads. **Does not sign/decrypt IPAs**; requires a legitimate Apple ID and a separate signing method if applicable. Releases include v0.2.0 (Oct 2026).
- **[ldid (Procursus)](https://github.com/ProcursusTeam/ldid)** — Mach-O signing/entitlements utility used in the iOS development and jailbreak ecosystem.
- **[node-applesign](https://github.com/nowsecure/node-applesign)** — Node.js CLI/module for re-signing IPA archives with appropriate signing identities and provisioning assets.
- **[Appium resigner](https://github.com/appium/resigner)** — Go library/CLI for inspecting and re-signing IPA/.app bundles on Windows/macOS/Linux for WebDriverAgent/test setups; upstream explicitly says **not for production signing**.
- **[zsign](https://github.com/zhlynn/zsign)** — Cross-platform IPA signing tool for developer workflows.
- **[cyan / pyzule-rw](https://github.com/asdfzxcvbn/pyzule-rw)** — IPA preparation CLI for authorized apps: edits metadata, injects tweaks/frameworks, and prepares output for signing; **not a standalone trusted-certificate signer**.

### Signing and authentication libraries

These are **developer libraries**, not standalone IPA installers. Apple authentication protocols can change without notice; successful signing also requires the correct developer identity and provisioning profile.

- **[AltSign](https://github.com/rileytestut/AltSign)** — AltStore developer's iOS framework for Apple developer accounts and app re-signing.
- **[AnisetteKit](https://github.com/mahee96/AnisetteKit)** — On-device Swift Anisette/ADI emulation library; upstream claims iOS, macOS, tvOS and visionOS support. Apple server compatibility can change.
- **[apple-crates](https://github.com/Dadoum/apple-crates)** — Rust workspace for Apple authentication, ADI/Anisette, GrandSlam APIs and related signing tooling; some components are unfinished. The maintainer has moved development to [Tangled](https://tangled.org/dadoum.zone/apple-crates). The GitHub repository is retained as a reference.
- **[CodeSignKit](https://github.com/mahee96/CodeSignKit)** — Swift Mach-O/app-bundle signer handling nested frameworks, entitlements and CMS signatures; review its stated AGPL obligations.
- **[GSACryptoKit](https://github.com/mahee96/GSACryptoKit)** — Swift SRP-6a and cryptographic helpers for Apple's GrandSlam Authentication workflow.
- **[SideSign](https://github.com/SideStore/SideSign)** — SideStore-team Swift library for IPA re-signing, developer certificates, provisioning profiles and Apple Developer APIs.

### IPA inspection and authorized research

These help inspect or extract app packages **you own or are authorized to research**. They do not grant permission to bypass DRM or redistribute applications.

- **[AppInspect](https://github.com/iCrazeiOS/AppInspect)** — Cross-platform, offline Electron IPA/DEB/Mach-O inspector: checks signatures, entitlements, linked frameworks, embedded strings and basic security findings. **Static analysis**, not a code signer or guarantee of app safety.
- **[frida-ios-dump](https://github.com/AloneMonkey/frida-ios-dump)** — Extracts decrypted IPA packages from a jailbroken device for authorized analysis; not a general sideloading installer.
- **[iOS IPA Extractor](https://github.com/iw00tr00t/ios-ipa-extractor)** — macOS script to enumerate USB-connected iPhone apps and **re-download acquired packages from Apple's CDN** via `ipatool`, not actually dump protected executables from the phone. Output is usually FairPlay-encrypted; **no jailbreak or decryption**.
- **[IPA Inspector](https://github.com/IPAFuse/ipa-inspector)** — Browser-only reader for an IPA's `Info.plist` (name, bundle ID, version, minimum iOS) and Mach-O header (FairPlay encryption, architectures) that reads just the ZIP directory and the head of each entry it needs, with no upload. **Static check only**: it does not validate signatures, entitlements or installability.
- **[IPA-Decrypt](https://github.com/Re13orn/IPA-Decrypt)** — App Store/TestFlight IPA downloader and FairPlay decryption tool for authorized research on macOS and iOS; output needs separate signing. **Saved Apple Account passwords are unencrypted; disable password saving and prefer a separate account.**
- **[ipa-extract-info](https://github.com/nowsecure/ipa-extract-info)** — Lightweight Node.js/browser library to read `Info.plist` from IPA archives.
- **[IpaDownloadTool](https://github.com/SmileZXLee/IpaDownloadTool)** — iOS utility for inspecting `itms-services` manifests and downloading IPA packages from **your own authorized OTA/test distribution pages**; downloading does not bypass signing requirements or authorize redistribution.
- **[Windows iOS IPA Extractor](https://github.com/MayoMusic/ios-ipa-extractor-win)** — Experimental PowerShell/Python companion that enumerates installed apps on a connected iPhone through `pymobiledevice3`, then downloads **account-authorized** App Store IPA packages using `ipatool` and reports FairPlay status. Windows 10/11, published v1.0.0; not binary decryption or arbitrary re-signing.


### TrollStore ecosystem

- **[TrollApps](https://github.com/TheResonanceTeam/TrollApps)** — Alternative app browser/catalog for TrollStore installations.
- **[TrollFools](https://github.com/Lessica/TrollFools)** — In-place tweak injection for apps on supported TrollStore-based setups.
- **[TrollInstallerX](https://github.com/alfiecg24/TrollInstallerX)** — TrollStore installer for documented iOS 14–16 firmware ranges.
- **[TrollRestore](https://github.com/JJTech0130/TrollRestore)** — Installation route for TrollStore on iOS 17.0.

See the **[main TrollStore project](https://github.com/opa334/TrollStore)** for firmware compatibility and installation guidance.

**Important:** TrollStore installation methods are **firmware-specific**. They do not turn newer iOS versions into generally supported targets.

### JIT and local networking

- **[StikDebug](https://github.com/StikDebug/StikDebug)** — On-device debugger and JIT enabler for iOS 17.4+, with **App Expiry** to inspect actual installed provisioning profiles and their expiry dates, plus profile import/removal. Useful for verifying renewal independently of an installer's cached countdown; requires compatible pairing and [Clash Mi loopback](https://github.com/StikDebug/StikDebug#how-to-enable-jit).
- **[StikJIT framework](https://github.com/StikDebug/StikJIT)** — XCFramework for developers integrating on-device JIT workflows; a library, **not** a replacement for the StikDebug end-user app.
- **[SideJITServer](https://github.com/nythepegasus/SideJITServer)** — Desktop-assisted JIT activation for compatible iOS devices.
- **[WireGuard](https://git.zx2c4.com/wireguard-apple)** — Native VPN client; the [App Store app](https://apps.apple.com/app/id1441195209) and [SideInstaller Loopback.conf](https://sideinstaller.net/loopback) provide the local transport for SideInstaller and siboot.
- **[Clash Mi](https://github.com/KaringX/clashmi)** — VPN client used by StikDebug with its [official loopback profile](https://github.com/StikDebug/StikDebug/blob/main/loopback.yaml). [App Store](https://apps.apple.com/app/id6744321968).
- **[LocalDevVPN](https://github.com/jkcoxson/LocalDevVPN)** — Legacy loopback VPN, **removed from the App Store in December 2026**. Existing installations and purchase-history re-downloads may still work; a new sideloaded build needs a paid developer account with the appropriate VPN entitlement.
- **[minimuxer](https://github.com/jkcoxson/minimuxer)** — On-device lockdown/usbmux-style connectivity library.
- **[em_proxy](https://github.com/jkcoxson/em_proxy)** — Supporting proxy component used by SideStore-style loopback workflows.

JIT capability is **not** implied by successful IPA installation; check the app, device, iOS release, and particular JIT method.

### Emulation and compatibility layers

Specialized runtimes for executing software from other platforms on iOS/iPadOS, including projects with sideloading or JIT workflows and closely related interpreter-based alternatives. These are not IPA installers or general app catalogs. Device, firmware, memory and game compatibility vary; use only software and game backups you are authorized to run.

#### Operating systems and application runtimes

- **[Henge](https://github.com/Leviidev/Henge)** — Experimental full-system macOS emulator with its own ARM64 JIT and virtual GPU; upstream requires iOS/iPadOS 17+ on A14/M1 or newer.
- **[Husk](https://github.com/Leviidev/Husk)** — Runs compatible Android APKs through an ARM64 translation layer or a QEMU-based Android guest on iOS 15.5+. [Official source](https://itslevii.dev/repo.json); JIT and app compatibility vary.
- **[iSH](https://github.com/ish-app/ish)** — Linux shell using user-mode x86 emulation and syscall translation. Also available in the App Store without JIT or sideloading; not a full-system Linux VM.
- **[maciOS](https://github.com/stossy11/maciOS)** — Experimental native compatibility layer for simple macOS GUI and CLI applications using Mach-O adaptation and replacement frameworks; requires JIT, and upstream activity is limited.
- **[UTM](https://github.com/utmapp/UTM)** — QEMU-based full-system emulator for Windows, Linux and other guest operating systems; the [iOS installation guide](https://docs.getutm.app/installation/ios/) distinguishes JIT-enabled UTM from the slower interpreter-based UTM SE.

#### PC gaming

- **[Amethyst](https://github.com/AngelAuraMC/Amethyst-iOS)** — Minecraft: Java Edition runtime/launcher for iOS and iPadOS with mod-loader support; requires JIT for usable performance.
- **[Iridium](https://github.com/intraducine/iridium)** — Windows-game library/runtime based on Madeira for iOS/iPadOS 18+; full development builds also integrate several console emulators. JIT is needed for Windows and many console games.
- **[Madeira](https://github.com/willfaust/Madeira)** — Runs x86-64 Windows PC games on iPhone/iPad using FEX-Emu, Wine and DXMT without jailbreak. Upstream requires iOS/iPadOS 26+ and an Apple Account, documents sideloading and [JIT setup](https://github.com/willfaust/Madeira/blob/main/docs/guides/09-jit-and-vpn.md); performance and game compatibility vary. Not a general Windows or IPA installer.
- **[Porthole](https://github.com/tylerkaska112/Porthole)** — Early Madeira-based Windows-game frontend for iOS/iPadOS 18+ with libraries and downloads for supported PC storefronts, plus JIT setup.

#### Console emulators

- **[AetherPS4](https://github.com/Leviidev/AetherPS4)** — Experimental PlayStation 4 emulator based on shadPS4 and FEXCore, with an iOS frontend and external JIT activation.
- **[ARMSX2](https://github.com/ARMSX2/ARMSX2)** — ARM-focused PlayStation 2 emulator with iOS 17+ support; JIT is needed for practical performance in most games. [Official iOS source](https://ios.armsx2.net/apps.json).
- **[DolphiniOS](https://github.com/OatmealDome/dolphin-ios)** — GameCube and Wii emulator derived from Dolphin, with [official sideloading instructions](https://dolphinios.oatmealdome.me/download) and JIT for practical performance.
- **[DukeX](https://github.com/MaftyManicEMU/DukeX)** — Experimental original Xbox emulator for iOS based on xemu with a native frontend and JIT support.
- **[MeloCafe](https://github.com/stossy11/MeloCafe)** — Wii U emulator for iOS/iPadOS based on Cemu, with sideloading and JIT setup. [Website](https://melo.cafe/).
- **[MeloNX](https://melonx.org/)** — Nintendo Switch emulator for iOS/iPadOS, with sideloading and JIT setup. Follow the official site for current releases and source code.
- **[RPCS3 iOS](https://github.com/XITRIX/RPCS3-iOS-Releases)** — Experimental independent iOS port of the PlayStation 3 emulator RPCS3, requiring JIT; upstream lists iOS 16+ and at least 4 GB RAM.
- **[Utsuro](https://github.com/Leviidev/Utsuro)** — Experimental Xbox One compatibility layer using FEXCore; iOS builds and JIT setup are documented, but upstream reports gameplay testing only on macOS, not a physical iPhone.
- **[XeniOS](https://github.com/xenios-jp/XeniOS)** — Experimental Xbox 360 emulator derived from Xenia Edge for Apple platforms; publishes iOS releases and a [game compatibility database](https://xenios.jp/compatibility).

### Device pairing and developer infrastructure

- **[DeveloperDiskImage](https://github.com/doronz88/DeveloperDiskImage)** — Developer Disk Image repository and Python access library used by `pymobiledevice3`, with legacy images for iOS below 17 and modern personalized/Cryptex developer-service assets. Not a signer or a substitute for device eligibility and pairing; Apple owns the mirrored images, distinct from the project’s own code.
- **[go-ios](https://github.com/danielpaulus/go-ios)** — Cross-platform Go CLI/library for pairing, deploying apps and testing/debugging devices; complements, rather than replaces, an Apple signing identity.
- **[iOS Developer Toolkit](https://github.com/hideouts-io/iOS-Developer-Toolkit)** — macOS graphical workbench for `pymobiledevice3`, modern Developer Disk Images, device logs, app inventory and **installation of already-eligible IPAs**; also includes backup/diagnostic tools, not Apple Account signing or a jailbreak.
- **[idevice](https://github.com/jkcoxson/idevice)** — Rust libraries for interacting with iOS services.
- **[idevice_pair](https://github.com/jkcoxson/idevice_pair)** — Desktop utility to generate/export pairing records for newer iOS connectivity workflows.
- **[ideviceinstaller](https://github.com/libimobiledevice/ideviceinstaller)** — Command-line management of installed iOS apps.
- **[isideload](https://github.com/nab138/isideload)** — Rust library for sideloading apps, used by iloader.
- **[Jitterbug / JitterbugPair](https://github.com/osy/Jitterbug)** — Older iOS debugger/JIT launcher and Windows/macOS/Linux utility to generate `.mobiledevicepairing` records over USB. Check firmware compatibility; older Lockdown records are not interchangeable with modern RemotePairing records.
- **[libplist](https://github.com/libimobiledevice/libplist)** — Parses and writes Apple binary/XML property lists used in IPA metadata and device tooling.
- **[libimobiledevice](https://github.com/libimobiledevice/libimobiledevice)** — Cross-platform iOS device communication protocol library.
- **[libusbmuxd](https://github.com/libimobiledevice/libusbmuxd)** — Client-side USB multiplexing transport used by desktop device-installation utilities.
- **[pymobiledevice3](https://github.com/doronz88/pymobiledevice3)** — Python CLI/library for device pairing, app/profile management, and developer-device services.
- **[usbmuxd](https://github.com/libimobiledevice/usbmuxd)** — Daemon that multiplexes USB connections between host tools and iOS devices.
- **[xtool](https://github.com/xtool-org/xtool)** — Cross-platform SwiftPM/Xcode-alternative developer CLI for building, signing and deploying apps from Linux, Windows/WSL and macOS; not a general IPA source manager.

### App sources and discovery

These are **source catalogs and developer tools**, not assurances that all third-party IPAs are safe or redistributable.

- **[AltDirect](https://github.com/StikDebug/altdirect)** — Redirects AltStore-compatible source URLs to compatible installers.
- **[AltGallery](https://github.com/bebound/AltGallery)** — Discovers AltStore sources and apps hosted by projects on GitHub.
- **[Fletch](https://github.com/Aknaru404/Fletch)** — Early iOS/iPadOS 17+ fork of Quiver Launcher that follows GitHub, GitLab and Codeberg releases and hands **unsigned IPA files** to an external signing app via the iOS share sheet; no native signing/installation. No official GitHub Releases at review time; builds distributed as Actions artifacts.
- **[iOS Hub](https://github.com/CaseyCZ/iOS-Hub)** — Community-maintained live source directory with availability checks, source builder, installer guidance and troubleshooting; **online means reachable, not safe**.
- **[appdb](https://appdb.to/)** — Proprietary app-discovery and installation platform; availability and certificate/signing requirements vary by workflow.
- **[AltSource Viewer](https://github.com/therealFoxster/altsource-viewer)** — Viewer for AltStore-format sources.
- **[awesome-altstore](https://github.com/victordedomenico/awesome-altstore)** — Separate curated collection focused on AltStore JSON sources.
- **[Awesome TestFlight Links](https://github.com/pluwen/awesome-testflight-link)** — Public beta invitation directory spanning iOS, iPadOS, macOS, tvOS and visionOS. **Apple's TestFlight is an official beta distribution channel, NOT IPA sideloading**; seats, invitation expiry and status labels can change.
- **[SideStore Community Source](https://github.com/SideStore/Community-Source)** — Official SideStore community/trusted source submission project.
- **[SideStore Official Source](https://github.com/SideStore/apps.json)** — Official AltSource feed for SideStore and related project releases; typically preconfigured in SideStore.
- **[SideStoreAndAltStore-Sources](https://github.com/luh-99/SideStoreAndAltStore-Sources)** — Community collection of source URLs for AltStore and SideStore.
- **[Sideload-Sources](https://github.com/KB01111/Sideload-Sources)** — Community source pointing to upstream GitHub Release assets; verify individual apps before installing.
- **[LBox](https://github.com/Lolendor/LBox)** — iOS 17.6+ on-device AltStore-style repository browser/downloader tightly integrated with **LiveContainer** folders: can unpack downloaded IPAs into the container and launch via its URL scheme. [v1.2](https://github.com/Lolendor/LBox/releases/tag/v1.2) has an IPA; **not an Apple Account signer** and cannot make incompatible guest apps run.
- **[ryP0](https://github.com/Sami-Wali/ryP0)** — iOS app catalog with release/update tracking, third-party JSON sources and handoff to LiveContainer/AltStore/SideStore; **not** a signer, and linked IPAs require independent provenance checks.
- **[ShrubLibrary](https://github.com/ShrubHub-iOS/ShrubLibrary)** — Web directory of iOS apps and AltStore-compatible repositories, with search and source import; **repository documents the website, not its source code**, and third-party IPA listings aren't vetted.

### Hosted developer beta distribution

These services distribute builds **you are authorized to publish**, not third-party certificates or a way to install arbitrary unsigned apps. Uploading an IPA moves the app binary and associated metadata to the provider's infrastructure.

- **[PGYER CLI](https://github.com/PGYER/pgyer-cli)** — Official Node.js 20+ command-line client for Pgyer developer distribution: uploads **already signed** IPA/APK/HAP, manages release versions, passwords/invites, CI and optional MCP actions. **Hosted commercial service, not self-hosted**; an API key/account is required, and iOS provisioning restrictions still apply.

### Self-hosted distribution and app sources

- **[App Distribution Server](https://github.com/significa/app-distribution-server)** — Docker service for distributing **already signed** iOS IPA/Android APK builds through an installation page and QR code; no Apple Account signing or provisioning. Change its documented default upload token before deployment.

- **[IPA Signer Telegram bot](https://github.com/lxdxrx/ipa-signer)** — Self-hosted Telegram bot for zsign-based IPA signing and OTA links. **High-sensitivity setup:** certificate archives/passwords may be sent via Telegram chat to the bot; lock down allowed user IDs, bot access, storage and keys.
- **[AltGen](https://github.com/bebound/AltGen)** — Python CLI/PyPI utility for producing or merging AltStore-compatible `apps.json` from **GitHub Release IPA assets** and TOML metadata; generates **source JSON**, not signatures or a hosting service.
- **[GithubStore](https://github.com/yazdipour/GithubStore)** — Docker-hosted AltStore/SideStore/LiveContainer feed generated from selected GitHub releases; optional configuration web UI has **no authentication** and should stay private.
- **[TeleStore](https://github.com/yazdipour/TeleStore)** — Self-hosted AltStore-compatible feed from Telegram channels; requires your Telegram API credentials/session and may expose unauthorized third-party IPAs. Use only channels and apps you have rights to distribute.


### Projects in development

- **[StikStore](https://stikstore.app/)** — Announced on-device app manager with planned Apple Account/certificate signing and JIT. **Not yet a generally released solution** at the time of review; distinguish roadmap features from working functionality.

### Apple TV and legacy devices

- **[atvloadly](https://github.com/bitxeno/atvloadly)** — Apple TV IPA sideloading and self-hosted workflows.
- **[atv-sideload](https://github.com/Lauch2/atv-sideload)** — Experimental Linux scripts to package tvOS apps and install them via a separately supplied `plumesign` binary. Upstream pairing scripts are incomplete; not a turnkey installer.
- **[TapOk IPA Tools](https://github.com/TapOk38/tapok-ipa-tools)** — Early beta toolkit for **Windows App Store IPA downloads** and installing eligible IPAs on iPhone via **Windows or Android USB host**. Distinguish this from signing: documentation does not establish universal unsigned-IPA installation or broad device compatibility.
- **[Legacy iOS Kit](https://github.com/LukeZGD/Legacy-iOS-Kit)** — Toolkit for older iOS devices with a [Linux sideloading guide](https://github.com/LukeZGD/Legacy-iOS-Kit/wiki/Sideloading-on-Linux). Best treated separately from modern signing methods.

## Region-specific marketplaces

**Apple-authorized alternative distribution is different from arbitrary IPA sideloading.** Eligibility depends on both region and OS version.

- **[AltStore PAL](https://altstore.io/)** — Apple's alternative-distribution framework-based marketplace for supported regions; distinct from AltStore Classic.
- **[Apple: About alternative app distribution](https://support.apple.com/en-ie/118110)** — Official user-facing regional and device eligibility rules.
- **[Apple: Alternative distribution by region](https://developer.apple.com/documentation/marketplacekit/participating-in-alternative-distribution-for-specific-regions)** — Official developer requirements.

## Documentation

- [AltStore official website and setup](https://altstore.io/)
- [AltStore developer documentation](https://developer.altstore.io/)
- [SideStore documentation](https://docs.sidestore.io/)
- [SideStore troubleshooting](https://docs.sidestore.io/docs/troubleshooting) and [error code reference](https://docs.sidestore.io/docs/troubleshooting/error-codes) — Maintainer documentation on pairing, VPN tunneling, signing errors and Anisette issues; check exact tool/iOS version before applying fixes.
- [AltStore Classic release notes](https://github.com/altstoreio/FAQ/blob/main/release-notes/altstore.md) — Version-specific sign-in fixes and remote refresh updates.
- [LiveContainer official installation guide](https://livecontainer.github.io/docs/installation) — Supported installers and the differences between standalone and combined SideStore builds.
- [Sideloadly official FAQ](https://sideloadly.io/faq.html) — Device setup, Windows USB drivers, Wi-Fi refresh, signing limits and Apple TV caveats.
- [SideStore JIT guide](https://docs.sidestore.io/docs/advanced/jit)
- [iOS Hub sideloading comparison](https://caseycz.github.io/iOS-Hub/guide.html) — Community-maintained overview; double-check claims against upstream.
- [Apple Developer: Code signing](https://developer.apple.com/support/code-signing/)
- [OWASP MASTG: Installing iOS apps](https://mas.owasp.org/MASTG/techniques/ios/MASTG-TECH-0056/) — Technical explanation of IPA signing, `installd` and device installation; security-testing information, not a source of pre-signed apps.
- [Compatibility and caveats in this repository](COMPATIBILITY.md)
- [SideStore: reported October 2026 Apple ID login errors](https://github.com/SideStore/SideStore/issues/1647) — Follow maintainer updates rather than copying outdated Anisette identity strings from old guides.
- [SideStore: community authentication troubleshooting](https://github.com/orgs/SideStore/discussions/1666) — Discussion of temporary `-80045` / HTTP 503 / 2FA problems; solutions vary by build.

## Research notes and scope

The [research notes](RESEARCH_NOTES.md) explain which entries from [awesome-iOS-security-tools](https://github.com/0xdad0/awesome-iOS-security-tools) were relevant, which broader security tools were intentionally not copied, and the additional sources reviewed in October 2026. A newer commit, a GitHub star count, and inclusion in this list **are not independent functionality or security verification**.

## Communities and support

These are independent discussion and support venues, **not verified download sources**. For installation binaries and credentials, follow the original project's documentation rather than unsolicited messages, mirrors, or certificates shared in a chat.

- **[r/AltStore](https://www.reddit.com/r/AltStore/)** — AltStore Classic/PAL, AltServer, installation and provisioning troubleshooting; compare community advice against [official AltStore documentation](https://faq.altstore.io/).
- **[r/jailbreak](https://www.reddit.com/r/jailbreak/)** — Adjacent jailbreak/firmware and TrollStore discussions; **not** a substitute for normal sideloading support and not every jailbreak applies to every OS version.
- **[r/LegacyJailbreak](https://www.reddit.com/r/LegacyJailbreak/)** — Older iPhones/iPads, firmware-specific sideloading limitations and legacy installation tools.
- **[MacRumors iOS Jailbreaks forum](https://forums.macrumors.com/forums/ios-jailbreaks.105/)** — Long-running forum for legacy jailbreak/restore and device-specific experiences; not an authoritative source for current IPA signing methods.
- **[The Apple Wiki](https://theapplewiki.com/wiki/Main_Page)** — Community-maintained technical reference on historical iOS internals, code signing and jailbreak components; older instructions must **not** be applied to modern firmware.
- **[r/Sideloadly](https://www.reddit.com/r/Sideloadly/)** — Sideloadly-specific setup, daemon, Wi-Fi and signing issues; linked by the project's [official FAQ](https://sideloadly.io/faq.html).
- **[r/SideStore](https://www.reddit.com/r/SideStore/)** — Community reports on SideStore login, pairing and background renewal; check claims against maintainer releases.
- **[r/Trollstore](https://www.reddit.com/r/Trollstore/)** — TrollStore and jailbreak-dependent TrollStore Lite discussions; not all methods support the same firmware.
- **[r/visionosdev](https://www.reddit.com/r/visionosdev/)** — Specialized visionOS/Apple Vision Pro development community, useful for platform entitlements and deployment; on-device JIT claims require extra scrutiny.
- **[r/jailbreakdevelopers](https://www.reddit.com/r/jailbreakdevelopers/)** — Developer-centric iOS tweak, signing, entitlements and jailbreak-extension troubleshooting; adjacent to standard sideloading.
- **[r/iosdev](https://www.reddit.com/r/iosdev/)** — Apple Developer provisioning profiles, certificates, Xcode signing and IPA distribution; mostly legitimate app development, not a download site.
- **[r/EmulationOniOS](https://www.reddit.com/r/EmulationOniOS/)** — Specialized device-by-device discussions of SideStore, StikDebug, emulator JIT and pairing errors. Anecdotal success on one chip/firmware does **not** establish all-iOS compatibility.
- **[r/sideloaded](https://www.reddit.com/r/sideloaded/)** — Large subreddit dedicated to non-jailbreak sideloading tools, setup, troubleshooting and release discussions. [Community Discord](https://discord.gg/pUHBuxYzSG) is advertised by the subreddit; its invite may change.
- **[r/sideloading](https://www.reddit.com/r/sideloading/)** — Separate sideloading subreddit; October 2026 threads discuss changing Apple Account error codes and pairing problems. Treat member-supplied client-header/Anisette fixes as **firmware-specific anecdotes**, not stable authentication advice.
- **[Apple TV sideloading discussion (Oct 2026)](https://www.reddit.com/r/sideloaded/comments/1x1s4js/apple_tv_sideloading_scene_in_2026/)** — Current community reports about tvOS app compatibility, free vs paid signing and renewals; **anecdotal**, not device-by-device validation.
- **[SideStore Discord](https://discord.gg/sidestore)** — Official community support linked from the [verified SideStore organization](https://github.com/SideStore). Also see [SideStore Discussions](https://github.com/orgs/SideStore/discussions) for feature reports and reproducible issues.
- **[LiveContainer Discussions](https://github.com/LiveContainer/LiveContainer/discussions)** — First-party technical forum for guest app compatibility, folder access, JIT, multitasking and LiveContainer+SideStore; consult [upstream issues](https://github.com/LiveContainer/LiveContainer/issues) for reproducible regressions. **Unofficial third-party LiveContainer builds can read guest-app data**, as upstream warns.
- **[Apple Developer Forums: Code Signing](https://developer.apple.com/forums/topics/code-signing-topic/code-signing-topic-general)** — Primary-source discussion for signing identities, entitlements and provisioning-profile problems; not support for unauthorized signing services.
- **[iOS Guide](https://ios.cfw.guide/installing-trollstore/)** — Firmware-specific TrollStore installation instructions and links to the wider iOS jailbreak community; firmware-specific guidance is essential.
- **[GitHub sideloading topic](https://github.com/topics/sideloading)** and **[SideStore topic](https://github.com/topics/sidestore)** — Discover upstream repositories; tags and recent commits do not independently establish security or working compatibility.

## Safety and limitations

- **Apple Account:** free development signing usually means **7-day provisioning**, plus App ID/active-app limits. Auto-refresh reduces manual work; it does not remove Apple's limits. Paid certificates have different rules and can still be revoked.
- **Credentials:** use official tools and inspect how they handle passwords, 2FA, pairing records, and .p12 certificates. A pairing record and a signing identity are sensitive secrets. **A website that forwards your .p12 and its password to a third-party API crosses a major trust boundary.**
- **AltKeeper:** its unattended-renewal mode documents a saved Apple Account password in clear text with restricted file permissions. Do not expose its storage, logs, web UI, or AltServer endpoint to the public internet without carefully reviewing the threat model.
- **Certificates:** never upload a private .p12, password, or provisioning file to a web signer without independently assessing the operator. Publicly shared enterprise certificates, DNS blocking tricks, and third-party pre-signed IPAs can be unreliable or unsafe. They are not presented as equivalent to your own signing identity.
- **Compatibility:** iOS 17, 18, 26, and 27 have meaningfully different pairing, JIT, and signing paths. Do not generalize a result across firmware versions. October 2026 Apple-authentication changes have also broken some Anisette/client identity combinations; see [the current troubleshooting notes](COMPATIBILITY.md#october-2026-apple-id--anisette-disruptions).
- **Legality and trust:** only install software you are authorized to use, and prefer releases and source code from the original maintainer. A source directory's `online` status only establishes that its feed could be reached, not that the distributed IPA is authentic, legal or safe.

## License

This list's original compilation and descriptions are dedicated to the public domain under [CC0 1.0](LICENSE). Linked projects retain **their own** licenses and copyrights.

## Contributing

Add a genuinely relevant project, correct an outdated compatibility note, or report a broken link via an [issue](https://github.com/lgg/awesome-ios-sideloading/issues) or [pull request](https://github.com/lgg/awesome-ios-sideloading/pulls). See [CONTRIBUTING.md](CONTRIBUTING.md) for inclusion criteria, evidence requirements, and the preferred entry format.

This list is maintained independently and is **not affiliated with Apple, AltStore, SideStore, or other listed projects**.
