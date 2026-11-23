"""Build the S5 deck: Project Work, Checks, Final Charts, GitHub and Reflection.

Theory slides that the teacher talks over: a title, one visual anchor, and at most one short line.
Most of this session is project work; the slides frame it and the speaker notes carry the explanation.
"""
from pathlib import Path

import deckkit as k
from deckkit import (M, NAVY, ORANGE, ORANGE_TEXT, SAND, MUTED, CODE_INK, WHITE, cols,
                     centred, muted)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "sessions" / "s05_project_work_charts_github" / "deck.pptx"


def cover(d):
    k.cover_for(d, "checked numbers, final chart, GitHub, your slides",
                "Halo, selamat datang di sesi lima. Empat titik sudah lewat, tinggal dua. Hari ini kita mulai dengan "
                "case hunt dua menit, lalu kamu mengerjakan proyekmu, memeriksa angka dengan dua cara, merapikan grafik "
                "akhir, menulis tiga kalimat temuan, dan mengunggahnya ke GitHub. Siap?")


def goals(d):
    s, y = k.slide(d, "Today",
                   "Ini empat bagian hari ini. Satu, case hunt dua menit. Dua, kerja proyek dan cek angka dua cara. "
                   "Tiga, grafik akhir dan temuan dalam tiga kalimat. Empat, unggah proyek ke GitHub dengan README, "
                   "mulai slide presentasi, dan refleksi.", seconds=30)
    items = [("Case hunt", "2 minutes"), ("Project work", "check two ways"),
             ("Three sentences", "answer first"), ("GitHub, slides", "public repo, 5 slides")]
    xs, w = cols(4)
    for i, (head, sub) in enumerate(items):
        d.rect(s, xs[i], 2.0, w, 2.6, SAND, name=f"g{i}")
        k.stop(d, s, xs[i] + w / 2 - 0.35, 2.3, 0.7, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=22)
        k.label(d, s, xs[i], 3.2, w, 0.5, head, size=22, bold=True, name=f"gh{i}")
        k.label(d, s, xs[i] + 0.1, 3.75, w - 0.2, 0.4, sub, size=16, color=MUTED, name=f"gs{i}")


def case_hunt(d):
    s, y = k.slide(d, "Case hunt: two minutes",
                   "Presentasikan kasusmu dalam dua menit: masalahnya, data apa yang akan menunjukkannya, dan satu "
                   "kaitan dengan data kita. Tidak ada jawaban benar atau salah. Ini latihan melihat masalah nyata lewat "
                   "data, persis yang dilakukan analis setiap hari.", seconds=40)
    items = [("The case", "what is the problem?"), ("The data", "what would show it?"),
             ("The link", "how does it connect to our data?")]
    x0 = centred(3.4 * 3 + 0.9 * 2)
    for i, (head, sub) in enumerate(items):
        x = x0 + i * 4.3
        k.tile(d, s, x, 2.0, 3.4, 2.0, head, sub, head_size=24, name=f"c{i}", fill=NAVY if i == 2 else SAND,
               head_color=WHITE if i == 2 else NAVY, sub_color="C9D3DE" if i == 2 else MUTED)
        if i < 2:
            k.arrow(d, s, x + 3.5, 2.85, 0.7, 0.32, fill=ORANGE)
    muted(d, s, 4.6, "No right or wrong answer.")


def loop(d):
    s, y = k.slide(d, "The analyst's loop",
                   "Setiap analisis berjalan dalam putaran yang sama. Mulai dari pertanyaan satu kalimat. Tentukan kolom "
                   "yang dibutuhkan. Jalankan satu langkah, lalu cek hasilnya sebelum lanjut. Baru buat grafik. Kalau "
                   "hasil cek aneh, kembali satu langkah. Di langkah mana kamu sekarang?", seconds=60)
    steps = ["Question", "Columns", "One step", "Check", "Chart"]
    n = len(steps)
    import math
    cx, cy, r = 6.665, 3.6, 1.75
    for i, t in enumerate(steps):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y2 = cx + r * 1.6 * math.cos(a), cy + r * math.sin(a)
        hot = t == "Check"
        k.chip(d, s, x - 1.1, y2 - 0.35, 2.2, 0.7, t, ORANGE if hot else NAVY, WHITE, size=19, bold=True,
               name=f"s{i}")
    k.label(d, s, cx - 1.5, cy - 0.3, 3.0, 0.6, "repeat", size=20, bold=True, color=MUTED, name="mid")


