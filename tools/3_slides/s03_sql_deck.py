"""Build the Top 10 SQL commands deck (18 Dec 2026), a reference deck she keeps after the course.

One command per slide: the words, a query on her own database with its real output, the pandas twin,
and one thing to watch out for. Every output below was run on data/online_retail_ii_lesson.db.
It sits in sessions/s03_sql_basics/ and is released with Week 2.
"""
from pathlib import Path

import deckkit as k
from deckkit import CODE_INK, CW, MUTED, NAVY, ORANGE, ORANGE_TEXT, SAND, WHITE, M, cols

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "sessions" / "s03_sql_basics" / "deck.pptx"

LEFT_W = 7.3
RIGHT_X = M + LEFT_W + 0.4
RIGHT_W = CW - LEFT_W - 0.4

TEN = [("SELECT ... FROM", "choose columns"), ("WHERE", "keep matching rows"), ("AND, OR, IN", "combine rules"),
       ("LIKE", "match a pattern"), ("ORDER BY, LIMIT", "sort, keep the top"), ("AS, ROUND", "new named column"),
       ("COUNT, SUM, AVG", "one number from many rows"), ("GROUP BY", "one row per group"),
       ("HAVING", "filter the groups"), ("JOIN ... ON", "link two tables")]


def cover(d):
    k.route_cover(d, "Top 10 SQL commands", "the ten you need most, on your own data", "Week 2", k.NAMES,
                  "Ini kartu referensi untuk disimpan setelah kursus. Sepuluh perintah SQL yang paling sering dipakai, "
                  "masing-masing satu slide: artinya, satu query di datamu sendiri dengan hasil asli, padanannya di "
                  "pandas, dan satu hal yang perlu diwaspadai.")


def overview(d):
    s, y = k.slide(d, "The ten commands",
                   "Ini sepuluh perintahnya. Kalau kamu menguasai ini, kamu sudah bisa menjawab sebagian besar "
                   "pertanyaan analis pada satu database. Sisanya variasi dari yang ini.", seconds=30)
    xs, w = cols(5, gap=0.2)
    for i, (code, what) in enumerate(TEN):
        row, col = divmod(i, 5)
        top = 1.8 + row * 2.45
        d.rect(s, xs[col], top, w, 2.2, SAND, name=f"t{i}")
        k.stop(d, s, xs[col] + w / 2 - 0.3, top + 0.2, 0.6, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=18)
        k.label(d, s, xs[col] + 0.1, top + 0.9, w - 0.2, 0.5, code, size=15, bold=True, mono=True, name=f"tc{i}")
        k.label(d, s, xs[col] + 0.1, top + 1.5, w - 0.2, 0.55, what, size=14, color=MUTED, name=f"tw{i}")


def order(d):
    s, y = k.slide(d, "Write them in this order",
                   "Urutan menulis ini selalu sama, jadi kamu bisa menghafalnya. SELECT dan FROM wajib, yang lain dipakai untuk "
                   "kebutuhan tertentu. Kalau urutannya terbalik, SQL memberi syntax error. Setiap kata menjawab satu pertanyaan.", seconds=40)
    rows = [["Write", "It answers"], ["SELECT", "which columns?"], ["FROM", "which table?"],
            ["JOIN ... ON", "which second table, linked by what?"], ["WHERE", "which rows?"],
            ["GROUP BY", "one row per what?"], ["HAVING", "which groups?"], ["ORDER BY", "sorted how?"],
            ["LIMIT", "how many rows?"]]
    k.ltable(d, s, M, 1.7, 7.4, rows, [2.6, 4.8], code_cols=(0,), size=17, row_h=0.52)
    k.box(d, s, M + 8.0, 2.2, CW - 8.0, "The order never changes. Only SELECT and FROM are always needed.", size=18)


def command(d, n, title, words, lines, output, pandas, watch, notes, size=18, seconds=55):
    """One command slide: code card left, words, pandas twin and watch-out right."""
    s, y = k.slide(d, f"{n}  {title}", notes, seconds=seconds)
    k.code_card(d, s, M, 1.75, LEFT_W, lines, output=output, size=size, name="q")
    d.text(s, RIGHT_X, 1.75, RIGHT_W, 1.6,
           [{"text": "In words", "bold": True, "color": ORANGE_TEXT, "size": 16, "after": 4}, {"text": words}],
           size=18, color=NAVY, name="words")
    k.label(d, s, RIGHT_X, 3.55, RIGHT_W, 0.35, "In pandas (Week 3)", size=16, bold=True, color=ORANGE_TEXT,
            align="left", name="pd_head")
    k.chip(d, s, RIGHT_X, 3.95, RIGHT_W, 0.7, pandas, NAVY, CODE_INK, size=13, mono=True, name="pd")
    d.text(s, RIGHT_X, 4.95, RIGHT_W, 1.6,
           [{"text": "Watch out", "bold": True, "color": ORANGE_TEXT, "size": 16, "after": 4}, {"text": watch}],
           size=16, color=NAVY, name="watch")


