#!/usr/bin/env python3
"""Entry for make.fun bounty 'Cerita Pendek Terbaik untuk Animasi AI'.

Writes one original short story in Bahasa Indonesia to /output/entry.txt.

The story is about a child who remembers colour in a greying city —
a small tale built to be seen: draining colours, chalk drawings,
and one yellow sun painted on a ceiling that sets the whole town free.
"""

import os

STORY = (
    "Di kota Pelangi, warna mulai menghilang. Pertama merah jambu dari pipi anak-anak, "
    "lalu biru laut, lalu hijau daun. Orang-orang berjalan seperti foto lama: abu-abu dan diam.\n\n"
    "Hanya Nara, tujuh tahun, yang masih ingat warna. Setiap malam ia bermimpi tentang kuning "
    "matahari, dan setiap pagi ia melukis mimpi itu di dinding rumahnya dengan kapur bekas.\n\n"
    "Suatu hari, walikota datang membawa ember cat abu-abu. \"Berhenti,\" katanya. "
    "\"Warna hanya membuat orang sedih.\"\n\n"
    "Nara menatapnya, lalu mengangkat kuasnya dan melukis satu matahari kuning besar di "
    "langit-langit balai kota. Tiba-tiba dinding-dinding kota bergetar. Dari retakan cat "
    "abu-abu, warna-warna lama menyembur keluar seperti air mancur — merah, biru, hijau — "
    "dan mengalir ke jalan-jalan.\n\n"
    "Orang-orang keluar dari rumah, menengadah, menangis, lalu tertawa. Kota Pelangi kembali "
    "berwarna, dan Nara tersenyum: ternyata warna tidak pernah hilang, hanya menunggu "
    "seseorang yang berani mengingatnya."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