def shape_check(d):
    s, y = k.slide(d, "Print the shape after every filter",
                   "Kebiasaan detektif nomor satu: setelah setiap filter, tampilkan shape atau jumlah baris. Kalau "
                   "angkanya tiba-tiba nol, atau tidak berubah, ada yang salah. Lebih baik ketahuan sekarang daripada "
                   "saat presentasi. Berapa baris yang kamu harapkan setelah filter Netherlands?", seconds=55)
    k.code_card(d, s, centred(11.4), 1.85, 11.4,
                ['netherlands_sales = sales_clean[sales_clean["country"] == "Netherlands"]',
                 "print(netherlands_sales.shape)"], size=15)
    items = [("0 rows", "the filter is wrong"), ("No change", "the filter did nothing"),
             ("A sensible number", "keep going")]
    xs, w = cols(3, gap=0.3, w=10.0, x=centred(10.0))
    for i, (head, sub) in enumerate(items):
        k.tile(d, s, xs[i], 3.5, w, 1.5, head, sub, head_size=22, name=f"t{i}",
               fill=WHITE if i == 2 else SAND, line=ORANGE if i == 2 else None)


def second_way(d):
    s, y = k.slide(d, "Check one number a second way",
                   "Sebelum membuat grafik, periksa satu angka dengan cara kedua. Misalnya revenue Belanda: sekali dengan "
                   "groupby, sekali dengan filter lalu sum, atau dengan SQL. Kalau dua cara memberi angka yang sama, "
                   "angkamu bisa dipercaya. Tuliskan caranya di notebook.", seconds=55)
    x0 = centred(3.6 * 3 + 0.4 * 2)
    ways = [("groupby", '...groupby("country")'), ("filter + sum", 'df[mask]["revenue"].sum()'),
            ("SQL", "WHERE country = ...")]
    for i, (head, code) in enumerate(ways):
        x = x0 + i * 4.0
        d.rect(s, x, 1.9, 3.6, 1.7, SAND, name=f"w{i}")
        k.label(d, s, x, 2.05, 3.6, 0.5, head, size=22, bold=True)
        k.label(d, s, x + 0.15, 2.7, 3.3, 0.5, code, size=14, mono=True, color=MUTED)
    k.chip(d, s, centred(4.4), 4.1, 4.4, 0.9, "58,182.55 = 58,182.55", ORANGE, WHITE, size=22, bold=True,
           name="same")
    muted(d, s, 5.35, "Same number two ways: you can trust it.")


