"""Build the S4 deck: Merging Tables, Charts, SQL, Power BI and Project Plan.

Theory slides that the teacher talks over: a title, one visual anchor, and at most one short line.
The speaker notes carry the explanation; the notebook is the playground.
"""
from pathlib import Path

import deckkit as k
from deckkit import (M, CW, NAVY, ORANGE, ORANGE_TEXT, SAND, SKY, PEACH, MUTED, CODE_INK, WHITE, cols,
                     centred, muted)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "sessions" / "s04_merge_charts_sql_project_plan" / "deck.pptx"

TOP10 = [("REGENCY CAKESTAND 3 TIER", 51504.85), ("WHITE HANGING HEART T-LIGHT HOLDER", 30780.98),
         ("CHILLI LIGHTS", 17013.92), ("JUMBO BAG RED RETROSPOT", 14684.04),
         ("VINTAGE UNION JACK MEMOBOARD", 14050.55), ("WOOD BLACK BOARD ANT WHITE FINISH", 11013.87),
         ("HEART OF WICKER LARGE", 10999.97), ("HEART OF WICKER SMALL", 10815.52),
         ("SET OF 3 CAKE TINS PANTRY DESIGN", 10050.01), ("RED WOOLLY HOTTIE WHITE HEART.", 9652.62)]
DAYS = ['1 Dec', '2 Dec', '3 Dec', '5 Dec', '6 Dec', '7 Dec', '8 Dec', '9 Dec', '10 Dec', '12 Dec', '13 Dec',
        '14 Dec', '15 Dec', '16 Dec', '17 Dec', '19 Dec', '20 Dec', '21 Dec', '22 Dec', '23 Dec', '4 Jan', '5 Jan',
        '6 Jan', '7 Jan', '9 Jan', '10 Jan', '11 Jan', '12 Jan', '13 Jan', '14 Jan', '16 Jan', '17 Jan', '18 Jan',
        '19 Jan', '20 Jan', '21 Jan', '23 Jan', '24 Jan', '25 Jan', '26 Jan', '27 Jan', '28 Jan', '30 Jan', '31 Jan',
        '1 Feb', '2 Feb', '3 Feb', '4 Feb', '6 Feb', '7 Feb', '8 Feb', '9 Feb', '10 Feb', '11 Feb', '13 Feb',
        '14 Feb', '15 Feb', '16 Feb', '17 Feb', '18 Feb', '20 Feb', '21 Feb', '22 Feb', '23 Feb', '24 Feb', '25 Feb',
        '27 Feb', '28 Feb']
DAILY = [57442, 47596, 44789, 30909, 51667, 81455, 44154, 49976, 56686, 17126, 36575, 44327, 30368, 48868, 41188,
         7288, 25449, 43631, 4857, 11222, 15325, 31919, 39968, 27662, 15401, 23305, 67857, 23419, 19582, 46155, 6974,
         27747, 17181, 25090, 20387, 31544, 10198, 24297, 28107, 19141, 23280, 19619, 6543, 22479, 28509, 20156,
         22929, 23836, 3440, 25508, 19900, 15521, 14590, 22392, 5645, 26202, 39534, 24588, 24718, 15827, 9434,
         35264, 32131, 25775, 22571, 20129, 9365, 19817]


def cover(d):
    k.cover_for(d, "merge, charts, SQL, Power BI, and your project plan",
                "Halo, selamat datang di sesi empat. Tiga titik sudah lewat. Hari ini kita menggabungkan tabel dengan "
                "merge, membuat grafik yang langsung dipahami manajer dalam lima detik, mencicipi SQL dan Power BI, "
                "lalu menyusun rencana proyekmu. Siap?")


