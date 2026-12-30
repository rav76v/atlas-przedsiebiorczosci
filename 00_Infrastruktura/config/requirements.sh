#!/usr/bin/env bash
# Tworzymy propozycję pliku z wersjami, nie zmieniając środowiska użytego w badaniu.
set -euo pipefail
cd "$(dirname "$0")/../.."
case "${UPGRADE:-0}" in
    0) opcja="" ;;
    1) opcja="--upgrade" ;;
    *) echo "Użyj UPGRADE=0 lub UPGRADE=1." >&2; exit 2 ;;
esac
obraz=$(awk '/^FROM / {print $2; exit}' 00_Infrastruktura/Dockerfile)
mkdir -p 00_Infrastruktura/work
katalog=$(mktemp -d 00_Infrastruktura/work/zaleznosci.XXXXXXXX)
wynik="$katalog/requirements.txt"

# Przekazujemy tylko dwie listy. Kontener nie może zapisywać do repozytorium.
tar -cf - 00_Infrastruktura/config/requirements.in requirements.txt |
    docker run --rm -i --read-only --tmpfs /tmp:rw,exec,size=512m,mode=1777 \
        --user 1000:1000 -e HOME=/tmp -w / "$obraz" sh -ec '
            tar -xf - -C /tmp --no-same-owner
            cp /tmp/00_Infrastruktura/config/requirements.in /tmp/requirements.in
            python -m pip install --quiet --disable-pip-version-check --no-cache-dir \
                --target /tmp/narzedzia --only-binary=:all: --no-deps uv==0.9.28
            /tmp/narzedzia/bin/uv pip compile --no-header --generate-hashes \
                --universal --python-version 3.13 ${1:+"$1"} tmp/requirements.in \
                --output-file tmp/requirements.txt --quiet
            cat /tmp/requirements.txt
        ' sh "$opcja" >"$katalog/kandydat.tmp"
test -s "$katalog/kandydat.tmp"
mv "$katalog/kandydat.tmp" "$wynik"
echo "Nowa propozycja w $wynik"
if cmp -s requirements.txt "$wynik"; then
    echo "Identyczne wersje, sumy i komentarze."
else
    echo "Sprawdź różnice poleceniem diff -u requirements.txt $wynik"
fi
