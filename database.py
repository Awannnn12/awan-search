import sqlite3

conn = sqlite3.connect("edinburgh.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS info(
id INTEGER PRIMARY KEY AUTOINCREMENT,
keyword TEXT,
title TEXT,
content TEXT
)
""")

data = [

("mata uang","Mata Uang yang Digunakan di Edinburgh",

"""Mata uang yang digunakan di kota Edinburgh adalah Pound Sterling (£),
yang merupakan mata uang resmi dari United Kingdom. Karena Edinburgh
merupakan ibu kota dari Scotland yang merupakan bagian dari United Kingdom,
seluruh aktivitas ekonomi di kota ini menggunakan mata uang yang sama
dengan wilayah Inggris lainnya seperti London, Manchester, dan Birmingham.

Pound Sterling adalah salah satu mata uang tertua di dunia yang masih
digunakan hingga saat ini. Mata uang ini memiliki simbol £ dan sering
disingkat sebagai GBP yang merupakan singkatan dari Great British Pound.

Dalam kehidupan sehari-hari di Edinburgh, masyarakat menggunakan uang
tunai dalam bentuk koin dan uang kertas, tetapi saat ini metode pembayaran
digital juga sangat populer. Banyak toko, restoran, supermarket, dan
transportasi umum menerima pembayaran menggunakan kartu debit, kartu
kredit, serta sistem pembayaran digital seperti Apple Pay dan Google Pay.

Edinburgh juga merupakan salah satu pusat keuangan penting di Inggris.
Banyak bank internasional, perusahaan investasi, dan lembaga keuangan
besar memiliki kantor di kota ini. Hal ini membuat sektor keuangan menjadi
salah satu penyumbang terbesar bagi ekonomi kota Edinburgh.

Karena posisinya sebagai pusat keuangan dan bisnis, transaksi ekonomi di
Edinburgh tidak hanya terjadi secara lokal tetapi juga secara internasional.
Banyak perusahaan global yang menjalankan aktivitas bisnis mereka dari kota ini."""),



("sejarah","Sejarah Kota Edinburgh",

"""Sejarah kota Edinburgh sangat panjang dan kaya, menjadikannya salah satu
kota bersejarah paling penting di Eropa. Kota ini telah dihuni oleh manusia
selama lebih dari seribu tahun dan memiliki banyak peninggalan sejarah yang
masih dapat dilihat hingga sekarang.

Awal mula perkembangan kota Edinburgh dimulai sekitar abad ke-7 ketika
sebuah benteng didirikan di atas batu vulkanik yang dikenal sebagai Castle Rock.
Benteng ini kemudian berkembang menjadi Edinburgh Castle yang saat ini
menjadi salah satu landmark paling terkenal di kota tersebut.

Pada masa abad pertengahan, Edinburgh berkembang menjadi pusat
pemerintahan dan perdagangan di Scotland. Kota ini memiliki jalan utama
yang terkenal bernama Royal Mile yang menghubungkan Edinburgh Castle
dengan Holyrood Palace, kediaman resmi raja atau ratu ketika berada di Scotland.

Selama berabad-abad, Edinburgh memainkan peran penting dalam berbagai
peristiwa politik dan budaya di Scotland. Kota ini juga menjadi pusat
gerakan intelektual yang dikenal sebagai Scottish Enlightenment pada abad
ke-18. Pada periode ini, banyak ilmuwan, filsuf, dan penulis terkenal
muncul dari kota Edinburgh.

Tokoh-tokoh penting seperti David Hume dan Adam Smith memiliki hubungan
erat dengan kota ini. Pemikiran mereka memberikan kontribusi besar bagi
perkembangan ilmu pengetahuan, ekonomi, dan filsafat modern.

Hingga saat ini, Edinburgh masih mempertahankan banyak bangunan
bersejarahnya. Kawasan Old Town dan New Town bahkan telah ditetapkan
sebagai Situs Warisan Dunia oleh UNESCO karena nilai sejarah dan
arsitekturnya yang luar biasa."""),



("populasi","Populasi Kota Edinburgh",

"""Edinburgh merupakan salah satu kota terbesar di Scotland dan memiliki
jumlah penduduk yang cukup besar. Berdasarkan berbagai estimasi statistik
terbaru, populasi kota ini diperkirakan mencapai lebih dari 550.000 orang.