def build_commands(d):
    command(d, 1, "SELECT ... FROM", "Pick the columns you want, from the table you name.",
            ["SELECT invoice, quantity, price", "FROM order_lines", "LIMIT 3"],
            ["536365  6  2.55", "536365  6  3.39", "536365  8  2.75"],
            'df[["invoice", "quantity", "price"]].head(3)',
            "SELECT * means every column. Handy to look, too much to read.",
            "Perintah pertama dan wajib. SELECT memilih kolom, FROM menyebut tabel. LIMIT 3 hanya supaya hasilnya "
            "pendek. Di pandas ini sama dengan memilih beberapa kolom.")
    command(d, 2, "WHERE", "Keep only the rows that match, like a filter in Excel.",
            ["SELECT COUNT(*)", "FROM orders", "WHERE country = 'Germany'"], ["114"],
            'orders[orders["country"] == "Germany"]',
            "Text goes in single quotes. Without them, France is read as a column: no such column: France.",
            "WHERE menyaring baris sebelum apa pun dihitung. Teks wajib pakai tanda kutip tunggal. Kalau kamu lupa, "
            "SQL mengira France adalah nama kolom dan memberi error.")
    command(d, 3, "AND, OR, IN", "AND needs both true. OR needs one. IN is a short way to write many ORs.",
            ["SELECT COUNT(*) FROM orders", "WHERE country IN ('France', 'Germany')", "",
             "SELECT COUNT(*) FROM order_lines", "WHERE quantity > 0 AND price > 0"],
            ["204  orders", "102891  lines"],
            'df["country"].isin(["France", "Germany"])',
            "IN ('a', 'b') means = 'a' OR = 'b'. In pandas, & is AND and | is OR.",
            "AND, OR dan IN menggabungkan aturan di WHERE. IN lebih rapi daripada menulis OR berkali-kali. Di pandas "
            "kita pakai isin, tanda & dan |.", size=15)
    command(d, 4, "LIKE", "Match a text pattern. % means any characters.",
            ["SELECT COUNT(*)", "FROM orders", "WHERE invoice LIKE 'C%'"], ["805"],
            'orders[orders["invoice"].str.startswith("C")]',
            "'C%' starts with C: a cancelled order. '%BAG%' finds BAG anywhere in the text.",
            "LIKE untuk mencari pola teks. Faktur yang diawali C adalah pesanan yang dibatalkan, ada 805. Tanda "
            "persen berarti karakter apa saja.")
    command(d, 5, "ORDER BY, LIMIT", "Sort the rows. DESC is biggest first. LIMIT keeps only the first rows.",
            ["SELECT stock_code, quantity", "FROM order_lines", "ORDER BY quantity DESC", "LIMIT 3"],
            ["23166  74215", "37413  5568", "22053  3906"],
            'df.sort_values("quantity", ascending=False).head(3)',
            "Without DESC the smallest come first. ORDER BY sorts the answer, so it comes near the end.",
            "ORDER BY mengurutkan, DESC artinya terbesar dulu. LIMIT mengambil baris teratas saja. Pasangan ini "
            "dipakai untuk semua pertanyaan top lima atau top sepuluh.")
    command(d, 6, "AS, ROUND", "Make a new column from a calculation, and give it a name.",
            ["SELECT stock_code,", "       ROUND(quantity * price, 2) AS line_value", "FROM order_lines", "LIMIT 3"],
            ["85123A  15.3", "71053  20.34", "84406B  22.0"],
            'df["line_value"] = df["quantity"] * df["price"]',
            "AS only names the column in the answer. The table itself does not change.",
            "AS memberi nama pada kolom hasil hitungan. ROUND membulatkan angka, sama dengan round di Python. Tabel "
            "aslinya tidak berubah, jadi SELECT hanya membaca dan kamu aman mencoba.", size=15)
    command(d, 7, "COUNT, SUM, AVG", "One number from many rows. COUNT(DISTINCT x) counts different values.",
            ["SELECT COUNT(*),", "       COUNT(DISTINCT stock_code),", "       ROUND(AVG(price), 2)",
             "FROM order_lines", "WHERE price > 0"],
            ["104795  3102  5.35"],
            'len(df)   df["stock_code"].nunique()   df["price"].mean()',
            "COUNT(*) counts rows. COUNT(column) skips empty cells. SUM, AVG, MIN and MAX work the same way.",
            "Fungsi agregat mengubah banyak baris menjadi satu angka, yaitu COUNT, SUM, AVG, MIN dan MAX. DISTINCT "
            "menghitung nilai yang berbeda saja, jadi kita tahu ada 3102 produk berbeda.", size=15)
    command(d, 8, "GROUP BY", "One row per group, like a PivotTable.",
            ["SELECT country, COUNT(*) AS orders", "FROM orders", "GROUP BY country", "ORDER BY orders DESC", "LIMIT 4"],
            ["United Kingdom  4471", "Germany  114", "France  90", "EIRE  46"],
            'orders.groupby("country").size()',
            "Every column in SELECT must be in GROUP BY, or inside COUNT, SUM, AVG...",
            "GROUP BY membuat satu baris untuk setiap kelompok, seperti PivotTable di Excel. Aturannya: kolom yang ada "
            "di SELECT harus ada di GROUP BY atau di dalam fungsi agregat.", size=15)
    command(d, 9, "HAVING", "Filter the groups, after GROUP BY. WHERE filters rows before.",
            ["SELECT country, COUNT(*) AS orders", "FROM orders", "GROUP BY country", "HAVING COUNT(*) > 100",
             "ORDER BY orders DESC"],
            ["United Kingdom  4471", "Germany  114"],
            'counts[counts > 100]   # counts from slide 8',
            "WHERE COUNT(*) > 100 fails: misuse of aggregate: COUNT(). Use HAVING.",
            "HAVING menyaring kelompok setelah dihitung. WHERE tidak bisa memakai COUNT, karena WHERE jalan sebelum "
            "pengelompokan. Ini kesalahan yang paling sering.", size=15)
    command(d, 10, "JOIN ... ON", "Link two tables by the column they share. Here it is invoice.",
            ["SELECT o.country,", "       ROUND(SUM(l.quantity * l.price), 2) AS revenue", "FROM order_lines AS l",
             "JOIN orders AS o ON l.invoice = o.invoice", "WHERE l.quantity > 0 AND l.price > 0",
             "  AND l.invoice NOT LIKE 'C%'", "GROUP BY o.country", "ORDER BY revenue DESC", "LIMIT 3"],
            ["United Kingdom  1739586.91", "Netherlands  58407.55", "EIRE  44186.19"],
            'order_lines.merge(orders, on="invoice")',
            "A column in both tables needs l. or o. in front, or SQL says ambiguous column name.",
            "JOIN menghubungkan dua tabel lewat kolom yang sama, seperti VLOOKUP tetapi untuk seluruh tabel. Alias l "
            "dan o memperpendek penulisan. Query ini menjawab pertanyaan gudang: negara mana yang paling besar "
            "pendapatannya.", size=14, seconds=75)