def traps(d):
    s, y = k.slide(d, "Four traps to watch",
                   "Empat jebakan yang sering muncul di proyek. Hasil filter tidak disimpan ke nama. Merge yang membuat "
                   "tabel tumbuh. Tanggal yang masih teks setelah membaca CSV. Dan lupa bahwa Inggris 85 persen revenue. "
                   "Semuanya sudah kita temui; sekarang kamu tahu cara mengeceknya.", seconds=60)
    items = [("Filter not saved", "assign it to a name"), ("Merge grows", "count rows before and after"),
             ("Dates as text", "pd.to_datetime again"), ("UK is 85%", "say so in the title")]
    xs, w = cols(2, gap=0.3, w=10.0, x=centred(10.0))
    for i, (head, sub) in enumerate(items):
        x, ty = xs[i % 2], 1.8 + (i // 2) * 1.85
        d.rect(s, x, ty, w, 1.6, SAND, name=f"t{i}")
        k.stop(d, s, x + 0.3, ty + 0.45, 0.7, str(i + 1), ORANGE, WHITE, size=20)
        k.label(d, s, x + 1.25, ty + 0.3, w - 1.4, 0.5, head, size=22, bold=True, align="left", name=f"h{i}")
        k.label(d, s, x + 1.25, ty + 0.85, w - 1.4, 0.45, sub, size=17, color=MUTED, align="left", name=f"s{i}")


def hints(d):
    s, y = k.slide(d, "How I will help today",
                   "Hari ini saya membantu dengan tangga petunjuk, selalu dengan sepuluh detik diam dulu. Pertama saya "
                   "bertanya apa yang kamu harapkan dari baris itu. Lalu saya menunjuk barisnya. Lalu petunjuk konsep. "
                   "Lalu pola, bukan jawaban. Terakhir kita kerjakan bersama, lalu kamu coba yang mirip sendiri.",
                   seconds=55)
    steps = [("What do you expect?", 1), ("Point at the line", 2), ("A concept hint", 3), ("The pattern", 4),
             ("Together, then alone", 5)]
    n = len(steps)
    w, gap = 2.2, 0.15
    x0 = centred(n * w + (n - 1) * gap)
    for i, (t, _) in enumerate(steps):
        h = 1.2 + 0.45 * i
        x = x0 + i * (w + gap)
        d.rect(s, x, 5.2 - h, w, h, ORANGE if i == 0 else NAVY, name=f"h{i}")
        k.label(d, s, x + 0.1, 5.2 - h + 0.15, w - 0.2, 0.9, t, size=16, bold=True, color=WHITE, anchor="top",
                name=f"t{i}")
    muted(d, s, 5.55, "Ten seconds of silence before each step.")


def checklist(d):
    s, y = k.slide(d, "Final chart checklist",
                   "Sebelum grafik masuk ke slide, cek lima hal. Judul menyatakan temuan. Kedua sumbu punya label dan "
                   "satuan. Satu pesan per grafik. Label panjang terbaca. Dan kamu bisa mengucapkan angka utamanya "
                   "dengan sederhana. Grafikmu sudah lolos berapa?", seconds=50)
    items = ["The title says the finding", "Both axes: label and unit", "One message per chart",
             "Long labels are readable", "The main number, said simply"]
    x0 = centred(9.0)
    for i, t in enumerate(items):
        ry = 1.8 + i * 0.82
        k.stop(d, s, x0, ry, 0.6, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=18)
        k.chip(d, s, x0 + 0.85, ry, 8.15, 0.6, t, SAND, NAVY, size=19, name=f"t{i}")
    muted(d, s, 6.0, "Five checks before a chart goes on a slide.")


def before_after(d):
    s, y = k.slide(d, "Before and after",
                   "Ini perbedaan grafik draf dan grafik akhir. Kiri: judul kosong, sumbu tanpa label, angka panjang. "
                   "Kanan: judul menyatakan temuan, sumbu berlabel dengan pounds, dan satu angka yang mudah diucapkan. "
                   "Grafik yang sama, tapi manajer langsung paham.", seconds=50)
    xs, w = cols(2, gap=0.5, w=11.0, x=centred(11.0))
    left = ["title: (none)", "x axis: (none)", "1876534.04"]
    right = ["About 1 in 5 products bring 80% of revenue", "Revenue (pounds)", "about 1.9 million pounds"]
    k.label(d, s, xs[0], 1.75, w, 0.4, "draft", size=20, bold=True, color=MUTED)
    k.label(d, s, xs[1], 1.75, w, 0.4, "final", size=20, bold=True, color=ORANGE_TEXT)
    for i, (a, b) in enumerate(zip(left, right, strict=False)):
        ry = 2.3 + i * 1.0
        k.chip(d, s, xs[0], ry, w, 0.8, a, SAND, MUTED, size=17, mono=i == 2, name=f"l{i}")
        k.chip(d, s, xs[1], ry, w, 0.8, b, WHITE, NAVY, size=17, bold=i == 0, line=ORANGE, name=f"r{i}")


def three_sentences(d):
    s, y = k.slide(d, "Your finding in three sentences",
                   "Temuan proyekmu dalam tiga kalimat. Pertama jawaban: apa yang kamu temukan. Kedua bukti: angka mana "
                   "yang menunjukkannya. Ketiga rekomendasi: apa yang harus dilakukan manajer. Jawaban selalu di depan; "
                   "cerita prosesnya tidak perlu. Ini juga exit ticket hari ini.", seconds=60)
    items = [("Answer", "what you found", "Class A sales stayed steady."),
             ("Evidence", "the numbers", "Each month, class A was close to 80%."),
             ("Recommendation", "what to do", "Keep class A stock safe every month.")]
    x0 = centred(11.0)
    for i, (head, sub, ex) in enumerate(items):
        ry = 1.8 + i * 1.3
        k.stop(d, s, x0, ry + 0.1, 0.8, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=24)
        k.label(d, s, x0 + 1.1, ry, 3.0, 0.5, head, size=22, bold=True, align="left", name=f"h{i}")
        k.label(d, s, x0 + 1.1, ry + 0.5, 3.0, 0.4, sub, size=16, color=MUTED, align="left", name=f"s{i}")
        k.chip(d, s, x0 + 4.3, ry, 6.7, 1.0, ex, SAND, NAVY, size=17, name=f"e{i}")
    muted(d, s, 5.85, "Examples only. Write your own.")


def simply(d):
    s, y = k.slide(d, "Say numbers simply",
                   "Saat presentasi, angka yang panjang sulit diingat. 21,9 persen menjadi sekitar satu dari lima. "
                   "1.876.534,04 pounds menjadi sekitar 1,9 juta pounds. Angka lengkapnya tetap di notebook; di slide dan "
                   "di mulut, ucapkan yang sederhana. Coba ubah angka utamamu.", seconds=50)
    rows = [("21.9% of products", "about 1 in 5 products"), ("1,876,534.04 pounds", "about 1.9 million pounds"),
            ("84.82% of revenue", "about 85% of revenue")]
    x0 = centred(4.6 + 1.4 + 4.6)
    for i, (a, b) in enumerate(rows):
        ry = 1.9 + i * 1.0
        k.chip(d, s, x0, ry, 4.6, 0.75, a, SAND, NAVY, size=19, mono=True, name=f"a{i}")
        k.arrow(d, s, x0 + 4.8, ry + 0.22, 1.0, 0.32, fill=ORANGE)
        k.chip(d, s, x0 + 6.0, ry, 4.6, 0.75, b, ORANGE if i == 0 else NAVY, WHITE, size=19, bold=True,
               name=f"b{i}")
    muted(d, s, 5.2, "Exact in the notebook. Simple on the slide.")


def github(d):
    s, y = k.slide(d, "GitHub: four clicks",
                   "GitHub adalah tempat analis menunjukkan pekerjaannya. Kamu sudah memakai GitHub Desktop sejak minggu "
                   "satu. Empat langkah, dan kamu klik semuanya sendiri: buat repository baru di GitHub Desktop, salin "
                   "notebook dan tulis README di VS Code, commit lalu publish, dan buka link di jendela private untuk mengecek.", seconds=60)
    steps = [("New repository", "GitHub Desktop: File > New repository"), ("Add files", "your notebook and README.md"),
             ("Commit and publish", "untick Keep this code private"), ("Check", "open the link in a private window")]
    xs, w = cols(4)
    for i, (head, sub) in enumerate(steps):
        d.rect(s, xs[i], 1.9, w, 2.6, NAVY if i == 0 else SAND, name=f"s{i}")
        k.stop(d, s, xs[i] + w / 2 - 0.35, 2.15, 0.7, str(i + 1), ORANGE, WHITE, size=22)
        k.label(d, s, xs[i], 3.05, w, 0.5, head, size=22, bold=True, color=WHITE if i == 0 else NAVY)
        k.label(d, s, xs[i] + 0.2, 3.6, w - 0.4, 0.7, sub, size=16, color="C9D3DE" if i == 0 else MUTED,
                anchor="top")
    muted(d, s, 5.0, "You click every button yourself.")


def readme(d):
    s, y = k.slide(d, "The README is the front page",
                   "README adalah halaman depan proyekmu: orang membacanya sebelum membuka notebook. Empat bagian: "
                   "pertanyaan, sumber data dengan kredit yang benar, temuanmu, dan cara menjalankannya. Kalau waktunya "
                   "kurang, minimal: unggahan, satu grafik, dan satu kalimat temuan.", seconds=55)
    k.code_card(d, s, centred(10.6), 1.8, 10.6,
                ["# My project title", "", "**Question:** ...", "",
                 "**Data:** Chen (2012), Online Retail II, UCI. CC BY 4.0", "",
                 "**Finding:** ...", "", "**How to run:** open in VS Code, run from the top."], size=16)


def slides(d):
    s, y = k.slide(d, "Your deck: five slides, five minutes",
                   "Presentasimu punya lima slide dari template: cover, pertanyaan, temuan, rekomendasi, terima kasih. "
                   "Lima menit: satu menit pertanyaan, dua menit temuan dan bukti, satu menit rekomendasi, satu menit "
                   "cadangan. Satu grafik per slide, dan jawaban di tiga puluh detik pertama. Ini yang kita latih hari ini, jadi kamu siap di sesi enam.", seconds=60)
    parts = [("Cover", 0), ("Question", 1), ("Finding", 2), ("Recommendation", 1), ("Thank you", 0)]
    w, gap = 2.2, 0.2
    x0 = centred(5 * w + 4 * gap)
    for i, (t, mins) in enumerate(parts):
        x = x0 + i * (w + gap)
        hot = t == "Finding"
        d.rect(s, x, 1.9, w, 1.4, ORANGE if hot else SAND, name=f"p{i}")
        k.label(d, s, x, 1.9, w, 1.4, t, size=19, bold=True, color=WHITE if hot else NAVY, name=f"t{i}")
        if mins:
            k.label(d, s, x, 3.4, w, 0.4, f"{mins} min", size=18, bold=True, color=ORANGE_TEXT, name=f"m{i}")
    k.box(d, s, centred(7.6), 4.4, 7.6, "The answer comes in the first 30 seconds.", size=19)
    muted(d, s, 5.5, "Plus 1 spare minute. presentation_template.pptx")


def reflection(d):
    s, y = k.slide(d, "Reflection: due before Session 6",
                   "Refleksi satu halaman, enam pertanyaan, dikumpulkan sebelum sesi enam. Apa yang sekarang bisa kamu "
                   "lakukan, kesalahan terbesar dan cara memperbaikinya, di mana masih butuh bantuan, apa yang akan kamu "
                   "ubah, rencana tiga puluh hari, dan satu hal yang kamu banggakan. Kita baca bersama di sesi terakhir.",
                   seconds=55)
    items = ["What I can do now", "My biggest mistake", "Where I need help", "What I would change",
             "My next 30 days", "One thing I am proud of"]
    xs, w = cols(3)
    for i, t in enumerate(items):
        x, ty = xs[i % 3], 1.8 + (i // 3) * 1.75
        d.rect(s, x, ty, w, 1.5, SAND, name=f"r{i}")
        k.stop(d, s, x + 0.3, ty + 0.45, 0.6, str(i + 1), ORANGE if i == 5 else NAVY, WHITE, size=18)
        k.label(d, s, x + 1.1, ty, w - 1.3, 1.5, t, size=19, bold=True, align="left", name=f"t{i}")
    muted(d, s, 5.5, "One page. reflection_template.pdf")


def now_in_code(d):
    s, y = k.slide(d, "Now in VS Code",
                   "Sekarang buka notebook s5_project_charts_github. Mulai dengan latihan detektif dan merapikan grafik, "
                   "lalu analisis proyekmu, cek satu angka dengan dua cara, grafik akhir, tiga kalimat, dan unggah ke "
                   "GitHub. PR: selesaikan slide, latihan bicara sekali, tulis refleksi.", seconds=30)
    k.ladder(d, s, M, 1.85, 8.0, 3.6, [("Predict", 1), ("Fill in", 1), ("Fix it", 1), ("Write it", 2),
                                       ("Project", 1)])
    d.text(s, 9.3, 1.9, 3.43, 4.2,
           [{"text": "Notebook", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "s5_project_charts_github", "after": 14},
            {"text": "Homework", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "slides, rehearse, reflection", "after": 14},
            {"text": "Recall", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "Tue 8, Wed 9 Dec"}],
           size=20, color=NAVY, name="side")


def thanks(d):
    k.thanks_next(d, "Terima kasih untuk hari ini. Angkamu sudah dicek, proyekmu sekarang ada di GitHub, dan temuanmu "
                     "bisa diucapkan dalam tiga kalimat. Titik lima selesai. Berikutnya titik terakhir hari Kamis: "
                     "presentasi lima menit, tanya jawab, dan melihat kembali seluruh kursus.")


def build():
    d = k.lecture_deck(5)
    for make in (cover, goals, case_hunt, loop, shape_check, second_way, traps, hints, checklist, before_after,
                 three_sentences, simply, github, readme, slides, reflection, now_in_code, thanks):
        make(d)
    k.save(d, OUT)


if __name__ == "__main__":
    build()