Selain penduduk lokal yang berasal dari Scotland, Edinburgh juga memiliki
populasi internasional yang cukup besar. Banyak orang dari berbagai negara
datang ke kota ini untuk bekerja, belajar, ataupun menetap secara permanen.

Kehadiran mahasiswa internasional merupakan salah satu faktor utama yang
membuat populasi kota ini sangat beragam. Universitas-universitas terkenal
di Edinburgh menarik mahasiswa dari seluruh dunia, termasuk dari Eropa,
Asia, Amerika, dan Afrika.

Populasi kota ini juga terus berkembang seiring dengan pertumbuhan
ekonomi dan sektor teknologi yang semakin maju. Banyak perusahaan
internasional membuka kantor di Edinburgh, sehingga menarik tenaga
kerja profesional dari berbagai negara.

Keragaman budaya yang dihasilkan dari populasi internasional ini membuat
Edinburgh menjadi kota yang sangat dinamis dan kosmopolitan. Berbagai
festival budaya, restoran internasional, serta kegiatan seni dapat
ditemukan dengan mudah di kota ini."""),



("universitas","Universitas di Edinburgh",

"""Edinburgh dikenal sebagai salah satu kota pendidikan paling penting
di United Kingdom. Kota ini memiliki beberapa universitas terkenal yang
menarik mahasiswa dari seluruh dunia.

University of Edinburgh adalah salah satu universitas paling bergengsi
di dunia dan didirikan pada tahun 1582. Universitas ini termasuk dalam
kelompok universitas riset terkemuka dan memiliki reputasi internasional
dalam berbagai bidang seperti kedokteran, sains, teknologi, dan humaniora.

Selain University of Edinburgh, terdapat juga Heriot-Watt University
yang terkenal dalam bidang teknik, bisnis, dan teknologi. Universitas ini
memiliki kampus modern dan menjalin kerja sama dengan banyak perusahaan
internasional.

Edinburgh Napier University juga merupakan institusi pendidikan tinggi
yang penting di kota ini. Universitas ini dikenal karena pendekatannya
yang praktis dalam pendidikan serta hubungan yang kuat dengan industri.

Keberadaan universitas-universitas tersebut menjadikan Edinburgh sebagai
pusat penelitian dan inovasi. Banyak proyek penelitian penting dilakukan
di kota ini, mulai dari teknologi kecerdasan buatan hingga ilmu
kedokteran modern."""),



("wisata","Pariwisata di Edinburgh",

"""Edinburgh merupakan salah satu destinasi wisata paling populer di Eropa.
Setiap tahun jutaan wisatawan dari berbagai negara datang ke kota ini
untuk menikmati keindahan arsitektur, sejarah, dan budayanya.

Salah satu tempat wisata paling terkenal adalah Edinburgh Castle yang
berdiri megah di atas Castle Rock. Benteng ini menawarkan pemandangan
indah seluruh kota dan menyimpan banyak artefak sejarah penting.

Royal Mile juga merupakan kawasan wisata yang sangat populer. Jalan
bersejarah ini dipenuhi oleh toko suvenir, restoran tradisional,
museum, dan bangunan bersejarah.

Arthur's Seat adalah sebuah bukit vulkanik yang terletak di Holyrood Park.
Tempat ini sangat populer bagi wisatawan yang ingin menikmati pemandangan
alam serta panorama kota Edinburgh dari ketinggian.

Selain itu, kota ini juga terkenal dengan festival seni terbesar di dunia
yaitu Edinburgh Festival Fringe yang menarik ribuan seniman dan
pengunjung setiap tahun."""),

]

c.executemany("INSERT INTO info(keyword,title,content) VALUES (?,?,?)",data)

conn.commit()
conn.close()

print("Database Edinburgh berhasil dibuat dengan informasi panjang.")