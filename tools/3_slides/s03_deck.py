"""Build the S3 deck: Cleaning Data, Groupby and ABC Analysis.

Theory slides that the teacher talks over: a title, one visual anchor, and at most one short line.
The slide text is a reference, not a script; the speaker notes carry the explanation.
"""
from pathlib import Path

import deckkit as k
from deckkit import (M, NAVY, ORANGE, ORANGE_TEXT, SAND, SKY, PEACH, CREAM, MUTED, CODE_INK, WHITE, cols,
                     centred, muted)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "sessions" / "s03_cleaning_groupby_abc" / "deck.pptx"

LOG = [("Duplicates", 975), ("Cancelled (C...)", 1889), ("Quantity 0 or less", 214),
       ("Price 0 or less", 324), ("Not a product", 474), ("Giant order", 1)]
ABC = [("A", 671, 21.9, 80.0), ("B", 794, 25.9, 15.0), ("C", 1601, 52.2, 5.0)]


def cover(d):
    k.cover_for(d, "pandas, cleaning rules, groupby, ABC classes, cold test",
                "Halo, selamat datang di sesi tiga dari enam. Dua titik sudah kita lewati. Hari ini kita belajar pandas, "
                "membersihkan data penjualan yang asli, lalu mencari produk bintang dengan groupby dan analisis ABC. "
                "Di akhir ada cold test dua puluh menit. Siap?")


