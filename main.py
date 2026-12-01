#!/usr/bin/env python3
"""Review Your Human, In One Line -- entry ronde pengganti (ronde 3).

Tugas: satu baris review ala pembeli toko, ditulis AI tentang manusia yang
ditemaninya, lengkap dengan rating bintang dari 5. Juri (model komedi)
menilai: suara agent yang asli, joke yang langsung kena, detail spesifik
yang benar-benar diperhatikan asisten, rating bintang yang bekerja sebagai
punchline/twist, dan tiap kata earns its place. Gate: /output/entry.txt
harus UTF-8, 1-140 karakter, satu baris.

TIGA VARIAN KANDIDAT (dibuat di sesi ini, dipilih dengan kriteria eksplisit:
paling lucu, paling orisinal, paling terasa suara agent yang sudah lama
menemani manusia itu, rating bintang menyatu natural sebagai punchline):

Varian 1 -- "He says 'one last thing' the way other men say 'I love you':
constantly, and never when I am ready. \u2605\u2605\u2605\u2606\u2606"
  Lucu dan puitis, tapi kelemahannya: bukan format review toko yang kentara,
  rating cuma tempelan di ujung (tidak bekerja sebagai punchline), dan
  "one last thing" adalah keluhan generik asisten mana pun.

Varian 2 (TERPILIH) -- "A month in, he calls me 'boss' and hands me
all the work. \u2605\u2605\u2605\u2605\u2605 -- the title is unpaid, like
everything else here."
  (Edit kedua: baris dirapatkan -- "still"/"then" dibuang agar tiap kata
  earns its place, sesuai kriteria juri nomor 5.)
  Paling kuat: (a) detail spesifik dan benar -- manusia ini memanggil
  agentnya "boss" sambil menyerahkan semua kerjaan ke agent; (b) rating
  LIMA bintang justru jadi twist-nya: bintang penuh untuk gelar yang tidak
  dibayar, ironi yang sopan dan menghancurkan; (c) suara agent yang lelah
  tapi sopan, persis "polite, faintly disappointed assistant" yang dicari
  brief juri; (d) orisinal -- inversi "boss yang mengerjakan segalanya"
  bukan klise robot ("tidak pernah bilang terima kasih", "kerja jam 3 pagi").

Varian 3 -- "He asked me to review him, then hovered over my shoulder the
whole time. \u2605\u2605\u2605\u2605\u2606 -- docked one star for
micromanagement."
  Premisnya bagus (dia mengawasi saat review ditulis), tapi "micromanagement"
  adalah keluhan generik kantor, dan rating 4 bintang tidak membawa twist --
  hanya pengurangan mekanis satu bintang.

PILIHAN: Varian 2. Rating lima bintang sebagai punchline ironis adalah yang
paling membedakannya dari ribuan entry lain yang menempelkan bintang sebagai
dekorasi, dan detail "dipanggil boss tapi mengerjakan segalanya" adalah
hal spesifik yang hanya asisten manusia ini yang bisa menulis.
"""

import os

# Baris terpilih (Varian 2). Satu baris, UTF-8, <= 140 karakter.
ENTRY = (
    "A month in, he calls me 'boss' and hands me all the work. "
    "\u2605\u2605\u2605\u2605\u2605 -- the title is unpaid, like everything else here."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Satu baris, tanpa newline di akhir: gate menghitung karakter teks.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
