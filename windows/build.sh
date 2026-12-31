#!/bin/bash
# Run in an MSYS2 UCRT64 shell. Makes dist/pst-mbox-viewer-windows-x64.zip: the viewer, Python from python.org, and
# readpst built from its source with readpst.patch. Also dist/readpst-windows-sources.zip, which its licence (GPL) asks for.
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
libpst=cc600ee98c4ed23b8ab0bc2cf6b6c6e9cb587e89
python=3.14.11
python_sha256=52b9775fe08eb7344068fb2ea161482cd78fdccbbe921603271cd60aaaec5964
app=$root/build/pst-mbox-viewer
rm -rf build dist
mkdir -p "$app/readpst" "$app/licences" build/sources dist

git clone -q https://github.com/pst-format/libpst build/libpst
cd build/libpst
git checkout -q "$libpst"
git archive --prefix=libpst/ -o "$root/build/sources/libpst-$libpst.tar.gz" HEAD
git apply "$root/windows/readpst.patch"
autoreconf -fi
cp "$root/windows/readpst.manifest" .
echo '1 24 "readpst.manifest"' | windres -O coff -o manifest.o
# As in MSYS2's own recipe: the code guards its Unix-only parts by this header.
ac_cv_header_semaphore_h=no ./configure --disable-shared --disable-python --disable-dii CXXFLAGS="-O2 -std=c++0x"
make -C src -j4 libpst.la
make -C src readpst.exe LIBS="$(sed -n 's/^LIBS = //p' src/Makefile) $PWD/manifest.o"
cp COPYING "$app/licences/libpst.txt"
exe=$(find src -name readpst.exe -size +100k | head -1)
strip -o "$app/readpst/readpst.exe" "$exe"

cd "$root"
ldd "$app/readpst/readpst.exe" | awk '$3 ~ /^\/ucrt64\// {print $3}' | sort -u > build/dlls
while read -r dll; do
  cp "$dll" "$app/readpst/"
  package=$(pacman -Qqo "$dll")
  [ -d "/ucrt64/share/licenses/${package#mingw-w64-ucrt-x86_64-}" ] && cp -r "/ucrt64/share/licenses/${package#mingw-w64-ucrt-x86_64-}" "$app/licences/"
  sed -n '/^%BASE%$/{n;p}; /^%VERSION%$/{n;p}' /var/lib/pacman/local/"$package"-[0-9]*/desc | paste -sd' '
done < build/dlls | sort -u > build/packages
while read -r a b; do
  case $a in mingw-w64-*) base=$a version=$b ;; *) base=$b version=$a ;; esac
  # The compiler's own libraries may be passed on without their source.
  case $base in mingw-w64-gcc | mingw-w64-winpthreads* | mingw-w64-crt*) continue ;; esac
  curl -fsSL --retry 3 -o "build/sources/$base-$version.src.tar.zst" "https://repo.msys2.org/mingw/sources/$base-$version.src.tar.zst"
done < build/packages
cp windows/build.sh windows/readpst.patch windows/readpst.manifest build/sources/

curl -fsSL --retry 3 -o build/python.zip "https://www.python.org/ftp/python/$python/python-$python-embed-amd64.zip"
echo "$python_sha256  build/python.zip" | sha256sum -c -
unzip -q build/python.zip -d "$app/python"
cp bin/pst-mbox-viewer "$app/pst-mbox-viewer.py"
cp "windows/Search a mail file.cmd" "$app/"
gcc -O2 -s -municode -static -o "$app/pst-mbox-viewer.exe" windows/launcher.c
cp LICENSE "$app/licences/pst-mbox-viewer.txt"
unix2dos -q -n windows/README.txt "$app/README.txt"
(cd build && zip -qr ../dist/pst-mbox-viewer-windows-x64.zip pst-mbox-viewer && cd sources && zip -qr ../../dist/readpst-windows-sources.zip .)
ls -l dist "$app" "$app/readpst"
