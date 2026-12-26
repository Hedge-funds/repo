#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C
dpkg-scanpackages -m debs /dev/null >Packages
gzip -9nc Packages >Packages.gz
bzip2 -9c Packages >Packages.bz2
apt-ftparchive -o APT::FTPArchive::Release::Origin=FA8FKWV -o APT::FTPArchive::Release::Label=FA8FKWV -o APT::FTPArchive::Release::Suite=stable -o APT::FTPArchive::Release::Codename=ios -o APT::FTPArchive::Release::Architectures=iphoneos-arm -o APT::FTPArchive::Release::Components=main -o APT::FTPArchive::Release::Description="FA8FKWV packages for iOS 9" release . >.new-release
mv .new-release Release
