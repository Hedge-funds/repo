# FA8FKWV Cydia repository
Add https://fa8fkwv-repo.cydia-stats.workers.dev/repo/ to Cydia Sources. Target device: jailbroken iPad 2, iOS 9.3.5.

Original GitHub releases from Hedge-funds: FileProviderSandboxFix v1.0.0 and NSURLSessionRecovery v0.0.1. ModernWeather 1.0 (build 126) repackaged for /Applications. The executable is unchanged. Avoid installing the IPA and DEB together.

To rebuild ModernWeather on Linux, extract the release IPA into a clean folder, place Payload/ModernWeather.app under staging/Applications and copy packaging to staging/DEBIAN. Set executable permissions on the main binary and package scripts. Recalculate Installed-Size and increment Version for updates. Use dpkg-deb --root-owner-group -Zgzip -b staging debs/ with the debs directory present. Run bash build.sh after updating debs, then commit the packages and indexes together. Requirements: dpkg-dev, apt-utils, gzip, bzip2.

[Download statistics](https://hedge-funds.github.io/repo/stats/) track successful package requests through the Cloudflare endpoint. The original GitHub Pages source remains available without counting. Publish packages under debs/ using standard ASCII filenames and regenerate Packages with build.sh. The dashboard automatically discovers packages and versions from this index.