def practice(d):
    s, y = k.slide(d, "Practise: one command at a time",
                   "Latihan terbaik adalah menulis query sendiri. sql-practice.com gratis, jalan di browser, dari "
                   "mudah sampai sulit. Mulai dari yang mudah, dan kerjakan sedikit setiap hari.", seconds=40)
    k.box(d, s, M, 1.8, CW, "sql-practice.com  free, in the browser, easy questions first", size=22)
    rows = [["When you are stuck", "Do this"],
            ["An error you do not understand", "Read the last line. It names the word SQL did not like"],
            ["No rows come back", "Check the quotes and the spelling of the text in WHERE"],
            ["A number looks wrong", "Run the query without GROUP BY first and look at the rows"],
            ["You forget a command", "Open this deck, find the slide, change the query"]]
    k.ltable(d, s, M, 3.2, CW, rows, [4.2, 7.9], size=16, row_h=0.55)


def thanks(d):
    k.thanks_slide(d, ["Next", "Practise on sql-practice.com", "Then Session 4: groups and joins"],
                   "Terima kasih untuk hari ini. Simpan deck ini sebagai kartu referensi, dan kamu bisa kembali ke sini kapan "
                   "saja. Latihan sedikit setiap hari di sql-practice.com, lalu kita lanjut ke Sesi 4 dengan GROUP BY dan JOIN.")


def build():
    d = k.lecture_deck(3)
    cover(d)
    overview(d)
    order(d)
    build_commands(d)
    practice(d)
    thanks(d)
    k.save(d, OUT)


if __name__ == "__main__":
    build()