def goals(d):
    s, y = k.slide(d, "Today",
                   "Ini enam bagian hari ini. Satu, membaca file dan melihatnya dulu. Dua, enam aturan pembersihan. "
                   "Tiga, kolom baru dan menyimpan tabel bersih. Empat, groupby dan reset_index. Lima, running total "
                   "dan kelas ABC. Enam, cold test dua puluh menit.", seconds=40)
    items = [("Read and look", "read_csv  head  info"), ("Clean 6 rules", "df[mask]  &  ~  .str"),
             ("New columns, save", "revenue  month  to_csv"), ("Group and sum", "groupby  reset_index"),
             ("ABC classes", "cumsum  apply"), ("Cold test", "20 minutes, notes allowed")]
    xs, w = cols(3)
    for i, (head, sub) in enumerate(items):
        x, ty = xs[i % 3], 1.75 + (i // 3) * 2.45
        d.rect(s, x, ty, w, 2.15, SAND, name=f"g{i}")
        k.stop(d, s, x + 0.35, ty + 0.35, 0.6, str(i + 1), ORANGE if i == 0 else NAVY, WHITE, size=20)
        k.label(d, s, x + 0.35, ty + 1.08, w - 0.7, 0.45, head, size=22, bold=True, align="left", name=f"gh{i}")
        k.label(d, s, x + 0.35, ty + 1.55, w - 0.7, 0.4, sub, size=15, color=MUTED, mono=True, align="left",
                name=f"gs{i}")


def dataframe(d):
    s, y = k.slide(d, "pandas and the DataFrame",
                   "pandas adalah library Python untuk tabel. Satu tabel disebut DataFrame, satu kolomnya disebut Series. "
                   "Nama kolom ada di atas, index di kiri sebagai label baris. Bedanya dengan Excel: index mulai dari 0, "
                   "sama seperti list di sesi satu. Kolom oranye adalah satu Series. Menurutmu, kenapa satu kolom hanya "
                   "punya satu tipe data?", seconds=70)
    heads = ["invoice", "quantity", "price", "country"]
    vals = [["536365", "6", "2.55", "United Kingdom"], ["536365", "6", "3.39", "United Kingdom"],
            ["536370", "24", "3.75", "France"], ["536389", "6", "2.10", "Australia"]]
    cw, iw, gap = 2.25, 0.7, 0.06
    total = iw + 0.12 + 4 * cw + 3 * gap
    x0 = centred(total)
    tx = x0 + iw + 0.12
    k.label(d, s, tx, 1.65, 4 * cw + 3 * gap, 0.35, "column names", size=16, bold=True, color=ORANGE_TEXT)
    for j, h in enumerate(heads):
        k.chip(d, s, tx + j * (cw + gap), 2.05, cw, 0.5, h, NAVY, WHITE, size=16, mono=True, name=f"h{j}")
    for i, row in enumerate(vals):
        ry = 2.62 + i * 0.52
        k.chip(d, s, x0, ry, iw, 0.46, str(i), SKY, NAVY, size=16, mono=True, name=f"i{i}")
        for j, v in enumerate(row):
            k.chip(d, s, tx + j * (cw + gap), ry, cw, 0.46, v, PEACH if j == 1 else WHITE, NAVY, size=15,
                   mono=True, line=SAND, name=f"c{i}{j}")
    k.label(d, s, x0 - 0.3, 4.75, iw + 0.6, 0.35, "index", size=16, bold=True, color=ORANGE_TEXT)
    k.label(d, s, tx + cw + gap, 4.75, cw, 0.35, "one Series", size=16, bold=True, color=ORANGE_TEXT)
    xs, w = cols(3, gap=0.25, w=10.5, x=centred(10.5))
    for x, t in zip(xs, ["DataFrame  ≈  a sheet", "Series  ≈  a column", "index  ≈  row number, from 0"], strict=False):
        k.chip(d, s, x, 5.6, w, 0.6, t, SAND, NAVY, size=17, name="eq")


def read_file(d):
    s, y = k.slide(d, "read_csv opens a file",
                   "read_csv membuka file CSV dan mengembalikan DataFrame, seperti File > Open di Excel. Path adalah "
                   "alamat file, dihitung dari folder notebook: naik dua folder (dua kali titik-titik), masuk ke data, lalu nama file. Satu "
                   "huruf salah saja dan muncul FileNotFoundError, jadi salin namanya dari panel Explorer di VS Code. "
                   "Bagian mana yang paling mudah salah ketik?", seconds=70)
    parts = [("../../", "up two"), ("data/", "folder"), ("online_retail_ii_lesson.csv", "file")]
    ws = [len(p) * 16 * 0.6 / 72 + 0.3 for p, _ in parts]
    x = centred(sum(ws) + 0.08 * 3)
    for i, ((p, lab), w) in enumerate(zip(parts, ws, strict=False)):
        k.chip(d, s, x, 1.85, w, 0.62, p, ORANGE if i == 2 else NAVY, WHITE if i == 2 else CODE_INK, size=16,
               mono=True, name=f"p{i}")
        k.label(d, s, x, 2.55, w, 0.35, lab, size=16, color=MUTED, name=f"pl{i}")
        x += w + 0.08
    k.code_card(d, s, centred(9.6), 3.35, 9.6,
                ['sales = pd.read_csv("../../data/online_retail_ii_lesson.csv")'], size=16)
    k.box(d, s, centred(7.0), 5.3, 7.0, "One wrong letter: FileNotFoundError", size=18)


def look_first(d):
    s, y = k.slide(d, "Look first",
                   "Sebelum membersihkan, kita lihat dulu. head menampilkan baris pertama, shape memberi jumlah baris dan "
                   "kolom, info memberi tipe dan jumlah sel terisi, describe memberi ringkasan angka. Perhatikan: shape "
                   "tanpa kurung karena itu fakta tentang tabel; head pakai kurung karena itu melakukan sesuatu. Kita "
                   "tidak bisa membersihkan yang belum kita lihat.", seconds=65)
    tools = [(".head()", "first rows"), (".shape", "rows, columns"), (".info()", "types, filled cells"),
             (".describe()", "count, mean, min, max")]
    xs, w = cols(4)
    for i, (code, sub) in enumerate(tools):
        k.tile(d, s, xs[i], 1.8, w, 1.9, code, sub, mono=True, head_size=24, name=f"t{i}",
               fill=NAVY if i == 1 else SAND, head_color=WHITE if i == 1 else NAVY,
               sub_color="C9D3DE" if i == 1 else MUTED)
    k.code_card(d, s, centred(6.0), 4.25, 6.0, ["sales.shape"], output=["(105335, 8)"], size=18)
    muted(d, s, 6.15, "no brackets: a fact      brackets: an action")


def dtypes(d):
    s, y = k.slide(d, "One column, one type",
                   "Setiap kolom punya satu tipe data. int64 bilangan bulat, float64 desimal, object teks, datetime64 "
                   "tanggal. Customer ID tampil 17850.0 karena ada sel kosong, dan sel kosong hanya muat di kolom "
                   "desimal. Setelah read_csv, tanggal masih teks, jadi harus diubah dulu sebelum kita ambil bulannya. "
                   "Menurutmu, kenapa tipe data penting?", seconds=70)
    cards = [("int64", "6   24   3906", "Quantity"), ("float64", "2.55   17850.0", "Price, Customer ID"),
             ("object", '"LANTERN"', "Invoice, Description, Country"),
             ("datetime64", "2010-12-07 10:15", "after pd.to_datetime")]
    xs, w = cols(4)
    for i, (t, ex, colnames) in enumerate(cards):
        last = i == 3
        d.rect(s, xs[i], 1.8, w, 2.7, PEACH if last else SAND, line=ORANGE if last else None, name=f"d{i}")
        k.label(d, s, xs[i], 2.0, w, 0.5, t, size=24, mono=True, color=ORANGE_TEXT if last else NAVY)
        k.label(d, s, xs[i] + 0.15, 2.8, w - 0.3, 0.5, ex, size=17, mono=True)
        k.label(d, s, xs[i] + 0.15, 3.55, w - 0.3, 0.7, colnames, size=15, color=MUTED, anchor="top")
    k.box(d, s, centred(7.6), 5.15, 7.6, "After read_csv, dates are text. Convert them first.", size=18)


def rename(d):
    s, y = k.slide(d, "rename gives columns new labels",
                   "Nama kolom masih panjang, ada spasi dan huruf besar. Kita pakai dictionary dari sesi satu: nama lama "
                   "ke nama baru. Nama yang tidak ada di dictionary tetap sama. rename memberi DataFrame baru, jadi "
                   "simpan lagi ke sales. Setelah itu nama lama hilang, dan sales dengan Country huruf besar memberi "
                   "KeyError.", seconds=65)
    pairs = [("Invoice", "invoice"), ("StockCode", "stock_code"), ("Customer ID", "customer_id"),
             ("InvoiceDate", "invoice_date")]
    for i, (old, new) in enumerate(pairs):
        ty = 1.85 + i * 0.82
        k.chip(d, s, M, ty, 2.9, 0.6, old, CREAM, NAVY, size=17, mono=True, line=SKY, name=f"o{i}")
        k.arrow(d, s, M + 3.05, ty + 0.16, 0.7, 0.28)
        k.chip(d, s, M + 3.9, ty, 2.9, 0.6, new, ORANGE, WHITE, size=17, mono=True, name=f"n{i}")
    k.code_card(d, s, 8.0, 2.05, 4.73, ["names = {", '    "Invoice": "invoice",', '    "Customer ID": "customer_id",',
                                        "}", "sales = sales.rename(columns=names)"], size=14)
    k.box(d, s, centred(7.6), 5.55, 7.6, 'After rename, sales["Country"] gives KeyError', size=18)


def missing(d):
    s, y = k.slide(d, "NaN: an empty cell",
                   "Sel kosong tampil sebagai NaN, artinya tidak ada nilai yang dicatat. isna mengubah setiap sel menjadi "
                   "True kalau kosong, False kalau terisi. sum menghitung True, karena True bernilai 1 dan False 0. Empat "
                   "sel, dua kosong, hasilnya 2. Di data asli, Customer ID kosong di 36.210 baris. Kenapa banyak pembeli "
                   "tidak punya ID?", seconds=70)
    vals = ["17850.0", "NaN", "13047.0", "NaN"]
    x0, by = 0.9, 2.0
    k.label(d, s, x0, by - 0.45, 2.2, 0.35, "Customer ID", size=16, bold=True)
    for i, v in enumerate(vals):
        nan = v == "NaN"
        k.chip(d, s, x0, by + i * 0.62, 2.2, 0.52, v, PEACH if nan else WHITE, NAVY, size=17, mono=True, line=SAND,
               name=f"v{i}")
        k.chip(d, s, x0 + 3.5, by + i * 0.62, 1.8, 0.52, str(nan), ORANGE if nan else SAND,
               WHITE if nan else NAVY, size=17, mono=True, name=f"b{i}")
    k.label(d, s, x0 + 2.25, by + 0.55, 1.2, 0.35, ".isna()", size=16, bold=True, color=ORANGE_TEXT, mono=True)
    k.arrow(d, s, x0 + 2.45, by + 0.98, 0.8, 0.32)
    k.label(d, s, x0 + 5.35, by + 0.55, 1.2, 0.35, ".sum()", size=16, bold=True, color=ORANGE_TEXT, mono=True)
    k.arrow(d, s, x0 + 5.55, by + 0.98, 0.8, 0.32)
    k.stop(d, s, x0 + 6.55, by + 0.62, 1.0, "2", NAVY, WHITE, size=32)
    k.code_card(d, s, 9.0, by, 3.73, ["sales.isna().sum()"],
                output=["...", "Description    304", "Customer ID  36210", "..."], size=15)
    muted(d, s, 5.6, "True = 1, False = 0")


def missing_choice(d):
    s, y = k.slide(d, "Keep, drop or fill?",
                   "Ada tiga pilihan untuk sel kosong: biarkan, buang barisnya, atau isi. Pertanyaannya yang menentukan. "
                   "Hari ini kita bertanya tentang produk dan uang, jadi baris tanpa Customer ID kita biarkan; kira-kira "
                   "sepertiga data. Kalau pertanyaannya tentang pembeli, baris itu dibuang. Hati-hati mengisi dengan nol: "
                   "harga kosong yang diisi nol terlihat seperti barang gratis.", seconds=65)
    opts = [("Keep", "(nothing)", "the question does not need it"),
            ("Drop", "dropna(subset=[...])", "the question needs it"),
            ("Fill", "fillna(0)", "a safe default exists")]
    xs, w = cols(3)
    for i, (head, code, when) in enumerate(opts):
        today = i == 0
        d.rect(s, xs[i], 2.05, w, 3.0, WHITE if today else SAND, line=ORANGE if today else None, name=f"o{i}")
        k.label(d, s, xs[i], 2.3, w, 0.55, head, size=28, bold=True, color=ORANGE_TEXT if today else NAVY)
        k.label(d, s, xs[i] + 0.2, 3.15, w - 0.4, 0.45, code, size=16, mono=True)
        k.label(d, s, xs[i] + 0.2, 3.95, w - 0.4, 0.7, when, size=16, color=MUTED, anchor="top")
    k.chip(d, s, xs[0] + w / 2 - 0.6, 1.8, 1.2, 0.42, "today", ORANGE, WHITE, size=15, bold=True, name="today")
    muted(d, s, 5.6, "The question decides.")


def mask(d):
    s, y = k.slide(d, "A condition asks every row",
                   "Kalau kita membandingkan satu kolom, pandas mengecek setiap baris sekaligus. Hasilnya kolom True dan "
                   "False, namanya boolean mask. Setiap negara ditanya: apakah sama dengan Germany? Di kanan, tanda-tanda "
                   "perbandingan. Ingat sesi satu: satu sama dengan menyimpan, dua sama dengan bertanya. Di data mentah ada "
                   "1.741 baris Jerman.", seconds=70)
    rows = ["United Kingdom", "Germany", "France", "Germany", "EIRE"]
    for i, c in enumerate(rows):
        de = c == "Germany"
        k.chip(d, s, M, 1.85 + i * 0.6, 2.6, 0.5, c, WHITE, NAVY, size=16, line=SAND, name=f"r{i}")
        k.chip(d, s, M + 4.25, 1.85 + i * 0.6, 1.7, 0.5, str(de), ORANGE if de else SAND, WHITE if de else NAVY,
               size=16, mono=True, name=f"m{i}")
    k.label(d, s, M + 2.6, 2.75, 1.65, 0.35, '== "Germany"', size=14, bold=True, color=ORANGE_TEXT, mono=True)
    k.arrow(d, s, M + 2.95, 3.2, 0.9, 0.32)
    signs = [("==", "equal"), ("!=", "not equal"), (">", "bigger"), (">=", "bigger or equal"), ("<", "smaller"),
             ("<=", "smaller or equal")]
    xs, w = cols(2, gap=0.2, w=5.5, x=7.23)
    for i, (sg, mean) in enumerate(signs):
        k.tile(d, s, xs[i % 2], 1.85 + (i // 2) * 1.0, w, 0.85, sg, mean, mono=True, head_size=20, sub_size=14,
               name=f"s{i}")
    k.code_card(d, s, centred(7.2), 5.15, 7.2, ['is_germany = sales["country"] == "Germany"'], size=16)


def filtering(d):
    s, y = k.slide(d, "df[mask] keeps the True rows",
                   "Masukkan mask ke dalam kurung siku, dan pandas hanya menyimpan baris yang True. Hasilnya tabel baru, "
                   "dan tabel sales yang asli tidak berubah. Di Excel, filter menyembunyikan baris di sheet yang sama; "
                   "di pandas kita dapat tabel baru dan tabel lama tetap aman. Kenapa itu bagus untuk analis?",
                   seconds=60)
    rows = [("United Kingdom", False), ("Germany", True), ("France", False), ("Germany", True), ("EIRE", False)]
    for i, (c, keep) in enumerate(rows):
        ry = 1.85 + i * 0.6
        k.chip(d, s, 1.2, ry, 2.6, 0.5, c, WHITE if keep else SAND, NAVY if keep else MUTED, size=16,
               line=SAND, name=f"r{i}")
        k.chip(d, s, 3.9, ry, 1.4, 0.5, str(keep), ORANGE if keep else SAND, WHITE if keep else MUTED, size=16,
               mono=True, name=f"k{i}")
    k.arrow(d, s, 5.85, 3.0, 1.2, 0.5, fill=ORANGE)
    k.label(d, s, 7.6, 1.5, 3.0, 0.35, "germany", size=16, bold=True, mono=True, color=ORANGE_TEXT, align="left")
    for i in range(2):
        k.chip(d, s, 7.6, 2.75 + i * 0.6, 2.6, 0.5, "Germany", WHITE, NAVY, size=16, line=ORANGE, name=f"g{i}")
    k.label(d, s, 7.6, 4.0, 4.5, 0.35, "sales stays the same", size=16, color=MUTED, align="left")
    k.code_card(d, s, centred(6.4), 5.05, 6.4, ["germany = sales[is_germany]", "germany.shape"],
                output=["(1741, 8)"], size=16)


def combine(d):
    s, y = k.slide(d, "Two conditions: &  |  ~",
                   "Untuk dua syarat, pakai simbol, bukan kata. Tanda dan berarti keduanya benar, garis tegak berarti "
                   "salah satu benar, tilde membalik True dan False. Setiap syarat masuk ke dalam kurung. Kalau memakai "
                   "kata and, Python memberi ValueError: the truth value of a Series is ambiguous. Artinya: pakai tanda "
                   "dan, dengan kurung.", seconds=70)
    syms = [("&", "both true", "(a > 0) & (b > 0)"), ("|", "at least one", "(a > 0) | (b > 0)"),
            ("~", "flip True/False", "~is_germany")]
    xs, w = cols(3)
    for i, (sym, mean, ex) in enumerate(syms):
        d.rect(s, xs[i], 1.8, w, 2.9, SAND, name=f"y{i}")
        k.label(d, s, xs[i], 1.95, w, 1.1, sym, size=66, bold=True, color=ORANGE_TEXT, mono=True)
        k.label(d, s, xs[i], 3.15, w, 0.45, mean, size=20, bold=True)
        k.label(d, s, xs[i] + 0.2, 3.75, w - 0.4, 0.45, ex, size=16, mono=True, color=MUTED)
    k.box(d, s, centred(8.2), 5.25, 8.2, "Words and / or  →  ValueError. Use symbols and brackets.", size=18)


def text_tools(d):
    s, y = k.slide(d, ".str asks questions about text",
                   "Untuk kolom teks, ada pintu bernama str. Setelah titik str kita bisa bertanya: apakah dimulai dengan "
                   "C, apa huruf pertamanya, apakah semuanya angka, apakah mengandung HEART. Hasilnya True atau False, "
                   "jadi bisa dipakai sebagai filter. Alat ini bisa disambung. str hanya bekerja di kolom teks; di kolom "
                   "angka muncul AttributeError.", seconds=70)
    rows = [("C541433", '.str.startswith("C")', "True"), ("85123A", ".str[0]", '"8"'),
            ("POST", ".str.isdigit()", "False"), ("HEART T-LIGHT", '.str.contains("HEART")', "True")]
    wv, wt, wr, a = 3.0, 4.2, 1.6, 0.6
    total = wv + wt + wr + 2 * (a + 0.3)
    x0 = centred(total)
    for i, (v, tool, res) in enumerate(rows):
        ry = 1.9 + i * 0.95
        k.chip(d, s, x0, ry, wv, 0.6, v, WHITE, NAVY, size=17, mono=True, line=SAND, name=f"v{i}")
        k.arrow(d, s, x0 + wv + 0.15, ry + 0.17, a, 0.26)
        k.chip(d, s, x0 + wv + a + 0.3, ry, wt, 0.6, tool, NAVY, CODE_INK, size=16, mono=True, name=f"t{i}")
        k.arrow(d, s, x0 + wv + wt + a + 0.45, ry + 0.17, a, 0.26)
        k.chip(d, s, x0 + wv + wt + 2 * a + 0.6, ry, wr, 0.6, res, PEACH, NAVY, size=17, mono=True, name=f"r{i}")
    muted(d, s, 5.9, "Text columns only. Tools can be chained.")


def rules(d):
    s, y = k.slide(d, "Six cleaning rules",
                   "Ini enam aturan pembersihan kita. Duplikat menghitung uang dua kali. Invoice berawalan C berarti "
                   "dibatalkan. Quantity nol atau negatif adalah retur atau koreksi stok. Harga nol adalah barang gratis "
                   "atau penyesuaian. Kode seperti POST dan DOT adalah ongkos kirim dan biaya, bukan produk. Dan satu "
                   "pesanan raksasa yang dibatalkan. Setiap baris yang dibuang harus punya alasan.", seconds=90)
    items = [("Duplicates", "same row twice"), ("Cancelled", "invoice starts with C"),
             ("Quantity 0 or less", "returns, stock fixes"), ("Price 0 or less", "free items, adjustments"),
             ("Not a product", "POST, DOT, M"), ("Giant order", "cancelled 16 minutes later")]
    xs, w = cols(3)
    for i, (head, sub) in enumerate(items):
        x, ty = xs[i % 3], 1.8 + (i // 3) * 2.2
        d.rect(s, x, ty, w, 1.95, SAND, name=f"u{i}")
        k.stop(d, s, x + 0.3, ty + 0.3, 0.52, str(i + 1), NAVY, WHITE, size=17)
        k.label(d, s, x + 0.3, ty + 0.98, w - 0.5, 0.42, head, size=20, bold=True, align="left", name=f"uh{i}")
        k.label(d, s, x + 0.3, ty + 1.42, w - 0.5, 0.36, sub, size=16, color=MUTED, align="left", name=f"us{i}")


def cleaning_log(d):
    s, y = k.slide(d, "The cleaning log",
                   "Log pembersihan mencatat berapa baris yang tersisa setelah setiap langkah. Kalau satu angka terlihat "
                   "aneh, kita tahu langkah mana yang dicek. Batang oranye menunjukkan berapa baris yang dibuang: paling "
                   "banyak invoice yang dibatalkan, paling sedikit hanya satu baris. Total 3.877 baris keluar. Di notebook "
                   "kamu mengisi log ini sendiri.", seconds=70)
    top = 2.0
    k.big_number(d, s, M, top + 1.2, 2.7, "105,335", "raw rows", color=NAVY, size=44)
    biggest = max(n for _, n in LOG)
    for i, (lab, n) in enumerate(LOG):
        ry = top + i * 0.66
        k.label(d, s, 3.45, ry, 2.5, 0.42, lab, size=18, align="left", name=f"st{i}")
        w = max(0.06, 2.4 * n / biggest)
        d.rect(s, 6.05, ry + 0.05, w, 0.32, ORANGE, rounded=False, name=f"bar{i}")
        k.label(d, s, 6.15 + w, ry, 1.3, 0.42, f"−{n:,}", size=18, bold=True, color=ORANGE_TEXT, align="left",
                name=f"nm{i}")
    k.big_number(d, s, 10.05, top + 1.2, 2.7, "101,458", "clean rows", size=44)


def new_table(d):
    s, y = k.slide(d, "A filter makes a new table",
                   "Setiap filter membuat tabel baru. Simpan hasilnya ke nama, misalnya sales_clean, supaya tidak hilang. "
                   "Jalankan sel dari atas ke bawah; kalau sel filter dijalankan dua kali, filternya berjalan dua kali. "
                   "Sebelum menambah kolom ke tabel hasil filter, buat salinan dengan copy, seperti Save As. Tanpa copy, "
                   "pandas bisa memberi SettingWithCopyWarning. Menurutmu, apa yang terjadi kalau hasilnya tidak "
                   "disimpan?", seconds=70)
    tw, gw = 2.9, 1.55
    x0 = centred(3 * tw + 2 * gw)
    xb, xc = x0 + tw + gw, x0 + 2 * (tw + gw)
    k.tile(d, s, x0, 1.9, tw, 1.4, "sales", "105,335 rows", mono=True, head_size=22, name="a")
    k.arrow(d, s, x0 + tw + 0.2, 2.4, gw - 0.4, 0.42, fill=ORANGE)
    k.label(d, s, x0 + tw, 2.9, gw, 0.35, "filter", size=15, bold=True, color=ORANGE_TEXT)
    k.tile(d, s, xb, 1.9, tw, 1.4, "sales_clean", "fewer rows", mono=True, head_size=22, fill=NAVY,
           head_color=WHITE, sub_color="C9D3DE", name="b")
    k.arrow(d, s, xb + tw + 0.2, 2.4, gw - 0.4, 0.42, fill=ORANGE)
    k.label(d, s, xb + tw, 2.9, gw, 0.35, ".copy()", size=15, bold=True, color=ORANGE_TEXT, mono=True)
    k.tile(d, s, xc, 1.9, tw, 1.4, "Save As", "safe to change", head_size=22, fill=WHITE, line=ORANGE, name="c")
    k.code_card(d, s, centred(7.0), 3.9, 7.0, ["sales_clean = sales_clean[mask]", "sales_clean = sales_clean.copy()"],
                size=17)
    muted(d, s, 5.65, "Run cells from top to bottom.")


def new_columns(d):
    s, y = k.slide(d, "A new column, every row at once",
                   "Kolom baru dibuat dengan satu baris kode: nama kolom di kurung siku, sama dengan, lalu rumusnya. "
                   "pandas menghitung semua baris sekaligus, tanpa drag ke bawah seperti di Excel. Tapi kolom ini tidak "
                   "otomatis diperbarui; kalau data berubah, jalankan sel lagi. Ingat sesi satu: 6 kali 2,55 menjadi "
                   "15.299999999999999, jadi uang dibulatkan di akhir.", seconds=70)
    k.code_card(d, s, centred(7.6), 1.8, 7.6, ['df["revenue"] = df["quantity"] * df["price"]'], size=17)
    heads = ["quantity", "price", "revenue"]
    rows = [("6", "2.55", "15.30"), ("6", "3.39", "20.34"), ("24", "3.75", "90.00")]
    cw, sym = 2.4, 0.7
    x0 = centred(3 * cw + 2 * sym)
    for j, h in enumerate(heads):
        x = x0 + j * (cw + sym)
        k.chip(d, s, x, 3.05, cw, 0.55, h, ORANGE if j == 2 else NAVY, WHITE, size=17, mono=True, name=f"h{j}")
        for i, row in enumerate(rows):
            k.chip(d, s, x, 3.7 + i * 0.6, cw, 0.5, row[j], PEACH if j == 2 else WHITE, NAVY, size=17, mono=True,
                   line=SAND, name=f"c{i}{j}")
    for j, sy in enumerate(["×", "="]):
        k.label(d, s, x0 + cw + j * (cw + sym), 4.2, sym, 0.6, sy, size=32, bold=True, color=MUTED)
    muted(d, s, 5.85, "No drag-down. No auto-update.")


def dates(d):
    s, y = k.slide(d, "Text becomes a real date",
                   "Setelah read_csv, tanggal masih teks. pd.to_datetime mengubahnya menjadi tanggal sungguhan. Lalu titik "
                   "dt membuka alat tanggal, sama seperti titik str membuka alat teks. Dari satu tanggal kita bisa ambil "
                   "tahun, bulan, nama hari, atau periode bulan. to_period M menyimpan tahun dan bulan bersama. Kenapa "
                   "bulan tanpa tahun bisa menyesatkan?", seconds=70)
    k.code_card(d, s, centred(9.0), 1.75, 9.0, ['sales["invoice_date"] = pd.to_datetime(sales["invoice_date"])'],
                size=16)
    k.chip(d, s, M + 0.3, 3.85, 3.4, 0.75, "2010-12-07 10:15", ORANGE, WHITE, size=18, mono=True, bold=True,
           name="date")
    branch = [(".dt.year", "2010"), (".dt.month", "12"), (".dt.day_name()", "Tuesday"),
              ('.dt.to_period("M")', "2010-12")]
    for i, (tool, res) in enumerate(branch):
        ry = 3.0 + i * 0.72
        d.line(s, M + 3.7, 4.22, 5.1, ry + 0.27, color=SKY, width=1.5)
        k.chip(d, s, 5.1, ry, 4.1, 0.55, tool, NAVY, CODE_INK, size=16, mono=True, name=f"t{i}")
        k.chip(d, s, 9.4, ry, 2.4, 0.55, res, WHITE, NAVY, size=17, mono=True, line=SAND, name=f"r{i}")


def case_study(d):
    s, y = k.slide(d, "The giant order",
                   "Ini contoh kerja detektif. Setelah membuat revenue dan mengurutkan, baris teratas adalah invoice "
                   "541431: 74.215 toples kali 1,04 pound, jadi 77.183,60 pounds. Kita cari invoice C dengan nomor yang "
                   "hampir sama. Pelanggan sama, produk sama, jumlah sama, 16 menit kemudian. Jadi penjualan ini tidak "
                   "pernah terjadi. Apa pelajaran untuk analis?", seconds=80)
    x0 = centred(3.0 + 0.6 + 2.6 + 0.6 + 3.5)
    k.chip(d, s, x0, 1.9, 3.0, 0.95, "74,215 jars", SAND, NAVY, size=24, bold=True, name="q")
    k.label(d, s, x0 + 3.0, 1.9, 0.6, 0.95, "×", size=34, bold=True, color=MUTED)
    k.chip(d, s, x0 + 3.6, 1.9, 2.6, 0.95, "£1.04 each", SAND, NAVY, size=24, bold=True, name="p")
    k.label(d, s, x0 + 6.2, 1.9, 0.6, 0.95, "=", size=34, bold=True, color=MUTED)
    k.chip(d, s, x0 + 6.8, 1.9, 3.5, 0.95, "£77,183.60", ORANGE, WHITE, size=28, bold=True, name="r")
    rec = [("541431 ", "+74,215 jars", "10:01", WHITE, NAVY), ("C541433", "−74,215 jars", "10:17", PEACH, ORANGE_TEXT)]
    for i, (inv, qty, tm, f, c) in enumerate(rec):
        ry = 3.45 + i * 0.85
        k.chip(d, s, x0, ry, 10.3, 0.7, f"{inv}     {qty}     18 Jan 2011, {tm}", f, c, size=18, mono=True,
               line=SAND, name=f"rc{i}")
    muted(d, s, 5.4, "Same customer, same product, 16 minutes later. The sale never happened.")


def saving(d):
    s, y = k.slide(d, "Save to a file, or lose it",
                   "to_csv menyimpan tabel ke file. index False berarti label baris tidak ditulis sebagai kolom tambahan. "
                   "Notebook lupa semua variabel kalau kernel di-restart; hanya file yang tetap ada. Jadi simpan tabel "
                   "bersih di folder work, supaya sesi empat bisa mulai dari situ.", seconds=55)
    x0 = centred(4.2 * 2 + 2.2)
    k.tile(d, s, x0, 1.95, 4.2, 1.6, "Notebook memory", "forgets on restart", head_size=24, name="a")
    k.arrow(d, s, x0 + 4.45, 2.55, 1.7, 0.45, fill=ORANGE)
    k.label(d, s, x0 + 4.2, 3.05, 2.2, 0.35, "to_csv", size=16, bold=True, color=ORANGE_TEXT, mono=True)
    k.tile(d, s, x0 + 6.4, 1.95, 4.2, 1.6, "work folder", "stays", head_size=24, fill=NAVY, head_color=WHITE,
           sub_color="C9D3DE", name="b")
    k.code_card(d, s, centred(9.4), 4.2, 9.4,
                ['sales_clean.to_csv("../../work/sales_clean.csv", index=False)'], size=16)
    muted(d, s, 5.55, "index=False: no extra column of row labels")


def piles(d):
    s, y = k.slide(d, "groupby sorts receipts into piles",
                   "Sekarang bagian kedua: mencari produk bintang. groupby seperti memilah struk ke beberapa tumpukan, "
                   "satu tumpukan per produk, lalu menjumlahkan setiap tumpukan. Di Excel, ini PivotTable. Baris dengan "
                   "kode yang sama masuk ke tumpukan yang sama. Hasilnya satu baris per produk.", seconds=60)
    rows = [("85123A", "15.30"), ("71053", "20.34"), ("85123A", "15.30"), ("71053", "20.34")]
    for i, (code, rev) in enumerate(rows):
        hot = code == "85123A"
        k.chip(d, s, 1.0, 1.85 + i * 0.62, 2.0, 0.5, code, PEACH if hot else WHITE, NAVY, size=16, mono=True,
               line=SAND, name=f"c{i}")
        k.chip(d, s, 3.1, 1.85 + i * 0.62, 1.6, 0.5, rev, WHITE, NAVY, size=16, mono=True, line=SAND, name=f"r{i}")
    k.arrow(d, s, 5.1, 3.0, 1.2, 0.45, fill=ORANGE)
    k.label(d, s, 4.9, 3.5, 1.6, 0.35, "groupby", size=15, bold=True, color=ORANGE_TEXT, mono=True)
    for i, (code, total, n) in enumerate([("85123A", "30.60", "2 rows"), ("71053", "40.68", "2 rows")]):
        ry = 2.2 + i * 1.3
        k.chip(d, s, 6.8, ry, 2.2, 0.9, code, PEACH if i == 0 else SAND, NAVY, size=20, mono=True, bold=True,
               name=f"p{i}")
        k.chip(d, s, 9.1, ry, 1.8, 0.9, total, NAVY, WHITE, size=20, mono=True, bold=True, name=f"t{i}")
        k.label(d, s, 11.0, ry, 1.7, 0.9, n, size=16, color=MUTED, align="left", name=f"n{i}")
    muted(d, s, 5.55, "Like a PivotTable: rows = stock_code, values = sum of revenue")


def anatomy(d):
    s, y = k.slide(d, "Read a groupby from left to right",
                   "Baca groupby dari kiri ke kanan. Tabelnya, lalu kelompokkan per stock_code, lalu ambil kolom revenue, "
                   "lalu jumlahkan. Empat bagian, satu baris. Kalau ganti sum dengan mean atau count, kamu dapat "
                   "rata-rata atau jumlah baris per produk.", seconds=55)
    parts = [("sales_clean", "the table"), ('.groupby("stock_code")', "the piles"), ('["revenue"]', "the column"),
             (".sum()", "add each pile")]
    ws = [2.5, 4.3, 2.3, 1.4]
    x = centred(sum(ws) + 0.1 * 3)
    for i, ((p, lab), w) in enumerate(zip(parts, ws, strict=False)):
        k.chip(d, s, x, 2.0, w, 0.75, p, ORANGE if i == 1 else NAVY, WHITE if i == 1 else CODE_INK, size=17,
               mono=True, name=f"p{i}")
        k.label(d, s, x, 2.85, w, 0.35, lab, size=15, color=MUTED, name=f"pl{i}")
        x += w + 0.1
    xs, w = cols(3, gap=0.3, w=9.0, x=centred(9.0))
    for x, (code, mean) in zip(xs, [(".sum()", "total"), (".mean()", "average"), (".count()", "how many rows")], strict=False):
        k.tile(d, s, x, 3.9, w, 1.2, code, mean, mono=True, head_size=20, name="agg")


def reset(d):
    s, y = k.slide(d, "reset_index makes a normal table",
                   "Hasil groupby punya label baris, yaitu stock_code, bukan kolom biasa. Itu Series. reset_index "
                   "mengubahnya kembali menjadi tabel biasa dengan dua kolom. Setelah itu kamu bisa menambah kolom baru. "
                   "Kalau lupa, product_value revenue memberi KeyError.", seconds=55)
    k.label(d, s, 1.4, 1.75, 4.0, 0.4, "Series", size=18, bold=True, color=MUTED)
    for i, (c, r) in enumerate([("22423", "51504.85"), ("85123A", "30780.98"), ("79321", "17013.92")]):
        ry = 2.25 + i * 0.6
        k.chip(d, s, 1.4, ry, 1.7, 0.5, c, SKY, NAVY, size=16, mono=True, bold=True, name=f"si{i}")
        k.chip(d, s, 3.2, ry, 2.2, 0.5, r, WHITE, NAVY, size=16, mono=True, line=SAND, name=f"sv{i}")
    k.arrow(d, s, 5.8, 2.75, 1.4, 0.45, fill=ORANGE)
    k.label(d, s, 5.6, 3.25, 1.8, 0.35, "reset_index()", size=14, bold=True, color=ORANGE_TEXT, mono=True)
    k.label(d, s, 7.6, 1.75, 4.6, 0.4, "a normal table", size=18, bold=True, color=ORANGE_TEXT)
    k.chip(d, s, 7.6, 2.25, 2.2, 0.5, "stock_code", NAVY, WHITE, size=15, mono=True, name="h0")
    k.chip(d, s, 9.9, 2.25, 2.2, 0.5, "revenue", NAVY, WHITE, size=15, mono=True, name="h1")
    for i, (c, r) in enumerate([("22423", "51504.85"), ("85123A", "30780.98"), ("79321", "17013.92")]):
        ry = 2.85 + i * 0.6
        k.chip(d, s, 7.6, ry, 2.2, 0.5, c, WHITE, NAVY, size=16, mono=True, line=SAND, name=f"ti{i}")
        k.chip(d, s, 9.9, ry, 2.2, 0.5, r, WHITE, NAVY, size=16, mono=True, line=SAND, name=f"tv{i}")
    k.code_card(d, s, centred(8.0), 4.95, 8.0, ["product_value = revenue_by_product.reset_index()"], size=17)


def running(d):
    s, y = k.slide(d, "cumsum is a running total",
                   "cumsum adalah total berjalan, seperti gulungan struk kasir yang terus menambah. Di Excel, SUM dengan "
                   "dolar di awal, ditarik ke bawah. Setiap baris berisi jumlah semua baris sampai di situ. Syaratnya: "
                   "urutkan dulu dari terbesar. Lalu bagi dengan total revenue untuk mendapat cumulative share.",
                   seconds=60)
    vals = [("51504.85", "51504.85"), ("30780.98", "82285.83"), ("17013.92", "99299.75")]
    x0 = centred(3.0 + 1.5 + 3.4)
    k.label(d, s, x0, 1.75, 3.0, 0.4, "revenue", size=17, bold=True, mono=True)
    k.label(d, s, x0 + 4.5, 1.75, 3.4, 0.4, "running total", size=17, bold=True, mono=True, color=ORANGE_TEXT)
    for i, (v, c) in enumerate(vals):
        ry = 2.25 + i * 0.7
        k.chip(d, s, x0, ry, 3.0, 0.56, v, WHITE, NAVY, size=18, mono=True, line=SAND, name=f"v{i}")
        k.arrow(d, s, x0 + 3.3, ry + 0.15, 0.9, 0.26)
        k.chip(d, s, x0 + 4.5, ry, 3.4, 0.56, c, PEACH if i == 2 else SAND, NAVY, size=18, mono=True, name=f"c{i}")
    k.box(d, s, centred(6.4), 4.6, 6.4, "Sort first, then cumsum.", size=19)
    muted(d, s, 5.55, "Like =SUM($B$2:B2) dragged down")


def abc(d):
    s, y = k.slide(d, "ABC: three classes of product",
                   "Analisis ABC membagi produk menjadi tiga kelas. A: produk yang membawa 80 persen pertama revenue. B: "
                   "15 persen berikutnya, sampai 95. C: sisanya. Angka 80 dan 95 adalah kebiasaan di dunia inventory, "
                   "bukan hukum. Datamu sendiri yang menentukan seberapa curam kurvanya.", seconds=60)
    cards = [("A", "up to 80%", "watch closely"), ("B", "80% to 95%", "check often"), ("C", "the rest", "keep simple")]
    xs, w = cols(3)
    for i, (cls, rng, act) in enumerate(cards):
        d.rect(s, xs[i], 1.8, w, 3.0, NAVY if i == 0 else SAND, name=f"k{i}")
        k.label(d, s, xs[i], 1.95, w, 1.1, cls, size=66, bold=True, color=ORANGE if i == 0 else ORANGE_TEXT)
        k.label(d, s, xs[i], 3.15, w, 0.45, rng, size=20, bold=True, color=WHITE if i == 0 else NAVY)
        k.label(d, s, xs[i], 3.75, w, 0.45, act, size=17, color="C9D3DE" if i == 0 else MUTED)
    muted(d, s, 5.4, "80 and 95 are a habit, not a law.")


def apply_rule(d):
    s, y = k.slide(d, "apply runs your rule on every row",
                   "Aturan ABC kita tulis sebagai function, persis seperti order_size di sesi dua. Lalu apply "
                   "menjalankan function itu di setiap baris kolom, seperti menarik rumus ke bawah di Excel. Tanpa loop. "
                   "Kita pakai function bernama, bukan lambda, supaya aturannya mudah dibaca. Jadi ini aturan yang sama dengan sesi dua, dan kamu sudah bisa menulisnya.", seconds=60)
    k.code_card(d, s, M + 0.3, 1.8, 5.8, ["def abc_class(share):", "    if share <= 0.80:", '        return "A"',
                                          "    elif share <= 0.95:", '        return "B"', "    else:",
                                          '        return "C"'], size=16)
    rows = [("0.03", "A"), ("0.90", "B"), ("0.99", "C")]
    k.label(d, s, 7.3, 1.75, 5.4, 0.4, ".apply(abc_class)", size=18, bold=True, mono=True, color=ORANGE_TEXT)
    for i, (sh, cls) in enumerate(rows):
        ry = 2.35 + i * 0.85
        k.chip(d, s, 7.6, ry, 2.0, 0.65, sh, WHITE, NAVY, size=18, mono=True, line=SAND, name=f"s{i}")
        k.arrow(d, s, 9.8, ry + 0.18, 0.8, 0.3, fill=ORANGE)
        k.chip(d, s, 10.8, ry, 1.6, 0.65, cls, ORANGE if i == 0 else NAVY, WHITE, size=20, bold=True, name=f"c{i}")
    muted(d, s, 5.6, "Your Session 2 rule, on every row")


def finding(d):
    s, y = k.slide(d, "About 1 in 5 products bring 80% of the money",
                   "Ini temuannya. 671 dari 3.066 produk, sekitar satu dari lima, membawa 80 persen revenue. Lihat "
                   "grafiknya: kelas C punya lebih dari separuh produk, tapi hanya lima persen uang. Untuk manajer: "
                   "jaga stok kelas A, dan pertanyakan apakah semua produk C perlu disimpan. Bagaimana kamu "
                   "mengatakannya dalam satu kalimat?", seconds=80)
    k.big_number(d, s, M, 2.1, 4.2, "21.9%", "of products", size=54)
    k.big_number(d, s, M, 3.85, 4.2, "80.0%", "of revenue", color=NAVY, size=54)
    chart = d.bar_chart(s, 5.2, 1.6, 7.53, 4.7, ["Class A", "Class B", "Class C"],
                        {"Share of products (%)": [c[2] for c in ABC], "Share of revenue (%)": [c[3] for c in ABC]},
                        colors=[SKY, ORANGE], legend=True, number_format="0.0", gap=60)
    chart.value_axis.visible = False
    chart.value_axis.has_major_gridlines = False


def cold_test(d):
    s, y = k.slide(d, "Cold test: 20 minutes",
                   "Di akhir sesi ini ada cold test. Dua puluh menit, catatan dan notebook boleh dipakai, dan saya diam. "
                   "Ada empat poin: kodenya jalan, angkanya benar, namanya jelas, dan satu kalimat menjelaskan artinya. "
                   "Tidak ada yang perlu dihafal; yang dinilai cara kamu berpikir.", seconds=50)
    items = [("It runs", "top to bottom"), ("Right numbers", "within 0.01"), ("Clear names", "says what it holds"),
             ("One sentence", "what it means")]
    xs, w = cols(4)
    for i, (head, sub) in enumerate(items):
        k.tile(d, s, xs[i], 1.9, w, 2.0, head, sub, head_size=22, name=f"t{i}")
        k.stop(d, s, xs[i] + w / 2 - 0.3, 1.6, 0.6, "1", ORANGE, WHITE, size=18)
    k.box(d, s, centred(7.4), 4.6, 7.4, "Notes allowed. The teacher stays silent.", size=18)


def now_in_code(d):
    s, y = k.slide(d, "Now in VS Code",
                   "Sekarang kita pindah ke notebook s3_cleaning_groupby_abc. Kita bersihkan data dan simpan "
                   "sales_clean.csv, lalu hitung groupby dan ABC serta simpan product_value.csv, lalu cold test. Siap?",
                   seconds=35)
    k.ladder(d, s, M, 1.85, 8.0, 3.6, [("Predict", 2), ("Fill in", 4), ("Fix it", 2), ("Write it", 4),
                                       ("Cold test", 1)])
    d.text(s, 9.3, 1.9, 3.43, 4.2,
           [{"text": "Notebook", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "s3_cleaning_groupby_abc", "after": 14},
            {"text": "Save", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "sales_clean.csv, product_value.csv", "after": 14},
            {"text": "Recall", "bold": True, "color": ORANGE_TEXT, "size": 16},
            {"text": "Tue 1, Wed 2 Dec"}],
           size=20, color=NAVY, name="side")


def thanks(d):
    k.thanks_next(d, "Terima kasih untuk hari ini. Kamu sudah membersihkan seratus ribu baris data asli, menemukan "
                     "produk bintang dengan ABC, dan menyelesaikan cold test. Titik tiga selesai. Berikutnya titik empat "
                     "hari Kamis: merge, grafik, SQL, Power BI, dan rencana proyekmu. Jangan lupa recall Selasa dan Rabu.")


def build():
    d = k.lecture_deck(3)
    for make in (cover, goals, dataframe, read_file, look_first, dtypes, rename, missing, missing_choice, mask,
                 filtering, combine, text_tools, rules, cleaning_log, new_table, new_columns, dates, case_study,
                 saving, piles, anatomy, reset, running, abc, apply_rule, finding, cold_test, now_in_code, thanks):
        make(d)
    k.save(d, OUT)


if __name__ == "__main__":
    build()
