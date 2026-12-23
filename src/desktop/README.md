# CompSci desktop

Windows and Mac versions of CompSci, built by GitHub Actions (`.github/workflows/desktop.yml`) every time the site
changes. Downloads: the **compsci-desktop** release on GitHub.

- Windows: `CompSci-Setup.exe` installs it with a Start menu and desktop shortcut. `CompSci-Portable.exe` runs without installing.
- Mac: `CompSci-Mac.dmg`, drag it to Applications. It isn't signed by Apple, so the first time, right-click it and choose **Open**.

The app loads the site from https://snfishy.github.io/compsci/ each time it starts, so it's always the latest version
without reinstalling. Every file it loads is kept on disk, so it still works offline (and on a first launch with no
internet it uses the copy of the site bundled inside it). Progress stays in the app; use cloud sync to share it with the website.

To run it locally: copy the built site (the repo root, without `src/`) to `./app`, then `npm install` and `npm start`.