def goals(d):
    s, y = k.slide(d, "Today",
                   "Ini enam bagian hari ini. Satu, merge dan menghitung baris. Dua, bar chart dan line chart. Tiga, "
                   "judul yang menyatakan temuan. Empat, SQL berdampingan dengan pandas. Lima, demo Power BI. Enam, "
                   "case hunt dan rencana proyekmu.", seconds=35)
    items = [("Merge", "count rows before, after"), ("Charts", "plt.barh  plt.plot"),
             ("Finding titles", "say what to see"), ("SQL", "SELECT  WHERE  GROUP BY"),
             ("Power BI", "a look, then at home"), ("Project plan", "project_plan.pdf")]
    xs, w = cols(3)
    for i, (head, sub) in enumerate(items):
        x, ty = xs[i % 3], 1.75 + (i // 3) * 2.45
        d.rect(s, x, ty, w, 2.15, SAND, name=f"g{i}")
        k.stop(d, s, x + 0.35, ty + 0.35, 0.6, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=20)
        k.label(d, s, x + 0.35, ty + 1.08, w - 0.7, 0.45, head, size=22, bold=True, align="left", name=f"gh{i}")
        k.label(d, s, x + 0.35, ty + 1.55, w - 0.7, 0.4, sub, size=15, color=MUTED, mono=True, align="left",
                name=f"gs{i}")


def lookup(d):
    s, y = k.slide(d, "merge is your VLOOKUP",
                   "Tabel produk kita hanya punya kode, tanpa nama. Nama ada di tabel penjualan. merge mencocokkan dua "
                   "tabel lewat kolom yang sama, namanya key, di sini stock_code. Seperti mencocokkan daftar barang dengan "
                   "katalog, atau VLOOKUP di Excel. how left artinya semua baris tabel kiri tetap ada.", seconds=60)
    x0 = centred(3.6 * 3 + 1.2 * 2)
    k.label(d, s, x0, 1.7, 3.6, 0.35, "product_value", size=16, bold=True, mono=True)
    k.label(d, s, x0 + 4.8, 1.7, 3.6, 0.35, "product_names", size=16, bold=True, mono=True)
    k.label(d, s, x0 + 9.6, 1.7, 3.6, 0.35, "after merge", size=16, bold=True, color=ORANGE_TEXT)
    rows = [("22423", "51504.85", "REGENCY CAKESTAND..."), ("85123A", "30780.98", "WHITE HANGING HEART...")]
    for i, (c, r, n) in enumerate(rows):
        ry = 2.15 + i * 0.62
        k.chip(d, s, x0, ry, 1.6, 0.52, c, ORANGE, WHITE, size=15, mono=True, name=f"a{i}")
        k.chip(d, s, x0 + 1.65, ry, 1.95, 0.52, r, WHITE, NAVY, size=15, mono=True, line=SAND, name=f"b{i}")
        k.chip(d, s, x0 + 4.8, ry, 1.6, 0.52, c, ORANGE, WHITE, size=15, mono=True, name=f"c{i}")
        k.chip(d, s, x0 + 6.45, ry, 1.95, 0.52, n.split()[0], WHITE, NAVY, size=15, mono=True, line=SAND,
               name=f"d{i}")
        k.chip(d, s, x0 + 9.6, ry, 3.6, 0.52, n, PEACH, NAVY, size=14, mono=True, name=f"e{i}")
    k.arrow(d, s, x0 + 3.75, 2.5, 0.9, 0.32)
    k.arrow(d, s, x0 + 8.55, 2.5, 0.9, 0.32, fill=ORANGE)
    k.code_card(d, s, centred(11.0), 3.9, 11.0,
                ['product_value = product_value.merge(product_names, on="stock_code", how="left")'], size=15)
    muted(d, s, 5.2, "on = the key both tables share")


def count_rows(d):
    s, y = k.slide(d, "Count rows before and after",
                   "Aturan emas merge: hitung baris sebelum dan sesudah. Tabel produk punya 3.066 baris. Setelah merge "
                   "pertama, jadi 3.107. Tidak ada error, tapi 41 baris muncul entah dari mana. Kalau kita jumlahkan "
                   "revenue sekarang, angkanya terlalu besar. Dari mana baris tambahan itu?", seconds=60)
    x0 = centred(3.8 * 2 + 2.0)
    k.big_number(d, s, x0, 2.0, 3.8, "3,066", "rows before", color=NAVY, size=60)
    k.arrow(d, s, x0 + 4.0, 2.45, 1.6, 0.5, fill=ORANGE)
    k.label(d, s, x0 + 3.8, 3.05, 2.0, 0.35, "merge", size=16, bold=True, color=ORANGE_TEXT, mono=True)
    k.big_number(d, s, x0 + 5.8, 2.0, 3.8, "3,107", "rows after", size=60)
    k.box(d, s, centred(7.4), 4.6, 7.4, "41 extra rows and no error message.", size=19)


def why_grows(d):
    s, y = k.slide(d, "A repeated key makes the table grow",
                   "Ini sebabnya. 40 kode produk punya dua nama di data, misalnya ejaan yang sedikit berbeda. Kalau tabel "
                   "nama punya dua baris untuk satu kode, satu baris produk dicocokkan dengan dua nama, dan menjadi dua "
                   "baris. Revenue-nya ikut tercatat dua kali. Bagaimana cara memperbaikinya?", seconds=65)
    x0 = centred(2.8 + 1.0 + 4.0 + 1.0 + 2.8)
    k.chip(d, s, x0, 2.45, 2.8, 0.7, "1 product row", NAVY, WHITE, size=18, bold=True, name="one")
    k.arrow(d, s, x0 + 3.0, 2.65, 0.6, 0.32)
    k.chip(d, s, x0 + 3.8, 1.95, 4.0, 0.62, "same code, name 1", SAND, NAVY, size=17, name="n1")
    k.chip(d, s, x0 + 3.8, 2.95, 4.0, 0.62, "same code, name 2", PEACH, NAVY, size=17, name="n2")
    k.arrow(d, s, x0 + 8.0, 2.65, 0.6, 0.32, fill=ORANGE)
    k.chip(d, s, x0 + 8.8, 2.45, 2.8, 0.7, "2 rows", ORANGE, WHITE, size=18, bold=True, name="two")
    k.label(d, s, M, 4.0, CW, 0.4, "40 codes have two names  →  41 extra rows", size=18, bold=True,
            color=ORANGE_TEXT)


def fix(d):
    s, y = k.slide(d, "Keep one name per code",
                   "Perbaikannya: buat tabel nama dengan satu nama untuk setiap kode. drop_duplicates dengan subset "
                   "stock_code menyimpan baris pertama untuk setiap kode. Lalu merge lagi, dan hitung lagi. 3.066 sebelum, "
                   "3.066 sesudah. Sekarang aman.", seconds=55)
    k.code_card(d, s, centred(11.4), 1.85, 11.4,
                ['product_names = sales_clean[["stock_code", "description"]]',
                 'product_names = product_names.drop_duplicates(subset="stock_code")'], size=16)
    x0 = centred(3.4 * 2 + 1.6)
    k.tile(d, s, x0, 3.55, 3.4, 1.4, "3,066", "before", head_size=34, name="a")
    k.label(d, s, x0 + 3.4, 3.55, 1.6, 1.4, "=", size=40, bold=True, color=ORANGE_TEXT)
    k.tile(d, s, x0 + 5.0, 3.55, 3.4, 1.4, "3,066", "after", head_size=34, fill=NAVY, head_color=WHITE,
           sub_color="C9D3DE", name="b")
    muted(d, s, 5.4, "Same number: the merge is safe.")


def recipe(d):
    s, y = k.slide(d, "A chart, step by step",
                   "matplotlib menggambar grafik langkah demi langkah, seperti Insert Chart lalu mengedit setiap bagian. "
                   "Enam langkah: buat kanvas, gambar batangnya, beri judul, beri label sumbu, rapikan, lalu tampilkan. "
                   "Urutannya selalu sama, jadi mudah diingat. Ini resep yang kita pakai untuk setiap grafik, dan kamu yang mengetiknya.", seconds=55)
    steps = [("plt.figure()", "a canvas"), ("plt.barh()", "the bars"), ("plt.title()", "the finding"),
             ("plt.xlabel()", "the units"), ("plt.tight_layout()", "tidy"), ("plt.show()", "show it")]
    xs, w = cols(3)
    for i, (code, mean) in enumerate(steps):
        x, ty = xs[i % 3], 1.8 + (i // 3) * 1.85
        hot = i == 2
        d.rect(s, x, ty, w, 1.6, PEACH if hot else SAND, line=ORANGE if hot else None, name=f"r{i}")
        k.stop(d, s, x + 0.3, ty + 0.5, 0.6, str(i + 1), ORANGE if hot else NAVY, WHITE, size=18)
        k.label(d, s, x + 1.1, ty + 0.3, w - 1.3, 0.5, code, size=16, mono=True, bold=True, align="left",
                name=f"c{i}")
        k.label(d, s, x + 1.1, ty + 0.85, w - 1.3, 0.4, mean, size=16, color=MUTED, align="left", name=f"m{i}")
    muted(d, s, 5.65, "Every chart needs a title and axis labels.")


def titles(d):
    s, y = k.slide(d, "The title says the finding",
                   "Judul grafik bukan nama grafiknya. Bar chart of revenue tidak memberitahu apa-apa. Judul yang baik "
                   "menyatakan temuannya, jadi manajer tahu apa yang harus dilihat dalam lima detik. Coba: judul apa "
                   "untuk grafik penjualan harian?", seconds=60)
    xs, w = cols(2, gap=0.5, w=11.0, x=centred(11.0))
    k.chip(d, s, xs[0], 1.9, w, 2.2, "Bar chart of revenue", SAND, NAVY, size=22, bold=True, name="bad")
    k.chip(d, s, xs[1], 1.9, w, 2.2, "The top 10 products are only 9.6% of revenue", WHITE, NAVY, size=22,
           bold=True, line=ORANGE, name="good")
    k.label(d, s, xs[0], 4.25, w, 0.4, "no", size=20, bold=True, color=MUTED)
    k.label(d, s, xs[1], 4.25, w, 0.4, "yes", size=20, bold=True, color=ORANGE_TEXT)
    muted(d, s, 5.3, "A manager gets it in five seconds.")


def bar(d):
    s, y = k.slide(d, "The top 10 products are only 9.6% of revenue",
                   "Ini bar chart dari notebook. Batang horizontal, karena nama produk panjang. Diurutkan supaya yang "
                   "terbesar di atas. REGENCY CAKESTAND jauh di depan. Tapi lihat judulnya: sepuluh produk teratas hanya "
                   "9,6 persen revenue. Artinya uangnya tersebar di banyak produk. Apa kesimpulanmu untuk gudang?",
                   seconds=65)
    names = [n.title() for n, _ in TOP10]
    chart = d.bar_chart(s, M, 1.55, CW, 4.9, names, {"Revenue": [v for _, v in TOP10]}, colors=[NAVY],
                        horizontal=True, legend=False, number_format="#,##0", point_colors={0: ORANGE}, gap=40)
    chart.category_axis.reverse_order = True
    chart.value_axis.visible = False
    chart.value_axis.has_major_gridlines = False


def line(d):
    s, y = k.slide(d, "Revenue peaked in the first week of December",
                   "Ini line chart revenue per hari, 68 hari dagang. Line chart menunjukkan perubahan dari waktu ke waktu. "
                   "Puncaknya 7 Desember, 81.455 pounds, sebelum Natal. Setelah Natal turun, lalu lebih tenang di Januari "
                   "dan Februari. Hari di mana kamu melihat celah, dan kenapa?", seconds=65)
    chart = d.line_chart(s, M, 1.55, CW, 4.9, DAYS, {"Revenue": DAILY}, colors=[NAVY], legend=False,
                         number_format="#,##0", label_every=10)
    chart.value_axis.has_major_gridlines = False
    k.chip(d, s, 2.6, 1.6, 3.2, 0.5, "7 Dec: £81,455", ORANGE, WHITE, size=16, bold=True, name="peak")


def mistakes(d):
    s, y = k.slide(d, "Three chart mistakes",
                   "Tiga kesalahan grafik yang paling sering. Tidak ada judul atau label sumbu: pembaca menebak. Label "
                   "panjang bertumpuk: pakai barh atau putar labelnya. Terlalu banyak pesan dalam satu grafik: satu "
                   "grafik, satu pesan. Di notebook, kamu memperbaiki satu grafik yang rusak.", seconds=55)
    items = [("No title, no labels", "the reader guesses", "plt.title()  plt.xlabel()"),
             ("Labels on top of each other", "names too long", "plt.barh()  rotation=45"),
             ("Too many messages", "the eye gets lost", "one chart, one message")]
    xs, w = cols(3)
    for i, (head, mean, fixit) in enumerate(items):
        d.rect(s, xs[i], 1.8, w, 3.3, SAND, name=f"e{i}")
        k.label(d, s, xs[i] + 0.2, 2.0, w - 0.4, 0.9, head, size=21, bold=True, color=ORANGE_TEXT)
        k.label(d, s, xs[i] + 0.2, 2.95, w - 0.4, 0.5, mean, size=17)
        k.chip(d, s, xs[i] + 0.3, 4.05, w - 0.6, 0.6, fixit, NAVY, CODE_INK, size=14, mono=True, name=f"x{i}")


def seaborn(d):
    s, y = k.slide(d, "seaborn: a chart template",
                   "seaborn adalah template grafik di atas matplotlib. Satu baris memberi grafik yang rapi, dan judul "
                   "serta label tetap ditulis dengan plt seperti biasa. Karena Inggris 85 persen revenue, grafik negara "
                   "di PR kita tidak menyertakan Inggris, dan judulnya menyebutkan itu. Ini PR, bukan latihan kelas.",
                   seconds=55)
    k.code_card(d, s, centred(10.0), 1.85, 10.0,
                ["import seaborn as sns", "", 'sns.barplot(data=top_countries, x="revenue", y="country")',
                 'plt.title("Outside the UK, the Netherlands and Ireland lead")', 'plt.xlabel("Revenue (pounds)")',
                 "plt.show()"], size=16)
    muted(d, s, 5.0, "Same titles and labels, nicer defaults")


def what_sql(d):
    s, y = k.slide(d, "SQL asks a database a question",
                   "Sekarang bagian kedua: SQL. Banyak perusahaan menyimpan data di database, bukan di file CSV. SQL "
                   "adalah bahasa untuk bertanya ke database. Kita pakai SQLite, yang hidup di dalam Python, jadi tidak "
                   "perlu install. Di kantormu, data disimpan di mana?", seconds=55)
    x0 = centred(3.4 * 3 + 1.0 * 2)
    k.tile(d, s, x0, 2.0, 3.4, 1.6, "Your question", "in SQL", head_size=22, name="q")
    k.arrow(d, s, x0 + 3.6, 2.6, 0.6, 0.4, fill=ORANGE)
    k.tile(d, s, x0 + 4.4, 2.0, 3.4, 1.6, "Database", "SQLite, MySQL", head_size=22, fill=NAVY, head_color=WHITE,
           sub_color="C9D3DE", name="db")
    k.arrow(d, s, x0 + 8.0, 2.6, 0.6, 0.4, fill=ORANGE)
    k.tile(d, s, x0 + 8.8, 2.0, 3.4, 1.6, "A table back", "the answer", head_size=22, fill=WHITE, line=ORANGE,
           name="t")
    k.code_card(d, s, centred(9.0), 4.2, 9.0, ['sql_table.to_sql("sales", connection, index=False)'], size=17)
    muted(d, s, 5.4, "SQLite lives inside Python. Nothing to install.")


def anatomy(d):
    s, y = k.slide(d, "Read a query line by line",
                   "Query SQL dibaca baris per baris. SELECT memilih kolom. FROM menyebut tabelnya. GROUP BY "
                   "mengelompokkan, sama dengan groupby. ORDER BY DESC mengurutkan dari terbesar. LIMIT membatasi "
                   "jumlah baris. AS memberi nama kolom hasil. Satu query, satu pertanyaan. Jadi ini pola yang kita pakai di semua latihan SQL, dan kamu yang menulisnya.", seconds=65)
    rows = [("SELECT country, SUM(revenue) AS total_revenue", "which columns"), ("FROM sales", "which table"),
            ("GROUP BY country", "the piles"), ("ORDER BY total_revenue DESC", "biggest first"),
            ("LIMIT 5", "five rows")]
    x0 = centred(8.2 + 0.3 + 3.0)
    for i, (code, mean) in enumerate(rows):
        ry = 1.8 + i * 0.78
        k.chip(d, s, x0, ry, 8.2, 0.62, code, NAVY, CODE_INK, size=17, mono=True, name=f"c{i}")
        k.label(d, s, x0 + 8.5, ry, 3.0, 0.62, mean, size=17, color=MUTED, align="left", name=f"m{i}")
    muted(d, s, 5.85, "One query, one question.")


def side_by_side(d):
    s, y = k.slide(d, "SQL and pandas: the same idea",
                   "Ini pertanyaan yang sama dalam dua bahasa. Kiri SQL, kanan pandas yang sudah kamu kenal. GROUP BY "
                   "sama dengan groupby, WHERE sama dengan filter, ORDER BY sama dengan sort_values. Belajar idenya "
                   "sekali, dan kamu bisa membaca keduanya. Jawabannya sama: Inggris 1.591.694,50 pounds.", seconds=60)
    pairs = [("WHERE", "df[mask]"), ("GROUP BY", ".groupby()"), ("SUM()", ".sum()"), ("ORDER BY ... DESC",
                                                                                      ".sort_values(ascending=False)"),
             ("LIMIT 5", ".head(5)")]
    x0 = centred(4.0 + 1.2 + 5.6)
    k.label(d, s, x0, 1.7, 4.0, 0.4, "SQL", size=18, bold=True, color=ORANGE_TEXT)
    k.label(d, s, x0 + 5.2, 1.7, 5.6, 0.4, "pandas", size=18, bold=True, color=ORANGE_TEXT)
    for i, (a, b) in enumerate(pairs):
        ry = 2.2 + i * 0.72
        k.chip(d, s, x0, ry, 4.0, 0.58, a, NAVY, CODE_INK, size=17, mono=True, name=f"a{i}")
        k.label(d, s, x0 + 4.0, ry, 1.2, 0.58, "=", size=24, bold=True, color=MUTED, name=f"eq{i}")
        k.chip(d, s, x0 + 5.2, ry, 5.6, 0.58, b, SAND, NAVY, size=17, mono=True, name=f"b{i}")
    muted(d, s, 5.95, "Learn the idea once.")


def where(d):
    s, y = k.slide(d, "WHERE is the filter",
                   "WHERE adalah filter di SQL, seperti df mask di pandas. Teks ditulis dengan tanda kutip tunggal. Satu "
                   "tanda sama dengan, bukan dua, karena di SQL tidak ada penyimpanan nilai. Query ini menjumlahkan "
                   "revenue Jerman saja. Hasilnya harus sama dengan groupby di sesi tiga.", seconds=55)
    k.code_card(d, s, centred(9.0), 1.85, 9.0, ["SELECT SUM(revenue) AS germany_revenue", "FROM sales",
                                               "WHERE country = 'Germany'"], output=["37365.63"], size=18)
    xs, w = cols(2, gap=0.4, w=9.0, x=centred(9.0))
    k.tile(d, s, xs[0], 4.45, w, 1.2, "'Germany'", "single quotes for text", mono=True, head_size=22, name="q")
    k.tile(d, s, xs[1], 4.45, w, 1.2, "=", "one sign asks in SQL", mono=True, head_size=26, fill=PEACH,
           line=ORANGE, name="e")


def results(d):
    s, y = k.slide(d, "The first query's answer",
                   "Ini hasil query pertama: lima negara dengan revenue terbesar. Angkanya sama persis dengan pandas. "
                   "Inggris jauh di atas, jadi grafik ini menunjukkan pasar Inggris, bukan pasar global. Kalau kamu "
                   "manajer, pertanyaan apa yang muncul berikutnya?", seconds=50)
    chart = d.bar_chart(s, M, 1.55, CW, 4.7, ["United Kingdom", "Netherlands", "EIRE", "Germany", "France"],
                        {"Revenue": [1591694.50, 58182.55, 43426.19, 37365.63, 32392.39]}, colors=[NAVY],
                        horizontal=True, legend=False, number_format="#,##0.00", point_colors={0: ORANGE}, gap=45)
    chart.category_axis.reverse_order = True
    chart.value_axis.visible = False
    chart.value_axis.has_major_gridlines = False


def power_bi(d):
    s, y = k.slide(d, "Power BI: a dashboard in four steps",
                   "Power BI adalah alat dashboard: grafik yang bisa diklik dan dibagikan, tanpa kode. Saya tunjukkan "
                   "sekarang dalam lima menit, dan kamu ulangi di rumah dengan intro_powerbi. Empat langkah: ambil data "
                   "dari product_value.csv, buat bar chart, buat card dengan total, simpan. Lalu kirim screenshot.",
                   seconds=55)
    steps = [("Get data", "Text/CSV: product_value.csv"), ("Bar chart", "product and revenue"),
             ("Card", "total revenue"), ("Save", "send a screenshot")]
    xs, w = cols(4)
    for i, (head, sub) in enumerate(steps):
        d.rect(s, xs[i], 1.9, w, 2.6, NAVY if i == 0 else SAND, name=f"s{i}")
        k.stop(d, s, xs[i] + w / 2 - 0.35, 2.15, 0.7, str(i + 1), ORANGE, WHITE, size=22)
        k.label(d, s, xs[i], 3.05, w, 0.5, head, size=22, bold=True, color=WHITE if i == 0 else NAVY)
        k.label(d, s, xs[i] + 0.2, 3.6, w - 0.4, 0.7, sub, size=16, color="C9D3DE" if i == 0 else MUTED,
                anchor="top")
    muted(d, s, 5.0, "Watch today. Build it at home.")


def case_hunt(d):
    s, y = k.slide(d, "Case hunt: due Session 5",
                   "Tugas case hunt. Cari satu kasus supply chain yang nyata: dari berita, laporan perusahaan, atau "
                   "kasus kuliah. Jawab lima poin dalam satu halaman, pakai template di course home. Kamu presentasikan "
                   "dua menit di sesi lima. Tidak ada jawaban benar atau salah.", seconds=50)
    items = ["The problem", "Who is affected", "What data would show it", "One question for data",
             "Python, SQL or a dashboard?"]
    xs, w = cols(5, gap=0.2)
    for i, t in enumerate(items):
        d.rect(s, xs[i], 1.9, w, 2.4, SAND, name=f"c{i}")
        k.stop(d, s, xs[i] + w / 2 - 0.3, 2.15, 0.6, str(i + 1), ORANGE if i == 3 else NAVY, WHITE, size=18)
        k.label(d, s, xs[i] + 0.15, 3.0, w - 0.3, 1.0, t, size=17, bold=True, anchor="top", name=f"t{i}")
    muted(d, s, 4.9, "One page. Two minutes in Session 5.")


def good_question(d):
    s, y = k.slide(d, "A good question is...",
                   "Pertanyaan analis yang baik punya tiga sifat. Spesifik: satu hal, bukan apa yang mendorong penjualan. "
                   "Bisa dijawab dengan data ini. Berguna: seseorang bisa memutuskan sesuatu dari jawabannya. Kalau "
                   "pertanyaan butuh skill yang belum kita pelajari, ubah pertanyaannya, bukan skill-nya.", seconds=60)
    items = [("Specific", "one thing"), ("Answerable", "with this data"), ("Useful", "someone can decide")]
    xs, w = cols(3)
    for i, (head, sub) in enumerate(items):
        k.tile(d, s, xs[i], 1.9, w, 2.2, head, sub, head_size=28, name=f"t{i}",
               fill=NAVY if i == 2 else SAND, head_color=WHITE if i == 2 else NAVY,
               sub_color="C9D3DE" if i == 2 else MUTED)
    k.box(d, s, centred(8.4), 4.6, 8.4, "Change the question, not the skill.", size=19)


def data_we_have(d):
    s, y = k.slide(d, "What this data can and cannot answer",
                   "Sebelum memilih, cek kolomnya. Kita punya produk, negara, tanggal, quantity, harga dan revenue, tiga "
                   "bulan saja. Kita tidak punya profit, stok, atau lead time. Jadi pertanyaan tentang profit tidak bisa "
                   "dijawab dengan data ini. Pertanyaan tentang reorder point bisa, tapi lead time-nya asumsi.",
                   seconds=60)
    have = ["stock_code, description", "country", "invoice_date, month", "quantity, price, revenue"]
    lack = ["profit", "stock levels", "lead times", "more than 3 months"]
    xs, w = cols(2, gap=0.5, w=11.0, x=centred(11.0))
    k.label(d, s, xs[0], 1.75, w, 0.4, "We have", size=20, bold=True, color=ORANGE_TEXT)
    k.label(d, s, xs[1], 1.75, w, 0.4, "We do not have", size=20, bold=True, color=MUTED)
    for i, (a, b) in enumerate(zip(have, lack, strict=False)):
        ry = 2.3 + i * 0.75
        k.chip(d, s, xs[0], ry, w, 0.6, a, NAVY, CODE_INK, size=17, mono=True, name=f"h{i}")
        k.chip(d, s, xs[1], ry, w, 0.6, b, SAND, MUTED, size=17, name=f"l{i}")


def menu(d):
    s, y = k.slide(d, "The project menu",
                   "Ini menu proyek. Pilih satu, atau tulis sendiri. Satu: apakah revenue kelas A stabil setiap bulan? "
                   "Dua: negara mana di luar Inggris yang paling banyak membeli, dan apa lima produk teratasnya? Tiga: "
                   "seberapa besar pembatalan? Empat: reorder point untuk lima produk teratas, dengan asumsi yang kamu "
                   "pilih. Mana yang paling menarik untukmu?", seconds=70)
    items = [("Steady stars?", "Is class A revenue steady month to month?"),
             ("Best export market", "Top country outside the UK, and its top 5 products"),
             ("Cancellations", "How big, and which products? cancellations.csv"),
             ("Reorder point", "Top 5 products, your own lead time. Label every assumption.")]
    xs, w = cols(2, gap=0.3)
    for i, (head, sub) in enumerate(items):
        x, ty = xs[i % 2], 1.75 + (i // 2) * 2.05
        d.rect(s, x, ty, w, 1.8, SAND, name=f"m{i}")
        k.stop(d, s, x + 0.3, ty + 0.55, 0.7, str(i + 1), NAVY, WHITE, size=22)
        k.label(d, s, x + 1.3, ty + 0.3, w - 1.5, 0.45, head, size=21, bold=True, align="left", name=f"mh{i}")
        k.label(d, s, x + 1.3, ty + 0.85, w - 1.5, 0.75, sub, size=16, color=MUTED, align="left", anchor="top",
                name=f"ms{i}")
    muted(d, s, 6.0, "Or write your own.")


def plan(d):
    s, y = k.slide(d, "Your project plan",
                   "Rencana proyekmu punya lima baris: pertanyaan, kolom yang dibutuhkan, langkah-langkah, grafik yang "
                   "kamu harapkan, dan keputusan yang dibantu. Tulis di project_plan. Rencana yang jelas hari ini "
                   "membuat sesi lima jauh lebih mudah.", seconds=50)
    fields = ["My question", "Columns I need", "Steps", "The chart I expect", "The decision it helps"]
    x0 = centred(9.0)
    for i, f in enumerate(fields):
        ry = 1.8 + i * 0.8
        k.stop(d, s, x0, ry, 0.6, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=18)
        k.chip(d, s, x0 + 0.85, ry, 3.5, 0.6, f, SAND, NAVY, size=18, bold=True, name=f"f{i}")
        d.line(s, x0 + 4.6, ry + 0.45, x0 + 9.0, ry + 0.45, color=SKY, width=1.5, dash=True)
    muted(d, s, 6.0, "project_plan.pdf")


def toolkit(d):
    s, y = k.slide(d, "Your chart and SQL toolkit",
                   "Ini ringkasan alat hari ini. Grafik dan query ini yang nanti masuk ke proyekmu. Mana yang paling "
                   "sulit diingat?", seconds=35)
    rows = [["Code / SQL", "Does"], ['a.merge(b, on="key", how="left")', "VLOOKUP: add columns (count rows)"],
            ['.drop_duplicates(subset="key")', "keep one row per key"],
            ["plt.barh() / plt.plot()", "bar chart / line chart"],
            ["plt.title()  plt.xlabel()", "finding title and axis units"],
            ["SELECT col, SUM(rev) FROM sales", "choose columns and table"],
            ["WHERE country = 'Germany'", "filter rows in SQL"],
            ["GROUP BY col ORDER BY total DESC LIMIT 5", "pile, sort biggest first, top 5"]]
    k.ltable(d, s, centred(10.8), 1.7, 10.8, rows, [5.8, 5.0], code_cols=(0,), size=15, row_h=0.52)


def now_in_code(d):
    s, y = k.slide(d, "Now in VS Code",
                   "Sekarang kita pindah ke notebook s4_merge_charts_sql_plan. Kita cek merge, gambar grafik dengan "
                   "judul temuan, tulis query SQL, dan isi rencana proyekmu. Siap?", seconds=30)
    k.ladder(d, s, M, 1.85, 8.0, 3.6, [("Predict", 2), ("Fill in", 3), ("Fix it", 2), ("Write it", 1), ("Case", 2)])
    d.text(s, 9.3, 1.9, 3.43, 4.2,
           [{"text": "Notebook", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "s4_merge_charts_sql_plan", "after": 14},
            {"text": "Homework", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "Power BI, case hunt, project plan", "after": 14},
            {"text": "Recall", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "Fri 4 to Sun 6 Dec"}],
           size=20, color=NAVY, name="side")


def thanks(d):
    k.thanks_next(d, "Terima kasih untuk hari ini. Angka-angkamu sekarang berbicara lewat grafik, kamu sudah mencoba SQL, "
                     "dan memilih pertanyaan proyekmu. Titik empat selesai. Berikutnya titik lima hari Senin: presentasi "
                     "case hunt dua menit, kerja detektif proyek, merapikan grafik akhir, dan mengunggah ke GitHub.")


def build():
    d = k.lecture_deck(4)
    for make in (cover, goals, lookup, count_rows, why_grows, fix, recipe, titles, bar, line, mistakes, seaborn,
                 what_sql, anatomy, side_by_side, where, results, power_bi, case_hunt, good_question,
                 data_we_have, menu, plan, toolkit, now_in_code, thanks):
        make(d)
    k.save(d, OUT)


if __name__ == "__main__":
    build()
