# Test Case ? Oyen Tembus PTN (Onboarding, Exercise & Premium)

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN (`ai.oyentembusptn.app`, v1.0.0 / `versionCode=7`) |
| **Cakupan Modul** | 1. **Onboarding, Login & Sign Up** (`TC-LOG`, `TC-SGN` ? 21 TC)<br>2. **Exercise** (`TC-EXC` ? 50 TC)<br>3. **Premium** (`TC-PRM` ? 27 TC) |
| **Fokus Pengujian** | Functional, Access Control, Monetization, Entitlement Gating, Scoring & Resilience ? Positive, Negative, Boundary & Edge Case |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 & Daftar Test Case Manual QA |
| **Total Test Case** | **98 Test Case** (`40 Positive` \| `33 Negative` \| `12 Boundary` \| `13 Edge Case`) |
| **Progres Eksekusi Keseluruhan** | **18 Pass** \| **10 Fail** \| **33 Evidence Attached** \| **37 Not Executed** |
| **Relasi Dokumen Bug** | [BUG_REPORT_OYEN_TEMBUS_PTN.md](./BUG_REPORT_OYEN_TEMBUS_PTN.md) (`BUG-01` s.d. `BUG-32`) |
| **Status Dokumen** | In Progress |

---

## Ringkasan Eksekutif per Modul

| No | Modul | Kode TC | Total | Pass | Fail | Evidence Attached | Not Executed |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | [Onboarding, Login & Sign Up](#bagian-1--modul-onboarding-login--sign-up) | `TC-LOG`, `TC-SGN` | **21** | 11 | 6 | 4 | 0 |
| 2 | [Exercise](#bagian-2--modul-exercise) | `TC-EXC` | **50** | 4 | 2 | 14 | 30 |
| 3 | [Premium](#bagian-3--modul-premium) | `TC-PRM` | **27** | 3 | 2 | 15 | 7 |
| | **Total Keseluruhan** | | **98** | **18** | **10** | **33** | **37** |

---

## Bagian 1 ? Modul Onboarding, Login & Sign Up

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Login (`TC-LOG`) & Sign Up / Onboarding (`TC-SGN`) |
| **Fokus Pengujian** | Functional Testing — Positive & Negative |
| **Sumber Acuan** | Daftar Test Case Manual QA & PRD `OyenTembusPTN.pdf` Version 1.0 (§4.2–§4.4, §5.1–§5.9, HOME §2 & §4.1–§4.5) |
| **Total Test Case** | **21 Test Case** (2 TC Login + 19 TC Sign Up / Onboarding — 10 Positive, 11 Negative) |
| **Progres Eksekusi** | **11 Pass** \| **6 Fail** \| **4 Evidence Attached** *(konfirmasi status `TC-LOG-01`, `TC-LOG-02`, `TC-SGN-16`, `TC-SGN-17`)* \| **0 Not Executed** |
| **Status Dokumen** | In Progress |

---

## 1.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Login (2 Test Case)

| TC ID | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-LOG-01` | Berhasil login dengan akun Gmail yang pernah terdaftar | Positive | High | §4.2, §4.4 (hlm. 4–5) | `Evidence Attached` |
| `TC-LOG-02` | Akun tidak berhasil login dengan akun yang belum terdaftar | Negative | High | §4.4 (hlm. 5) | `Evidence Attached` |

### B. Sign Up & Onboarding (19 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-SGN-01` | Register | Akun dapat register dengan email yang tepat | Positive | High | §4.3 (hlm. 4–5) | `Pass` |
| `TC-SGN-02` | Register → Home | User dapat registrasi dan memunculkan halaman Beranda | Positive | High | §4.3, §3.1 (hlm. 3–5) | `Pass` |
| `TC-SGN-03` | Personal Info | User dapat memasukkan asal sekolah yang valid | Positive | High | §5.1 (hlm. 5) | `Pass` |
| `TC-SGN-04` | Personal Info | User tidak dapat memasukkan asal sekolah yang tidak valid | Negative | High | §5.1 (hlm. 5) | `Fail` |
| `TC-SGN-05` | Personal Info | Pengisian wajib pada field asal sekolah | Negative | High | §5.1 (hlm. 5) | `Fail` |
| `TC-SGN-06` | Personal Info | Penolakan field kosong pada tahun kelulusan | Negative | High | §5.1 (hlm. 5) | `Fail` |
| `TC-SGN-07` | Exam Goal | Dapat memilih lebih dari 1 tujuan seleksi | Positive | High | §5.2 (hlm. 5) | `Pass` |
| `TC-SGN-08` | Target University | User dapat memasukkan nama jurusan dan fakultas yang valid | Positive | High | §5.3 (hlm. 5–6) | `Pass` |
| `TC-SGN-09` | Target University | User tidak dapat memasukkan nama jurusan dan fakultas yang tidak valid | Negative | High | §5.3 (hlm. 5–6) | `Fail` |
| `TC-SGN-10` | Target University | Tidak terdapat mismatch antara jurusan dan universitas saat pengguna mengganti universitas | Negative | High | §5.3 (hlm. 5–6) | `Fail` |
| `TC-SGN-11` | Validasi Field | Penolakan field kosong pada kolom universitas, jurusan, dan asal sekolah | Negative | High | §5.1, §5.3 (hlm. 5–6) | `Pass` |
| `TC-SGN-12` | Target University | Pembaruan universitas dapat kapan saja diubah setelah registrasi | Positive | Medium | §5.3 (hlm. 6) | `Pass` |
| `TC-SGN-13` | Study Preferences | Penolakan pada Study Preferences yang tidak lengkap | Negative | Medium | §5.4 (hlm. 6) | `Pass` |
| `TC-SGN-14` | Rencana Belajar | User tidak dapat men-skip rencana pembelajaran | Negative | High | §5.1–§5.4 (hlm. 5–6) | `Pass` |
| `TC-SGN-15` | Rencana Belajar | Akun membedakan rencana pembelajaran antara ujian TKA, SNBT, Ujian Mandiri, dan Kedinasan | Positive | High | §5.2, HOME §2 (hlm. 5, 10) | `Fail` |
| `TC-SGN-16` | Rencana Belajar | Verifikasi perbedaan rencana pembelajaran antara level Expert dan Non-Expert *(tidak sama saja)* | Negative | High | HOME §2, §4.2 (hlm. 11, 13) | `Evidence Attached` |
| `TC-SGN-17` | Rencana Belajar | Rencana belajar tersimpan ketika user telah berhasil register | Positive | High | §4.3, §5.4, HOME §4 (hlm. 4–6, 13) | `Evidence Attached` |
| `TC-SGN-18` | Skill Scan | Dapat melewati (skip) Skill Scan | Positive | High | §5.5, HOME §4.1 (hlm. 6, 13) | `Pass` |
| `TC-SGN-19` | Diagnostic / Onboarding | Penolakan untuk mengerjakan 7 soal lanjutan ketika onboarding | Negative | Medium | §5.5–§5.6, HOME §4.1 (hlm. 6, 13) | `Pass` |

---

## 1.2 Detail Test Case — Login

---

### TC-LOG-01 — Berhasil Login dengan Akun Gmail yang Pernah Terdaftar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-LOG-01` |
| **Modul / Fitur** | Login (Google Sign-In / Gmail) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §4.2 Welcome Screen, §4.4 Login — Google Sign-In (hlm. 4–5) |
| **Preconditions** | 1. Pengguna berada pada halaman Welcome Screen / Login.<br>2. Akun Gmail uji sudah pernah terdaftar dan menyelesaikan registrasi di aplikasi Oyen Tembus PTN. |
| **Test Data** | Akun Gmail terdaftar: `qa.oyen.terdaftar@gmail.com` |
| **Test Steps** | 1. Pada halaman Welcome Screen, pilih **Sudah Punya Akun** (masuk ke halaman Login).<br>2. Pilih opsi **Masuk dengan Google / Gmail**.<br>3. Pilih akun `qa.oyen.terdaftar@gmail.com` yang sudah terdaftar.<br>4. Tunggu proses autentikasi selesai. |
| **Expected Result** | 1. Sistem berhasil memverifikasi akun Gmail yang terdaftar.<br>2. Pengguna berhasil login dan langsung diarahkan ke halaman **Beranda (Home)** dengan data profil dan rencana belajar sesuai akun tersebut. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_log_01.mp4](./evidence/onboarding/tc_log_01.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-LOG-02 — Akun Tidak Berhasil Login dengan Akun yang Belum Terdaftar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-LOG-02` |
| **Modul / Fitur** | Login |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §4.4 Login — Email dan password / Google Sign-In (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada halaman Login.<br>2. Email / akun uji dipastikan **belum pernah terdaftar** di sistem Oyen Tembus PTN. |
| **Test Data** | Email belum terdaftar: `qa.belum.daftar@gmail.com`<br>Password: `Password123!` |
| **Test Steps** | 1. Buka halaman **Login**.<br>2. Masukkan email `qa.belum.daftar@gmail.com` dan password `Password123!` (atau pilih akun Gmail yang belum terdaftar pada alur Login).<br>3. Tekan tombol **Masuk / Login**. |
| **Expected Result** | 1. Sistem **menolak** proses login.<br>2. Muncul pesan kesalahan yang jelas bahwa akun belum terdaftar / email atau password tidak valid.<br>3. Pengguna tetap berada di halaman Login (tidak diarahkan masuk ke Beranda). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_log_02.mp4](./evidence/onboarding/tc_log_02.mp4) |
| **Status** | `Evidence Attached` |

---

## 1.3 Detail Test Case — Sign Up & Onboarding

---

### TC-SGN-01 — Akun Dapat Register dengan Email yang Tepat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-01` |
| **Modul / Fitur** | Sign Up / Register |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §4.2 Welcome Screen, §4.3 Register — Email, Password, Verifikasi akun (hlm. 4–5) |
| **Preconditions** | 1. Pengguna berada di halaman Welcome Screen / Register.<br>2. Alamat email uji memiliki format valid dan belum pernah terdaftar sebelumnya. |
| **Test Data** | Email: `qa.oyen.baru01@gmail.com`<br>Password: `OyenPtn#2026` |
| **Test Steps** | 1. Pada halaman Welcome Screen, pilih **Mulai Sekarang / Daftar**.<br>2. Masukkan alamat email valid `qa.oyen.baru01@gmail.com` dan password yang sesuai ketentuan.<br>3. Setujui syarat & ketentuan (jika tersedia), lalu tekan tombol **Daftar / Register**.<br>4. Selesaikan verifikasi akun (jika diminta oleh sistem). |
| **Expected Result** | 1. Format email diterima tanpa error validasi.<br>2. Akun baru berhasil dibuat di sistem.<br>3. Pengguna diarahkan ke langkah selanjutnya sesuai alur registrasi/onboarding. |
| **Actual Result** | Registrasi menggunakan email yang valid berhasil dan diarahkan ke tahap selanjutnya sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-02 — User Dapat Registrasi dan Memunculkan Halaman Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-02` |
| **Modul / Fitur** | Sign Up / Onboarding End-to-End → Beranda |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §4.2–§4.3 Register, §5 Onboarding, §3.1 Home (hlm. 3–9) |
| **Preconditions** | 1. Pengguna memulai alur pendaftaran sebagai pengguna baru dengan akun yang belum terdaftar. |
| **Test Data** | Data registrasi valid (`qa.oyen.e2e01@gmail.com`) beserta seluruh data onboarding valid (Personal Info, Exam Goal, Target University, Study Preferences). |
| **Test Steps** | 1. Lakukan proses registrasi akun baru hingga selesai.<br>2. Lengkapi seluruh tahapan wajib onboarding (informasi pribadi, tujuan ujian, target PTN, preferensi belajar, hingga tahap akhir onboarding).<br>3. Tekan tombol selesai / mulai belajar pada akhir onboarding. |
| **Expected Result** | 1. Seluruh proses registrasi dan onboarding selesai tanpa kendala.<br>2. Aplikasi otomatis menampilkan halaman **Beranda (Home)** lengkap dengan elemen utama (Profil, Target PTN, Learning Journey Map, dan menu navigasi). |
| **Actual Result** | User berhasil menyelesaikan registrasi dan aplikasi menampilkan halaman Beranda (Home) sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-03 — User Dapat Memasukkan Asal Sekolah yang Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-03` |
| **Modul / Fitur** | Onboarding — Personal Information (Asal Sekolah) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Sekolah (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Asal Sekolah** dalam alur Sign Up / Onboarding. |
| **Test Data** | Asal Sekolah valid: `SMAN 8 Jakarta` / `MAN 2 Kota Malang` |
| **Test Steps** | 1. Klik kolom input **Asal Sekolah**.<br>2. Ketik dan pilih nama sekolah valid `SMAN 8 Jakarta`.<br>3. Tekan tombol **Lanjut**. |
| **Expected Result** | 1. Nama asal sekolah valid diterima dan tampil pada kolom input.<br>2. Pengguna dapat melanjutkan ke tahap berikutnya dan data asal sekolah tersimpan di profil pengguna. |
| **Actual Result** | Asal sekolah yang valid berhasil dimasukkan, diterima sistem, dan dapat melanjutkan ke tahap berikutnya. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-04 — User Tidak Dapat Memasukkan Asal Sekolah yang Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-04` |
| **Modul / Fitur** | Onboarding — Personal Information (Asal Sekolah) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Sekolah (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Asal Sekolah** dalam alur Onboarding. |
| **Test Data** | Asal Sekolah tidak valid: `1234567890`, `@@@@####`, atau nama fiktif/asal-asalan `asdfghjkl999` |
| **Test Steps** | 1. Klik kolom input **Asal Sekolah**.<br>2. Masukkan input tidak valid (mis. `1234567890` atau `@@@@####` atau `asdfghjkl999`).<br>3. Coba tekan tombol **Lanjut**. |
| **Expected Result** | 1. Sistem menolak input asal sekolah yang tidak valid.<br>2. Muncul pesan validasi yang jelas (atau tidak ada opsi valid yang bisa dipilih) sehingga pengguna tidak dapat melanjutkan ke tahap berikutnya sebelum memasukkan asal sekolah yang valid. |
| **Actual Result** | Sistem tetap menerima input asal sekolah yang tidak valid tanpa penolakan validasi sehingga pengguna masih dapat melanjutkan onboarding. |
| **Evidence** | [tc_sgn_04_asal_sekolah_tidak_valid_gagal.mp4](./evidence/onboarding/tc_sgn_04_asal_sekolah_tidak_valid_gagal.mp4) |
| **Status** | `Fail` |

---

### TC-SGN-05 — Pengisian Wajib pada Field Asal Sekolah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-05` |
| **Modul / Fitur** | Onboarding — Personal Information (Mandatory Asal Sekolah) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Sekolah (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Asal Sekolah** dalam alur Onboarding. |
| **Test Data** | Field Asal Sekolah dibiarkan kosong (`""`) atau hanya spasi (`"   "`). |
| **Test Steps** | 1. Biarkan kolom **Asal Sekolah** dalam keadaan kosong (tidak memilih/mengisi sekolah apa pun).<br>2. Coba tekan tombol **Lanjut** (atau coba melewati tahap asal sekolah).<br>3. Ulangi dengan mengisi spasi saja (`"   "`), lalu tekan **Lanjut**. |
| **Expected Result** | 1. Field **Asal Sekolah** bersifat wajib diisi; tombol **Lanjut** tetap nonaktif atau sistem menampilkan pesan error bahwa asal sekolah wajib diisi.<br>2. Pengguna tidak dapat melewati tahap tersebut tanpa mengisi asal sekolah. |
| **Actual Result** | Field **Asal sekolah** tidak wajib diisi; saat kosong muncul keterangan *"Boleh dilewati. Ini hanya membantu Oyen mengenalmu."* dan tombol **Lewati dulu →** aktif sehingga pengguna dapat melanjutkan tanpa mengisi asal sekolah. |
| **Evidence** | [tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg](./evidence/onboarding/tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg) |
| **Status** | `Fail` |

---

### TC-SGN-06 — Penolakan Field Kosong pada Tahun Kelulusan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-06` |
| **Modul / Fitur** | Onboarding — Personal Information (Tahun Kelulusan) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Tahun kelulusan (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Tahun Kelulusan** dalam alur Onboarding. |
| **Test Data** | Field Tahun Kelulusan: kosong / belum dipilih (`null` / `""`). |
| **Test Steps** | 1. Isi field informasi pribadi lainnya (jika berada di layar yang sama), namun biarkan **Tahun Kelulusan** kosong / tidak dipilih.<br>2. Tekan tombol **Lanjut**. |
| **Expected Result** | 1. Sistem menolak melanjutkan proses onboarding.<br>2. Tombol **Lanjut** nonaktif atau muncul pesan validasi bahwa **Tahun Kelulusan** wajib dipilih/diisi. |
| **Actual Result** | Sistem tidak menolak kondisi kosong pada field **Tahun lulus**; pengguna dapat melewati tahap tersebut tanpa memilih tahun kelulusan melalui tombol **Lewati dulu →**. |
| **Evidence** | [tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg](./evidence/onboarding/tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg) |
| **Status** | `Fail` |

---

### TC-SGN-07 — Dapat Memilih Lebih dari 1 Tujuan Seleksi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-07` |
| **Modul / Fitur** | Onboarding — Exam Goal (Tujuan Seleksi) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.2 Exam Goal — *"Pengguna dapat memilih lebih dari satu tujuan"* (hlm. 5) |
| **Preconditions** | 1. Pengguna telah menyelesaikan tahap Personal Information dan berada pada halaman **Tujuan Seleksi (Exam Goal)**. |
| **Test Data** | Pilihan tujuan seleksi: `UTBK SNBT` dan `Ujian Mandiri` (atau kombinasi > 1 pilihan dari `UTBK SNBT`, `Ujian Mandiri`, `Kedinasan`, `TKA`). |
| **Test Steps** | 1. Pada halaman pilihan **Tujuan Seleksi**, klik pilihan pertama (`UTBK SNBT`).<br>2. Klik pilihan kedua (`Ujian Mandiri`) tanpa membatalkan pilihan pertama.<br>3. Verifikasi kedua opsi aktif terpilih secara bersamaan.<br>4. Tekan tombol **Lanjut**. |
| **Expected Result** | 1. Sistem mendukung pemilihan lebih dari 1 tujuan seleksi (*multi-select*).<br>2. Kedua pilihan tetap terpilih (pilihan pertama tidak otomatis batal) dan tersimpan saat pengguna melanjutkan ke tahap berikutnya. |
| **Actual Result** | User berhasil memilih lebih dari 1 tujuan seleksi secara bersamaan dan melanjutkannya sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-08 — User Dapat Memasukkan Nama Jurusan dan Fakultas yang Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-08` |
| **Modul / Fitur** | Onboarding — Target University (Jurusan & Fakultas) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.3 Target University — Universitas & Jurusan pilihan (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Target Universitas, Fakultas, & Jurusan** dalam alur Onboarding. |
| **Test Data** | Universitas: `Universitas Indonesia (UI)`<br>Fakultas / Jurusan valid: `Fakultas Ilmu Komputer — Ilmu Komputer` |
| **Test Steps** | 1. Pilih Universitas `Universitas Indonesia (UI)`.<br>2. Masukkan atau pilih Fakultas dan Jurusan yang valid dan tersedia di UI (`Ilmu Komputer`).<br>3. Tekan tombol **Lanjut**. |
| **Expected Result** | 1. Nama jurusan dan fakultas yang valid diterima oleh sistem.<br>2. Pengguna dapat melanjutkan ke tahap berikutnya dan target jurusan/fakultas tersimpan akurat pada profil. |
| **Actual Result** | Nama jurusan dan fakultas yang valid berhasil dimasukkan dan diterima sistem sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-09 — User Tidak Dapat Memasukkan Nama Jurusan dan Fakultas yang Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-09` |
| **Modul / Fitur** | Onboarding — Target University (Jurusan & Fakultas) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Target Universitas, Fakultas, & Jurusan**. |
| **Test Data** | Fakultas / Jurusan tidak valid: `Jurusan Fiktif 12345`, `Fakultas !!!@@@`, atau nama prodi yang tidak ada di universitas terpilih. |
| **Test Steps** | 1. Pilih universitas target (mis. `Universitas Indonesia`).<br>2. Pada kolom Jurusan / Fakultas, masukkan teks tidak valid (`Jurusan Fiktif 12345` atau `Fakultas !!!@@@`).<br>3. Coba tekan tombol **Lanjut**. |
| **Expected Result** | 1. Sistem menolak nama jurusan/fakultas yang tidak valid.<br>2. Muncul pesan validasi / tidak ditemukan opsi valid, dan pengguna tidak dapat melanjutkan ke tahap berikutnya hingga memilih jurusan/fakultas yang valid. |
| **Actual Result** | Sistem tetap menerima nama universitas/jurusan yang tidak valid (aneh) tanpa validasi penolakan sehingga user tetap dapat melanjutkan proses onboarding. |
| **Evidence** | [tc_sgn_09_universitas_dan_jurusan_aneh.mp4](./evidence/onboarding/tc_sgn_09_universitas_dan_jurusan_aneh.mp4) |
| **Status** | `Fail` |

---

### TC-SGN-10 — Tidak Terdapat Mismatch Antara Jurusan dan Universitas Saat Pengguna Mengganti Universitas

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-10` |
| **Modul / Fitur** | Onboarding — Target University (Relasi Universitas & Jurusan) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Target University**. |
| **Test Data** | Universitas awal: `Institut Teknologi Bandung (ITB)` → Jurusan: `Teknik Pertambangan dan Perminyakan`<br>Universitas pengganti: `Universitas Negeri Jakarta (UNJ)` *(tidak memiliki jurusan tersebut)* |
| **Test Steps** | 1. Pilih Universitas `ITB`, lalu pilih Jurusan `Teknik Pertambangan dan Perminyakan`.<br>2. Ubah pilihan Universitas dari `ITB` menjadi `UNJ` tanpa menyentuh kolom Jurusan terlebih dahulu.<br>3. Amati isi kolom Jurusan dan daftar opsi Jurusan yang tersedia.<br>4. Coba langsung tekan **Lanjut** tanpa memilih ulang jurusan. |
| **Expected Result** | 1. Saat Universitas diganti ke `UNJ`, field **Jurusan otomatis di-reset** (dikosongkan) dan daftar opsi Jurusan diperbarui sesuai jurusan resmi milik `UNJ`.<br>2. Tidak terjadi *mismatch* (kombinasi `UNJ — Teknik Pertambangan dan Perminyakan` tidak tersimpan) dan sistem meminta pengguna memilih jurusan valid dari `UNJ` sebelum lanjut. |
| **Actual Result** | Terjadi *mismatch* antara jurusan dan universitas saat pengguna mengganti pilihan universitas (jurusan tidak ter-reset otomatis / kombinasi tidak sesuai tetap dapat berlanjut). |
| **Evidence** | [tc_sgn_10_missmatch_jurusan.mp4](./evidence/onboarding/tc_sgn_10_missmatch_jurusan.mp4) |
| **Status** | `Fail` |

---

### TC-SGN-11 — Penolakan Field Kosong pada Kolom Universitas, Jurusan, dan Asal Sekolah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-11` |
| **Modul / Fitur** | Onboarding — Validasi Field Wajib (Universitas, Jurusan, Asal Sekolah) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1 Personal Information (hlm. 5), §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada formulir onboarding yang memuat kolom **Universitas**, **Jurusan**, dan **Asal Sekolah**. |
| **Test Data** | Kombinasi kosong:<br>- Universitas = `""`, Jurusan = `""`, Asal Sekolah = `""`<br>- Salah satu dari ketiga kolom dibiarkan kosong secara bergantian. |
| **Test Steps** | 1. Biarkan kolom **Universitas**, **Jurusan**, dan **Asal Sekolah** kosong, lalu tekan **Lanjut**.<br>2. Uji satu per satu dengan mengosongkan hanya kolom **Universitas** → tekan **Lanjut**.<br>3. Uji dengan mengosongkan hanya kolom **Jurusan** → tekan **Lanjut**.<br>4. Uji dengan mengosongkan hanya kolom **Asal Sekolah** → tekan **Lanjut**. |
| **Expected Result** | 1. Pada setiap skenario di mana salah satu atau seluruh kolom wajib kosong, sistem **menolak** proses lanjut.<br>2. Tombol **Lanjut** tetap nonaktif atau muncul pesan error spesifik pada kolom yang belum diisi. |
| **Actual Result** | Sistem menolak proses lanjut saat kolom wajib kosong sesuai ekspektasi pengujian (terdokumentasi pada video evidence). |
| **Evidence** | [tc_sgn_11_validasi_field_kosong.mp4](./evidence/onboarding/tc_sgn_11_validasi_field_kosong.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-12 — Pembaruan Universitas Dapat Kapan Saja Diubah Setelah Registrasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-12` |
| **Modul / Fitur** | Target University (Pasca-Registrasi) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | §5.3 Target University — *"Pengguna dapat memperbarui target kapan saja"* (hlm. 6), §3.1 Home & Menu Lainnya (hlm. 3–4) |
| **Preconditions** | 1. Pengguna telah menyelesaikan proses registrasi & onboarding dengan target awal `Universitas Indonesia — Ilmu Komputer`.<br>2. Pengguna sudah masuk ke halaman Beranda. |
| **Test Data** | Target baru: `Universitas Gadjah Mada (UGM) — Kedokteran` |
| **Test Steps** | 1. Dari halaman Beranda / Profil / Menu Target PTN, buka opsi ubah **Target Universitas**.<br>2. Ubah Universitas dan Jurusan target menjadi `Universitas Gadjah Mada (UGM) — Kedokteran`.<br>3. Simpan perubahan.<br>4. Kembali ke halaman **Beranda (Home)** dan halaman Profil untuk memeriksa pembaruan data. |
| **Expected Result** | 1. Pengguna dapat mengubah target universitas kapan saja setelah registrasi selesai.<br>2. Target universitas baru berhasil tersimpan dan langsung diperbarui pada tampilan **Beranda** dan Profil tanpa menghilangkan progres belajar sebelumnya. |
| **Actual Result** | Target universitas dapat diperbarui kapan saja setelah registrasi dan perubahan tersimpan sesuai ekspektasi. |
| **Evidence** | [tc_sgn_12_pembaruan_universitas.mp4](./evidence/onboarding/tc_sgn_12_pembaruan_universitas.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-13 — Penolakan pada Study Preferences yang Tidak Lengkap

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-13` |
| **Modul / Fitur** | Onboarding — Study Preferences |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | §5.4 Study Preferences — Waktu belajar per hari, Hari belajar, Preferensi metode belajar, Pengingat belajar (hlm. 6) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Study Preferences** dalam alur Onboarding. |
| **Test Data** | Kondisi tidak lengkap:<br>- Waktu belajar per hari belum dipilih / `0`<br>- Hari belajar belum dipilih (0 hari)<br>- Preferensi metode belajar belum dipilih |
| **Test Steps** | 1. Coba tekan **Lanjut** tanpa memilih seluruh opsi wajib pada Study Preferences.<br>2. Isi sebagian preferensi saja (mis. hanya memilih waktu belajar, tanpa memilih hari belajar atau metode belajar), lalu tekan **Lanjut**. |
| **Expected Result** | 1. Sistem **menolak** perpindahan ke tahap berikutnya selama Study Preferences belum lengkap.<br>2. Tombol **Lanjut** tetap nonaktif atau muncul pesan validasi meminta pengguna melengkapi komponen preferensi belajar yang kosong. |
| **Actual Result** | Sistem menolak lanjut saat Study Preferences tidak lengkap sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-14 — User Tidak Dapat Men-Skip Rencana Pembelajaran

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-14` |
| **Modul / Fitur** | Onboarding — Pembuatan Rencana Pembelajaran |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1–§5.4 Onboarding Wajib (hlm. 5–6) |
| **Preconditions** | 1. Pengguna baru sedang menjalani tahap penyusunan **Rencana Pembelajaran** saat onboarding dan belum menyelesaikannya. |
| **Test Data** | Aksi: Mencari/menekan tombol lewati (*skip*) atau mencoba langsung menuju halaman Beranda tanpa menyelesaikan penyusunan rencana pembelajaran. |
| **Test Steps** | 1. Pada tahapan penyusunan rencana pembelajaran di onboarding, periksa apakah tersedia opsi untuk melewati (*skip*) seluruh penyusunan rencana belajar.<br>2. Coba tekan tombol Back / navigasi langsung ke Beranda tanpa menyelesaikan form rencana pembelajaran. |
| **Expected Result** | 1. Tidak tersedia tombol untuk men-skip penyusunan rencana pembelajaran wajib.<br>2. Pengguna tidak dapat langsung masuk ke Beranda tanpa menyelesaikan pembuatan rencana pembelajaran terlebih dahulu. |
| **Actual Result** | User tidak dapat men-skip penyusunan rencana pembelajaran dan wajib menyelesaikannya sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4) |
| **Status** | `Pass` |

---

### TC-SGN-15 — Akun Membedakan Rencana Pembelajaran Antara Ujian TKA, SNBT, Ujian Mandiri, dan Kedinasan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-15` |
| **Modul / Fitur** | Onboarding — Diferensiasi Rencana Belajar Berdasarkan Jenis Ujian |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.2 Exam Goal (hlm. 5), HOME §2 Dasar Pembentukan Learning Path (hlm. 10–11) |
| **Preconditions** | 1. Tersedia minimal 2 akun uji baru untuk membandingkan hasil rencana pembelajaran dari tujuan seleksi yang berbeda. |
| **Test Data** | - **Akun 1:** Tujuan Seleksi = `UTBK SNBT`<br>- **Akun 2:** Tujuan Seleksi = `TKA` (atau `Kedinasan` / `Ujian Mandiri`)<br>- Data profil & preferensi belajar lainnya disamakan. |
| **Test Steps** | 1. Lakukan onboarding pada **Akun 1** dengan memilih tujuan ujian `UTBK SNBT` hingga rencana belajar terbentuk.<br>2. Catat daftar subtes/materi/kurikulum pada rencana pembelajaran **Akun 1**.<br>3. Lakukan onboarding pada **Akun 2** dengan memilih tujuan ujian `TKA` (atau `Kedinasan`) hingga rencana belajar terbentuk.<br>4. Bandingkan susunan rencana pembelajaran antara **Akun 1** dan **Akun 2**. |
| **Expected Result** | 1. Rencana pembelajaran dan kurikulum yang dihasilkan **berbeda dan relevan** sesuai jenis ujian yang dipilih (`UTBK SNBT` menampilkan subtes SNBT seperti Penalaran Umum, Literasi, dll., sedangkan `TKA`/`Kedinasan` menampilkan materi sesuai kurikulum masing-masing). |
| **Actual Result** | Rencana pembelajaran tidak membedakan kurikulum antar jenis ujian (TKA, SNBT, Ujian Mandiri, Kedinasan) sesuai ekspektasi. |
| **Evidence** | [tc_sgn_15_rencana_ujian_gagal.mp4](./evidence/onboarding/tc_sgn_15_rencana_ujian_gagal.mp4) |
| **Status** | `Fail` |

---

### TC-SGN-16 — Verifikasi Perbedaan Rencana Pembelajaran Antara Level Expert dan Non-Expert *(Tidak Sama Saja)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-16` |
| **Modul / Fitur** | Onboarding — Personalisasi Rencana Pembelajaran Berdasarkan Tingkat Kemampuan |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | HOME §2 Pilihan Tingkat Kesulitan: *Beginner, Intermediate, Advanced* (hlm. 11), HOME §4.2 Personalisasi Learning Path (hlm. 13) |
| **Preconditions** | 1. Tersedia 2 akun uji baru dengan tujuan ujian (`UTBK SNBT`), target universitas, dan waktu belajar yang sama, namun memilih tingkat kemampuan berbeda. |
| **Test Data** | - **Akun 1:** Tingkat Kemampuan = `Pemula / Beginner` (Non-Expert)<br>- **Akun 2:** Tingkat Kemampuan = `Mahir / Advanced` (Expert) |
| **Test Steps** | 1. Selesaikan onboarding pada **Akun 1** dengan memilih tingkat kemampuan **Non-Expert / Pemula**, lalu catat rincian rencana pembelajaran yang dihasilkan (titik awal, materi prioritas, tingkat kesulitan).<br>2. Selesaikan onboarding pada **Akun 2** dengan memilih tingkat kemampuan **Expert / Mahir**, lalu catat rincian rencana pembelajaran yang dihasilkan.<br>3. Bandingkan rencana pembelajaran antara **Akun 1** dan **Akun 2**. |
| **Expected Result** | 1. Rencana pembelajaran **seharusnya berbeda** sesuai tingkat kemampuan pengguna (titik awal/fokus materi `Beginner` berbeda dari `Advanced` sesuai PRD HOME §2 hlm. 11).<br>2. *Catatan Evaluasi QA:* Apabila aplikasi menghasilkan rencana pembelajaran yang **sama saja** antara Expert dan Non-Expert, maka Test Case berstatus **FAIL** (indikasi bug/ketidaksesuaian personalisasi PRD). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_sgn_16_expert_vs_non_expert.mp4](./evidence/onboarding/tc_sgn_16_expert_vs_non_expert.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-SGN-17 — Rencana Belajar Tersimpan Ketika User Telah Berhasil Register

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-17` |
| **Modul / Fitur** | Sign Up / Onboarding — Penyimpanan Rencana Belajar |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §4.3 Register (hlm. 4–5), §5.4 Study Preferences (hlm. 6), HOME §4 (hlm. 13) |
| **Preconditions** | 1. Pengguna baru belum memiliki akun dan akan menyusun rencana belajar lalu menyelesaikan proses registrasi akun. |
| **Test Data** | Rencana belajar pilihan: Exam Goal `UTBK SNBT`, Target `UI — Ilmu Komputer`, Waktu belajar `60 menit/hari`, Hari `Senin–Jumat`.<br>Email registrasi: `qa.oyen.plan01@gmail.com`. |
| **Test Steps** | 1. Susun rencana belajar selama proses onboarding sesuai Test Data.<br>2. Lanjutkan hingga menyelesaikan registrasi akun menggunakan `qa.oyen.plan01@gmail.com`.<br>3. Setelah masuk ke halaman **Beranda (Home)**, periksa rincian rencana belajar, target PTN, dan jadwal belajar pada akun tersebut.<br>4. Lakukan Logout lalu Login kembali dengan akun `qa.oyen.plan01@gmail.com` untuk memastikan data persisten tersimpan di akun. |
| **Expected Result** | 1. Seluruh rencana belajar yang dibuat sebelum/saat registrasi **berhasil tersimpan** dan terhubung ke akun `qa.oyen.plan01@gmail.com`.<br>2. Data rencana belajar tetap tampil utuh dan akurat pada Beranda maupun setelah login ulang. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_sgn_17_rencana_tersimpan.mp4](./evidence/onboarding/tc_sgn_17_rencana_tersimpan.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-SGN-18 — Dapat Melewati (Skip) Skill Scan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-18` |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.5 Oyen Skill Scan — *"Bagian ini bisa dilewati"* (hlm. 6), HOME §4.1 Pengguna Baru — Skip Skill Scan (hlm. 13) |
| **Preconditions** | 1. Pengguna baru telah menyelesaikan tahap onboarding sebelumnya dan berada pada layar penawaran **Oyen Skill Scan**. |
| **Test Data** | Aksi: Pilih tombol **Lewati / Skip Skill Scan**. |
| **Test Steps** | 1. Pada halaman **Oyen Skill Scan**, tekan tombol **Lewati / Skip**.<br>2. Lanjutkan sisa tahap onboarding (jika ada) hingga masuk ke halaman **Beranda / Learning Path**.<br>3. Periksa tampilan Learning Path yang terbentuk. |
| **Expected Result** | 1. Pengguna **berhasil melewati** Oyen Skill Scan tanpa terblokir (§5.5).<br>2. Pengguna masuk ke Beranda dengan **Learning Path standar/default**, dapat langsung mulai belajar materi pertama (`Available`), dan tetap mendapat arahan opsional untuk mengikuti Skill Scan kapan saja (HOME §4.1). |
| **Actual Result** | Layar Oyen Skill Scan bersifat opsional dengan tombol **Lewati dulu** dan keterangan *"Kalau dilewati, kamu langsung dapat jalur belajar standar. Scan bisa dikerjakan nanti dari Beranda, kapan pun kamu siap."* sehingga pengguna berhasil melewatinya. |
| **Evidence** | [tc_sgn_18_skip_skill_scan.jpeg](./evidence/onboarding/tc_sgn_18_skip_skill_scan.jpeg) |
| **Status** | `Pass` |

---

### TC-SGN-19 — Penolakan untuk Mengerjakan 7 Soal Lanjutan Ketika Onboarding

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-19` |
| **Modul / Fitur** | Onboarding — Soal Lanjutan / Diagnostic Test (7 Soal) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | §5.5–§5.6 Oyen Skill Scan & Diagnostic Test (hlm. 6), HOME §4.1 (hlm. 13) |
| **Preconditions** | 1. Pengguna baru berada pada tahap penawaran pengerjaan **7 soal lanjutan** (tes diagnostik / asesmen lanjutan) dalam alur Onboarding. |
| **Test Data** | Aksi: Memilih menolak / tidak bersedia mengerjakan 7 soal lanjutan (mis. klik **Tolak / Nanti Saja / Lewati** atau membatalkan pengerjaan soal). |
| **Test Steps** | 1. Saat halaman penawaran **7 soal lanjutan** muncul pada onboarding, pilih opsi menolak / tidak mengerjakan soal tersebut.<br>2. Amati respons sistem dan halaman tujuan berikutnya.<br>3. Periksa apakah pengguna dapat melanjutkan proses onboarding hingga masuk ke halaman Beranda. |
| **Expected Result** | 1. Sistem menghormati penolakan pengguna untuk tidak mengerjakan 7 soal lanjutan tanpa memaksa atau membuat alur macet (*stuck*).<br>2. Pengguna tetap dapat melanjutkan onboarding hingga halaman **Beranda** dengan jalur belajar standar tanpa menampilkan hasil evaluasi diagnostik yang kosong/error. |
| **Actual Result** | Pada layar *"Mari nilai kemampuan dasar matematika kamu! — 7 soal pendek, tanpa waktu"*, tersedia tombol **Lewati dulu** sehingga pengguna dapat menolak/melewati 7 soal lanjutan dan tetap melanjutkan alur onboarding. |
| **Evidence** | [tc_sgn_19_skip_7_soal_lanjutan.jpeg](./evidence/onboarding/tc_sgn_19_skip_7_soal_lanjutan.jpeg) |
| **Status** | `Pass` |

---

## Bagian 2 ? Modul Exercise

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Exercise — Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, dan PawPlay (`TC-EXC`) |
| **Fokus Pengujian** | Functional, Access Control, Scoring & Resilience — Positive, Negative, Boundary & Edge Case |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§3.1, Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, PawPlay, Jurnal Soal, & Gamification XP — hlm. 3–4, 22–63, 69, 111) |
| **Total Test Case** | **50 Test Case** (`22 Positive` \| `16 Negative` \| `6 Boundary` \| `6 Edge Case`) |
| **Progres Eksekusi** | **4 Pass** \| **2 Fail** \| **14 Evidence Attached** *(konfirmasi status `TC-EXC-01`, `TC-EXC-02`, `TC-EXC-03`, `TC-EXC-04`, `TC-EXC-05`, `TC-EXC-06`, `TC-EXC-07`, `TC-EXC-08`, `TC-EXC-09`, `TC-EXC-10`, `TC-EXC-13`, `TC-EXC-14`, `TC-EXC-31`, `TC-EXC-32`)* \| **30 Not Executed** |
| **Relasi Bug Eksisting** | [BUG-02](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02) (Pencarian materi tidak menerima input), [BUG-08](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08) (Ketidaksesuaian jumlah soal Drill 50 vs 10), [BUG-09](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-09) (Bookmark soal tidak berfungsi), [BUG-13](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13) (Link Tantangan Teman gagal memuat soal), [BUG-20](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-20) (Filter search pencarian rumus tidak berfungsi), [BUG-04](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04) (Bahasa campuran ID/EN), [BUG-24](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) (*Back stack* melompat ke Beranda) |
| **Status Dokumen** | In Progress |

---

## 2.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Positive Cases (22 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-EXC-01` | Learning Center | Filter kategori ujian & pencarian materi UTBK-SNBT berfungsi akurat *(regresi BUG-02)* | Positive | High | hlm. 22–25 | `Evidence Attached` |
| `TC-EXC-02` | Learning Center | Penyelesaian Drill per topik & sinkronisasi mastery ke Learning Path *(regresi BUG-08)* | Positive | High | hlm. 22–23 | `Evidence Attached` |
| `TC-EXC-03` | Mini Tryout | Pengerjaan paket harian Mini Tryout end-to-end dengan Confidence Check hingga Result & Rekomendasi | Positive | High | hlm. 25–27, 32 | `Evidence Attached` |
| `TC-EXC-04` | Mini Tryout / Tools | Simpan soal via Oyen Bookmark & keterhubungan dengan daftar Bookmark / Oyen Journal *(regresi BUG-09)* | Positive | High | hlm. 23, 26–27, 69 | `Evidence Attached` |
| `TC-EXC-05` | Mini Tryout | Retry paket Mini Tryout selesai menggunakan soal yang sama & riwayat attempt tersimpan terpisah | Positive | Medium | hlm. 25, 32 | `Evidence Attached` |
| `TC-EXC-06` | Full Tryout | Alur lengkap Full Tryout multi-subtes (Catalog → Prep → Exam → Final Result + `100 XP`) | Positive | High | hlm. 36–41, 111 | `Evidence Attached` |
| `TC-EXC-07` | TO Akbar | Pendaftaran TO Akbar valid dengan upload bukti syarat lengkap & countdown jadwal | Positive | High | hlm. 24, 35–36 | `Evidence Attached` |
| `TC-EXC-08` | Clash | Pertandingan Clash `Challenge Friend` via tautan berbagi hingga tampilan Match Result *(regresi BUG-13)* | Positive | High | hlm. 47–49 | `Evidence Attached` |
| `TC-EXC-09` | PawPlay | Pengerjaan mode `Chill` (`5 soal` Free, `Mix`) hingga Session Summary, Mistake Review, & urutan rekomendasi | Positive | High | hlm. 50–53, 59–63 | `Evidence Attached` |
| `TC-EXC-10` | PawPlay | Pemicu **Comeback Reward** setelah pengguna memperbaiki kesalahan pada kompetensi terkait | Positive | Medium | hlm. 61–62 | `Evidence Attached` |
| `TC-EXC-31` | Learning Center *(Premium)* | Akses & pemutaran **Video Pembelajaran Eksklusif** tanpa paywall pada akun Premium | Positive | High | hlm. 23–24 | `Evidence Attached` |
| `TC-EXC-32` | Learning Center *(Premium)* | Pengerjaan **Latihan Tingkat Lanjut (`Medium` & `Hard`)** & tampilan **Pembahasan Mendalam** | Positive | High | hlm. 11, 23–24 | `Evidence Attached` |
| `TC-EXC-33` | Learning Center *(Premium)* | Penggunaan **AI Pembahasan Soal (Oyen AI)** pada layar pembahasan tanpa batas kuota Free | Positive | High | hlm. 23–24 | `Not Executed` |
| `TC-EXC-34` | Learning Center *(Tools)* | Filter kesulitan & status penguasaan serta akses **Catatan Materi**, **Formula Pocket**, dan **Flash Cards** | Positive | Medium | hlm. 23 | `Not Executed` |
| `TC-EXC-35` | Mini Tryout *(Premium)* | Fitur **Kerjakan Soal Sejenis** (generate langsung dari halaman Pembahasan Mini Tryout) | Positive | High | hlm. 27 | `Not Executed` |
| `TC-EXC-36` | Deep Analysis *(Premium)* | Tampilan lengkap **Advance Deep Analysis — Mistake Pattern** (5 kategori kesalahan & aksi tindak lanjut) | Positive | High | hlm. 27–29 | `Not Executed` |
| `TC-EXC-37` | Deep Analysis *(Premium)* | Tampilan lengkap **Advance Deep Analysis — Time Trap Alert & Accuracy vs Speed** per subtes | Positive | High | hlm. 29–31 | `Not Executed` |
| `TC-EXC-38` | Recommendation *(Premium)* | Navigasi **Rekomendasi Pasca Tryout Premium** ke 3 topik terlemah di Learning Center & Jurnal Soal | Positive | Medium | hlm. 32, 46 | `Not Executed` |
| `TC-EXC-39` | Full Tryout *(Premium)* | Akses katalog paket **Full Tryout Premium Oyen** & **Soal Asli SNBT** serta riwayat di **Tryout History** | Positive | High | hlm. 32, 36 | `Not Executed` |
| `TC-EXC-40` | Clash | Pertandingan Clash mode **`Random Match`** & **`Public Challenge`** hingga Match Result & Battle Achievement | Positive | High | hlm. 47–50 | `Not Executed` |
| `TC-EXC-41` | PawPlay *(Premium)* | Pengerjaan mode **`Chill` > 5 soal** (`10`/`20`/`50`) & difficulty **`Easy`/`Medium`/`Hard`** tanpa batas kuota `3x` | Positive | High | hlm. 53, 59 | `Not Executed` |
| `TC-EXC-42` | PawPlay *(Premium)* | Pengerjaan mode **`Blitz`** (berwaktu) & **`Endless`** (streak) hingga Session Summary, Insight & Achievement | Positive | High | hlm. 53, 56, 61–62 | `Not Executed` |

### B. Negative Cases (16 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-EXC-11` | Learning Center | Pencarian materi dengan kata kunci tidak ada, spasi kosong, atau karakter spesial *(regresi BUG-02)* | Negative | Medium | hlm. 23 | `Pass` |
| `TC-EXC-12` | Mini Tryout | Penolakan pindah ke soal berikutnya setelah menjawab tanpa memilih Confidence Check | Negative | High | hlm. 26 | `Pass` |
| `TC-EXC-13` | Tryout & Learning | Penolakan akses fitur Premium (Advance Deep Analysis, Soal Sejenis, Video/Latihan Lanjut) oleh akun Free | Negative | High | hlm. 24, 27, 32–36 | `Evidence Attached` |
| `TC-EXC-14` | TO Akbar | Penolakan pendaftaran TO Akbar tanpa upload bukti syarat atau format/ukuran file tidak valid | Negative | High | hlm. 35–36 | `Evidence Attached` |
| `TC-EXC-15` | Full Tryout | Penolakan ubah jawaban setelah sesi/subtes terkunci (simulasi ketat) & pencegahan reset timer | Negative | High | hlm. 41 | `Pass` |
| `TC-EXC-16` | Clash | Penanganan tautan `Challenge Friend` kedaluwarsa, rusak (*malformed*), atau room penuh *(regresi BUG-13)* | Negative | High | hlm. 47 | `Fail` |
| `TC-EXC-17` | PawPlay | Penolakan akses difficulty `Easy`/`Medium`/`Hard` & jumlah soal `> 5` mode `Chill` untuk akun Free | Negative | High | hlm. 53, 59 | `Pass` |
| `TC-EXC-18` | Full TO & Clash | Penolakan memulai ujian/match saat perangkat *offline* pada Exam Preparation / Matchmaking | Negative | High | hlm. 39, 47 | `Fail` |
| `TC-EXC-43` | Learning Center / Exercise | Penolakan/handling akses kategori ujian berstatus **`Segera`** (`Ujian Mandiri`, `Kedinasan`, `TKA`) | Negative | Medium | hlm. 22, 24–25 | `Not Executed` |
| `TC-EXC-44` | Learning Center *(Tools)* | Penolakan simpan **Catatan Materi** kosong & pencarian tidak valid pada **Formula Pocket** *(regresi BUG-20)* | Negative | Medium | hlm. 23 | `Not Executed` |
| `TC-EXC-45` | Learning Center *(AI)* | Penolakan input kosong/ekstrem & penanganan gagal jaringan pada **AI Pembahasan Soal** Premium | Negative | Medium | hlm. 23–24 | `Not Executed` |
| `TC-EXC-46` | Mini Tryout | Penolakan pemilihan/penggantian paket soal **Daily Mini Tryout** secara manual oleh pengguna | Negative | High | hlm. 25 | `Not Executed` |
| `TC-EXC-47` | Mini & Full TO | Peringatan/konfirmasi ketat saat menekan **Submit** sementara masih terdapat soal berstatus belum dijawab | Negative | High | hlm. 26, 39, 41 | `Not Executed` |
| `TC-EXC-48` | Full Tryout | Penolakan melompati urutan subtes secara acak sebelum subtes sebelumnya diselesaikan/di-submit | Negative | High | hlm. 41 | `Not Executed` |
| `TC-EXC-49` | Clash | Pembatalan matchmaking (*Cancel*) & penanganan *timeout* saat lawan tidak ditemukan pada `Random`/`Public` | Negative | Medium | hlm. 47 | `Not Executed` |
| `TC-EXC-50` | PawPlay | Penolakan mulai sesi tanpa memilih subtes/kompetensi & konfirmasi keluar di tengah sesi PawPlay | Negative | Medium | hlm. 59, 61 | `Not Executed` |

### C. Boundary Cases (6 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-EXC-19` | PawPlay | Batas kuota Free difficulty `Mix`: sesi ke-`3` diizinkan vs sesi ke-`4` terkunci paywall | Boundary | High | hlm. 59 | `Not Executed` |
| `TC-EXC-20` | PawPlay & Drill | Batas jumlah soal Free mode `Chill` (`5` vs `6` soal) & konsistensi label jumlah soal Drill (`50` vs `10`) *(regresi BUG-08)* | Boundary | High | hlm. 22, 53 | `Not Executed` |
| `TC-EXC-21` | TO Akbar | Batas waktu pendaftaran TO Akbar tepat di **H-1 (23:55)** vs lewat H-1, serta pengumuman ranking **H+1** | Boundary | High | hlm. 35–36 | `Not Executed` |
| `TC-EXC-22` | Mini & Full TO | Timer mencapai tepat `00:00` (*auto-submit*) & pelabelan soal belum selesai (*Unfinished Question*) | Boundary | High | hlm. 30, 41 | `Not Executed` |
| `TC-EXC-23` | Mini Tryout | Submit dengan `0` jawaban (semua Skip kosong tanpa Confidence Check) vs `100%` jawaban benar | Boundary | Medium | hlm. 26–27 | `Not Executed` |
| `TC-EXC-24` | PawPlay | Batas akhir timer mode `Blitz` (`00:00`) & batas salah pertama pada mode `Endless` (`streak = 0` vs `>= 1`) | Boundary | Medium | hlm. 53, 56, 61 | `Not Executed` |

### D. Edge Cases (6 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-EXC-25` | Full Tryout | Jeda (*pause*) di tengah Full Tryout lalu lanjut (*resume*) memicu dialog konfirmasi & pengurangan skor | Edge Case | High | hlm. 41–42 | `Not Executed` |
| `TC-EXC-26` | Mini & Full TO | Koneksi terputus / aplikasi *force close* di tengah ujian — verifikasi *auto-save* & mekanisme *resume* | Edge Case | High | hlm. 41 | `Not Executed` |
| `TC-EXC-27` | Clash | Lawan *disconnect* di tengah battle, pemain kalah (`Defeat`) tetap dapat *completion reward*, & isolasi Battle Points | Edge Case | High | hlm. 49–50 | `Not Executed` |
| `TC-EXC-28` | Deep Analysis | Validasi aturan sistem *Advance Deep Analysis* (cepat tapi tidak akurat tidak dinilai positif; *Mistake Pattern* tidak asal) | Edge Case | Medium | hlm. 29, 31 | `Not Executed` |
| `TC-EXC-29` | PawPlay | Anti-eksploitasi *Comeback Reward* — mengulang soal tanpa peningkatan akurasi tidak memicu reward | Edge Case | Medium | hlm. 62 | `Not Executed` |
| `TC-EXC-30` | Global Exercise | Navigasi *Back Stack* dari seluruh sub-fitur Exercise & konsistensi bahasa UI ID/EN *(regresi BUG-04, BUG-24)* | Edge Case | Medium | hlm. 3–4 | `Not Executed` |

---

## 2.2 Detail Test Case — Positive Cases

---

### TC-EXC-01 — Filter Kategori Ujian & Pencarian Materi UTBK-SNBT Berfungsi Akurat (`BUG-02`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-01` |
| **Modul / Fitur** | Learning Center / Exercise — Exam Category Dropdown & Search Materi |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §2–§3, §5 (hlm. 22–23); Menu Exercise Dropdown (hlm. 24–25) |
| **Preconditions** | 1. Pengguna sudah login dan berada pada tab **Exercise**.<br>2. Koneksi internet aktif. |
| **Test Data** | Kategori: `UTBK SNBT`, `Ujian Mandiri`, `Kedinasan`, `TKA`. Kata kunci pencarian: `"Logika"`, `"Silogisme"`. |
| **Test Steps** | 1. Pada dropdown kategori ujian di halaman **Exercise**, ganti kategori dari `UTBK SNBT` ke `Kedinasan`, lalu kembali ke `UTBK SNBT`.<br>2. Ketuk kolom pencarian **"Cari materi UTBK-SNBT"**.<br>3. Ketik `"Logika"` melalui keyboard perangkat.<br>4. Hapus teks lalu ketik `"Silogisme"`. |
| **Expected Result** | 1. Daftar modul/konten Exercise langsung berubah menyesuaikan kategori yang dipilih.<br>2. Kolom pencarian menerima input ketikan secara responsif (teks tampil di field) dan memfilter daftar materi yang relevan secara akurat *(regresi [BUG-02](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02))*.<br>3. Menghapus kata kunci mengembalikan daftar materi lengkap sesuai kategori aktif. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_01.mp4](./evidence/exercise/tc_exc_01.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-02 — Penyelesaian Drill per Topik & Sinkronisasi Mastery ke Learning Path (`BUG-08`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-02` |
| **Modul / Fitur** | Learning Center — Latihan per Topik (Drill) & Integrasi Learning Path |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §3–§6 (hlm. 22–23) |
| **Preconditions** | 1. Pengguna berada pada tab **Exercise → Learning Center**.<br>2. Topik uji (mis. `Aljabar` atau `PPU - Antonim`) berstatus belum dikuasai pada Learning Path. |
| **Test Data** | Topik: `Aljabar` (tercantum jumlah soal mis. `10 soal`), seluruh soal dijawab benar. |
| **Test Steps** | 1. Buka modul subtes dan pilih topik uji; catat jumlah soal yang tertera pada kartu/tombol **Drill topik ini**.<br>2. Ketuk **Drill topik ini** dan periksa indikator total soal di layar kuis.<br>3. Jawab seluruh soal hingga selesai dan tekan **Submit**.<br>4. Buka halaman **Home → Learning Path** pada lesson yang berkaitan dengan topik tersebut. |
| **Expected Result** | 1. Jumlah soal yang dimuat di layar kuis **sama persis** dengan jumlah yang diinformasikan pada tombol/label *(atau secara eksplisit mencantumkan informasi sesi per batch, regresi [BUG-08](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08))*.<br>2. Progres latihan tersimpan, *mastery* topik diperbarui, dan lesson terkait pada **Learning Path** ikut ter-update tanpa mengubah struktur jalur belajar. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_02.mp4](./evidence/exercise/tc_exc_02.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-03 — Pengerjaan Paket Harian Mini Tryout End-to-End dengan Confidence Check

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-03` |
| **Modul / Fitur** | Mini Tryout — Daily Challenge, Confidence Check, Result & Recommendation |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §1–§4, §6, §8 (hlm. 25–27, 32) |
| **Preconditions** | 1. Pengguna belum mengerjakan paket harian **Mini Tryout** hari ini.<br>2. Berada di tab **Exercise → Mini Tryout**. |
| **Test Data** | Paket harian aktif (ditentukan sistem Oyen). Variasi pilihan Confidence Check: `Yakin`, `Ragu-ragu`, `Menebak`. |
| **Test Steps** | 1. Verifikasi katalog menampilkan judul paket, subtes, jumlah soal, estimasi waktu, tingkat kesulitan, status, tombol **Start**, dan tidak ada opsi user memilih soal sendiri.<br>2. Ketuk **Start** dan periksa elemen Exam Interface (nomor soal, timer, progress, navigator, bookmark, Confidence Check, Submit).<br>3. Pada setiap soal, pilih jawaban lalu pilih salah satu **Confidence Check** (`Yakin` / `Ragu-ragu` / `Menebak`), kemudian lanjut ke soal berikutnya.<br>4. Selesaikan semua soal dan tekan **Submit**.<br>5. Periksa halaman **Mini Tryout Result** dan bagian **Recommendation**. |
| **Expected Result** | 1. Setelah memilih Confidence Check, pengguna dapat berpindah ke soal berikutnya dan status soal tercatat pada navigator.<br>2. Halaman Result menampilkan: **Skor**, **Akurasi**, breakdown **Benar/Salah/Kosong**, **Waktu pengerjaan**, **Time per question**, **Analisis materi**, **Pembahasan teks**, dan **Rekomendasi latihan** (Review ke Journal, Perkuat 3 topik terlemah, Ulangi Mini TO, Continue Learning Journey).<br>3. Status paket harian di katalog berubah menjadi selesai. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_03.mp4](./evidence/exercise/tc_exc_03.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-04 — Fitur Oyen Bookmark Soal & Integrasi ke Daftar Bookmark / Oyen Journal (`BUG-09`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-04` |
| **Modul / Fitur** | Oyen Bookmark — Study Tools & Journal Integration |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §5 (hlm. 23); Mini Tryout §5 Oyen Bookmark (hlm. 26–27); Jurnal Soal (hlm. 69) |
| **Preconditions** | 1. Pengguna sedang mengerjakan soal pada **Lesson/Drill** atau **Mini Tryout** di tab **Exercise**.<br>2. Daftar Bookmark saat ini kosong. |
| **Test Data** | Soal nomor `2` pada sesi latihan/Mini Tryout aktif. |
| **Test Steps** | 1. Ketuk ikon **Bookmark** di pojok kanan atas layar soal nomor `2`.<br>2. Amati perubahan status visual ikon/pesan konfirmasi (*toast*).<br>3. Keluar dari sesi lalu buka **Alat Belajar → Bookmark** serta **Insight → Jurnal Soal → Soal Ditandai**.<br>4. Dari daftar Bookmark, buka kembali soal tersebut, lihat **Pembahasan**, dan pilih **Kerjakan Ulang**. |
| **Expected Result** | 1. Ikon Bookmark langsung berubah state menjadi aktif dan muncul umpan balik visual bahwa soal tersimpan *(regresi [BUG-09](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-09))*.<br>2. Soal nomor `2` tampil di daftar **Bookmark** maupun filter **Soal Ditandai** pada **Oyen Journal**.<br>3. Pengguna dapat membuka kembali soal, membaca pembahasan, dan mengerjakan ulang soal dari daftar tersebut. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_04.mp4](./evidence/exercise/tc_exc_04.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-05 — Retry Paket Mini Tryout Selesai dengan Soal Sama & Riwayat Attempt Terpisah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-05` |
| **Modul / Fitur** | Mini Tryout — Retry Mechanism & Attempt History |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | Mini Tryout §1 Aturan & §8 Recommendation (hlm. 25, 32) |
| **Preconditions** | 1. Pengguna telah menyelesaikan `1` attempt paket harian Mini Tryout (skor awal mis. `60%`). |
| **Test Data** | Paket Mini Tryout yang sama; Attempt #2 dijawab lebih baik (mis. `90%`). |
| **Test Steps** | 1. Buka paket Mini Tryout yang sudah berstatus selesai.<br>2. Ketuk tombol **Ulangi Mini Tryout**.<br>3. Verifikasi munculnya pop-up konfirmasi (`Ulangi` / `Batal`), lalu pilih **Ulangi**.<br>4. Cocokkan daftar soal dengan Attempt #1, lalu kerjakan hingga Submit.<br>5. Buka bagian **Riwayat Attempt** pada katalog Mini Tryout. |
| **Expected Result** | 1. Pop-up konfirmasi **Ulangi / Batal** tampil sebelum sesi retry dimulai.<br>2. Sesi retry memuat **paket soal yang sama** dengan Attempt #1.<br>3. Kedua percobaan (`Attempt #1` dan `Attempt #2`) tersimpan sebagai **riwayat terpisah** tanpa menimpa hasil sebelumnya. |
| **Actual Result** | Screenshot evidence halaman **Hasil tryout** telah dilampirkan: menampilkan rekomendasi pasca Mini Tryout secara lengkap — *"Tinjau 13 soal yang salah di Jurnal"* (`Simpan ke Jurnal` / `Buka Jurnal`), *"Perkuat 3 topik dengan penguasaan terendah"* (tautan ke Learning Center), **`"Ulangi Mini Tryout setelah progres belajar cukup"`** dengan keterangan **`"Soalnya sama, jadi kamu bisa melihat kemajuanmu sendiri."`** dan tombol **`Ulangi Mini Tryout`**, serta *"Lanjut ke Learning Path"* *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_05.jpeg](./evidence/exercise/tc_exc_05.jpeg) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-06 — Alur Lengkap Full Tryout Multi-Subtes hingga Final Result & Reward `100 XP`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-06` |
| **Modul / Fitur** | Full Tryout — Multi-Subtes Simulation Flow & XP Reward |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Full Tryout §2, §4–§5, Aturan Tryout (hlm. 32–41); Gamification XP (hlm. 111) |
| **Preconditions** | 1. Pengguna memiliki akses valid ke satu paket **Full Tryout** (mis. kategori `UTBK SNBT`).<br>2. Catat total XP pengguna sebelum memulai (`XP_awal`). |
| **Test Data** | Paket Full Tryout multi-subtes (mis. Subtes 1: PU, Subtes 2: PPU, dst.). |
| **Test Steps** | 1. Pada **Screen 1 (Tryout Catalog)**, pilih paket Full Tryout dan cek metadata (nama paket, jenis simulasi, jumlah subtes, jumlah soal, durasi, tingkat kesulitan).<br>2. Pada **Screen 2 (Exam Preparation)**, verifikasi struktur subtes, durasi per subtes, aturan pengerjaan, dan status koneksi **Online**, lalu ketuk **Start**.<br>3. Kerjakan Subtes 1 pada **Screen 3 (Exam Interface)** hingga selesai, lalu ketuk **Submit Subtes** untuk lanjut berurutan ke Subtes 2 hingga subtes terakhir.<br>4. Setelah subtes terakhir selesai, amati **Screen 4 (Final Result)** dan cek total XP profil. |
| **Expected Result** | 1. Subtes berjalan berurutan sesuai paket dengan timer aktif yang tidak bisa di-reset.<br>2. **Final Result** menampilkan: skor keseluruhan, skor tiap subtes, akurasi, breakdown benar/salah/kosong, durasi, estimasi skor, dan pembahasan.<br>3. Attempt tersimpan sebagai `1` sesi pada Tryout History dan total XP bertambah **`+100 XP`** (`XP_awal + 100`). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-07 — Pendaftaran TO Akbar Valid dengan Upload Bukti Syarat & Countdown Jadwal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-07` |
| **Modul / Fitur** | Full Tryout — TO Akbar Registration & Verification Flow |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Menu Exercise Banner TO Akbar (hlm. 24); Full Tryout §3 TO Akbar (hlm. 35–36) |
| **Preconditions** | 1. Terdapat jadwal **TO Akbar SNBT** yang akan berlangsung `H-2` dari tanggal pengujian.<br>2. Pengguna sudah menyiapkan gambar bukti syarat (Follow IG & TikTok Oyen, Like & Share poster, Repost konten edukasi, Tag 3 teman, Join komunitas). |
| **Test Data** | File bukti valid: `bukti_to_akbar.jpg` (`< 2 MB`). |
| **Test Steps** | 1. Buka tab **Exercise** dan ketuk banner informasi **TO Akbar** di bagian atas halaman.<br>2. Periksa daftar persyaratan pendaftaran dan teks peringatan batas daftar maksimal **H-1**.<br>3. Unggah seluruh bukti persyaratan yang diminta (`bukti_to_akbar.jpg`).<br>4. Ketuk tombol **Daftar TO Akbar**.<br>5. Verifikasi status pendaftaran setelah submit (dan setelah admin memverifikasi dalam batas `24 jam`). |
| **Expected Result** | 1. Banner TO Akbar menampilkan timer *countdown* menuju pelaksanaan dan peringatan teks pendaftaran maksimal **H-1**.<br>2. Bukti berhasil diunggah dan status pendaftaran berubah menjadi **Menunggu Verifikasi (maks. 24 jam)**.<br>3. Setelah diverifikasi, status berubah menjadi **Terdaftar** dan pengguna dapat mengakses TO Akbar tepat saat jadwal dibuka. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_07.mp4](./evidence/exercise/tc_exc_07.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-08 — Pertandingan Clash `Challenge Friend` via Link Berbagi & Match Result (`BUG-13`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-08` |
| **Modul / Fitur** | Clash — Challenge Friend (Deep Link) & Match Result |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Clash §1–§5, §7 (hlm. 47–50) |
| **Preconditions** | 1. Tersedia 2 akun aktif pada 2 perangkat (`User A` sebagai penantang, `User B` sebagai penerima).<br>2. Kedua perangkat terhubung ke internet stabil. |
| **Test Data** | Kategori: `SNBT`, Subtes: `Penalaran Umum`, Match Type: `Challenge Friend`. |
| **Test Steps** | 1. Pada perangkat `User A`, buka **Exercise → Clash**, pilih kategori `SNBT`, subtes `Penalaran Umum`, dan jenis **Challenge Friend**, lalu salin/bagikan tautan tantangan.<br>2. Pada perangkat `User B`, ketuk tautan tantangan tersebut untuk membuka aplikasi **Oyen Tembus PTN**.<br>3. Setelah *matchmaking* terhubung dan *countdown* selesai, kedua pengguna menjawab seluruh soal hingga pertandingan berakhir.<br>4. Amati layar **Match Result** pada kedua perangkat. |
| **Expected Result** | 1. *Deep link* tantangan diproses dengan benar, `User B` langsung masuk ke room Clash yang sama dan paket soal dimuat secara penuh *(regresi [BUG-13](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13))*.<br>2. Layar **Match Result** menampilkan status (`Victory`/`Defeat`/`Draw`), avatar lawan, skor pengguna & lawan, jumlah benar, akurasi, *best streak*, durasi, XP, Battle Points, dan Achievement (mis. `First Battle` / `First Victory` jika memenuhi trigger). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_08.mp4](./evidence/exercise/tc_exc_08.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-09 — Pengerjaan PawPlay Mode `Chill` Free (`5 Soal`, `Mix`) & Prioritas Rekomendasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-09` |
| **Modul / Fitur** | PawPlay — Mode Chill, Session Summary, Mistake Review & Recommendation |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PawPlay §1–§6, §9 (hlm. 50–53, 59, 61–63) |
| **Preconditions** | 1. Akun **Free** dengan sisa kuota difficulty `Mix` masih tersedia (`< 3x`).<br>2. Berada di tab **Exercise → PawPlay**. |
| **Test Data** | Mode: `Chill`, Jumlah soal: `5`, Difficulty: `Mix`, Subtes: `Pengetahuan Kuantitatif`. Jawaban: `3 benar`, `2 salah`. |
| **Test Steps** | 1. Pilih mode **Chill**, jumlah `5 soal`, difficulty **Mix**, dan subtes `Pengetahuan Kuantitatif`, lalu mulai sesi.<br>2. Verifikasi tidak ada batas waktu hitung mundur yang memaksa selesai (waktu bebas).<br>3. Jawab 3 soal benar dan 2 soal salah hingga sesi selesai.<br>4. Amati halaman **Session Summary**, **Performance Insight**, **Mistake Review**, dan urutan tombol **Recommendation**. |
| **Expected Result** | 1. **Session Summary** menampilkan: total soal (`5`), benar (`3`), salah (`2`), kosong (`0`), akurasi (`60%`), XP, waktu latihan, dan *best streak*.<br>2. **Mistake Review** menampilkan 2 soal yang salah beserta opsi: buka pembahasan, kerjakan ulang, buka materi terkait, dan tambah ke bookmark.<br>3. Rekomendasi utama menempatkan **`Review Mistakes`** pada urutan prioritas pertama (diikuti `Practice Weak Topic` → `Continue Learning` → `Practice Again`). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_09.mp4](./evidence/exercise/tc_exc_09.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-10 — Pemicu **Comeback Reward** Saat Pengguna Memperbaiki Kompetensi Lemah di PawPlay

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-10` |
| **Modul / Fitur** | PawPlay — Comeback Reward & Comeback Achievement |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | PawPlay §5, §7, §8 Comeback Reward (hlm. 61–62) |
| **Preconditions** | 1. Pada sesi PawPlay sebelumnya, pengguna menjawab salah pada kompetensi `Persamaan Kuadrat` (akurasi `20%`). |
| **Test Data** | Kompetensi: `Persamaan Kuadrat`. Sesi perbaikan: akurasi meningkat menjadi `100%`. |
| **Test Steps** | 1. Dari halaman **Mistake Review** sesi sebelumnya, buka **Pembahasan** dan **Materi Terkait** untuk kompetensi `Persamaan Kuadrat`.<br>2. Setelah membaca materi, pilih **Kerjakan Kembali** pada kompetensi tersebut.<br>3. Jawab soal-soal pada sesi perbaikan dengan benar sehingga akurasi meningkat signifikan (`20% → 100%`).<br>4. Selesaikan sesi dan periksa notifikasi reward serta Performance Insight. |
| **Expected Result** | 1. Sistem mendeteksi peningkatan performa terukur pada kompetensi yang sebelumnya salah.<br>2. Muncul notifikasi **Comeback Reward** serta insight/achievement **Comeback** pada Session Summary. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_10.mp4](./evidence/exercise/tc_exc_10.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-31 — Akses & Pemutaran Video Pembelajaran Eksklusif Tanpa Paywall pada Akun Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-31` |
| **Modul / Fitur** | Learning Center *(Premium)* — Video Pembelajaran Eksklusif |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §4 Struktur Modul, §5, §7 Premium Access (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di tab **Exercise → Learning Center** dengan koneksi internet stabil. |
| **Test Data** | Subtes: `Pengetahuan Kuantitatif` → topik yang memiliki **Video Pembelajaran Eksklusif** (atau bar **Alat Belajar → Video**). |
| **Test Steps** | 1. Buka salah satu modul/topik pada **Learning Center** dan ketuk tab/kartu **Video Pembelajaran**.<br>2. Pilih video materi berlabel Premium/eksklusif.<br>3. Putar video, uji kontrol pemutaran (*play/pause*, *seek/geser durasi*, *fullscreen*), lalu tonton hingga selesai.<br>4. Cek apakah progres menonton tercatat pada riwayat pembelajaran. |
| **Expected Result** | 1. Video terbuka penuh tanpa ikon gembok atau *paywall* upgrade.<br>2. Video dapat diputar dengan lancar (audio & visual sinkron), kontrol pemutar responsif.<br>3. Progres/riwayat tontonan tersimpan pada topik terkait di Learning Center. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_31.mp4](./evidence/exercise/tc_exc_31.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-32 — Pengerjaan Latihan Tingkat Lanjut (`Medium` & `Hard`) & Tampilan Pembahasan Mendalam

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-32` |
| **Modul / Fitur** | Learning Center *(Premium)* — Latihan Tingkat Lanjut & Pembahasan Mendalam |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Path Practice (hlm. 11–12); Learning Center §4 & §7 Premium Access (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di detail topik pada **Exercise → Learning Center**. |
| **Test Data** | Tingkat kesulitan: `Medium` (`Sedang`) dan `Hard` (`Sulit`) pada subtes `Penalaran Umum` / `Pengetahuan Kuantitatif`. |
| **Test Steps** | 1. Pada topik yang dipilih, pilih latihan soal tingkat **`Medium` (`Sedang`)**, kerjakan hingga selesai dan buka pembahasannya.<br>2. Ulangi dengan memilih latihan tingkat **`Hard` (`Sulit`)**, kerjakan hingga selesai.<br>3. Buka layar **Pembahasan Mendalam** pada soal yang dijawab benar maupun salah. |
| **Expected Result** | 1. Level **`Medium`** dan **`Hard`** terbuka penuh tanpa paywall bagi akun Premium.<br>2. Umpan balik benar/salah tampil sesuai jawaban, dan **Pembahasan Mendalam** menyajikan penjelasan langkah demi langkah konsep serta alasan opsi benar/salah secara lengkap.<br>3. Progres dan *mastery* topik terbarui setelah sesi selesai. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_32.mp4](./evidence/exercise/tc_exc_32.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-33 — Penggunaan AI Pembahasan Soal (Oyen AI) pada Layar Pembahasan Tanpa Batas Kuota Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-33` |
| **Modul / Fitur** | Learning Center / Tryout *(Premium)* — AI Pembahasan Soal (Oyen AI) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §4 & §7 Premium Access — *"Oyen AI, AI pembahasan soal"* (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada pada halaman pembahasan soal setelah mengerjakan latihan di Learning Center / Tryout. |
| **Test Data** | Pertanyaan lanjutan ke Oyen AI: `"Jelaskan langkah cepat untuk menyelesaikan soal ini dengan cara lain"`. |
| **Test Steps** | 1. Dari halaman pembahasan salah satu soal, ketuk tombol **Tanya Oyen / AI Pembahasan Soal**.<br>2. Pastikan konteks soal otomatis terlampir pada sesi chat AI.<br>3. Kirim pertanyaan lanjutan sesuai *Test Data*, lalu kirim minimal 2 pertanyaan *follow-up* berikutnya dalam percakapan yang sama maupun sesi baru. |
| **Expected Result** | 1. **AI Pembahasan Soal** terbuka langsung tanpa paywall maupun peringatan batas percakapan Free.<br>2. Oyen AI merespons relevan sesuai konteks soal yang sedang dibahas dengan penjelasan langkah yang jelas.<br>3. Pengguna Premium dapat melakukan tanya-jawab berulang secara lancar. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-34 — Filter Kesulitan & Status Penguasaan serta Akses Catatan Materi, Formula Pocket & Flash Cards

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-34` |
| **Modul / Fitur** | Learning Center — Filter Materi & Study Tools (Catatan, Formula Pocket, Flash Cards) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | Learning Center §5 Functional Requirements (hlm. 23) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Learning Center**. |
| **Test Data** | Filter kesulitan: `Mudah`, `Sedang`, `Sulit`; Filter status: `Belum mulai`; Catatan uji: `"Rumus cepat barisan aritmatika Un = a + (n-1)b"`. |
| **Test Steps** | 1. Terapkan filter tingkat kesulitan (`Mudah` → `Sedang` → `Sulit`) dan filter status penguasaan (`Belum mulai`), lalu amati daftar topik yang tampil.<br>2. Buka **Alat Belajar → Catatan Materi**, buat catatan baru berisi teks *Test Data*, simpan, lalu tutup dan buka kembali halaman Catatan.<br>3. Buka **Formula Pocket** dan **Flash Cards** (*Kartu Ilmu*), lalu buka salah satu kartu rumus/materi dan uji flip/navigasi antar kartu. |
| **Expected Result** | 1. Daftar topik tersaring akurat mengikuti kombinasi filter kesulitan dan status penguasaan.<br>2. Catatan baru berhasil tersimpan permanen dan muncul kembali saat dibuka ulang.<br>3. **Formula Pocket** dan **Flash Cards** memuat konten rumus/konsep secara utuh dan dapat dinavigasi tanpa error. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-35 — Fitur Kerjakan Soal Sejenis (Generate Langsung dari Pembahasan Mini Tryout)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-35` |
| **Modul / Fitur** | Mini Tryout *(Premium)* — Generate / Kerjakan Soal Sejenis dari Pembahasan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §6 Result — *"kerjakan soal sejenis (Premium) >> generate langsung dari pembahasan"* (hlm. 27) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Pengguna baru saja menyelesaikan `1` sesi **Mini Tryout** dan berada pada layar **Pembahasan** salah satu soal (mis. soal yang dijawab salah). |
| **Test Data** | Soal referensi pada subtes `Pengetahuan Kuantitatif` / `Penalaran Umum` kompetensi tertentu. |
| **Test Steps** | 1. Pada layar **Pembahasan** soal di hasil Mini Tryout, ketuk tombol **Kerjakan Soal Sejenis**.<br>2. Tunggu sistem memuat/men-generate soal sejenis.<br>3. Bandingkan kompetensi dan tipe soal baru terhadap soal referensi.<br>4. Jawab soal sejenis tersebut hingga selesai dan lihat pembahasannya. |
| **Expected Result** | 1. Fitur **Kerjakan Soal Sejenis** langsung terbuka tanpa paywall bagi akun Premium.<br>2. Sistem berhasil menampilkan soal latihan baru dengan **kompetensi/topik yang sama** namun bukan sekadar layar kosong atau error.<br>3. Jawaban pengguna dapat disubmit, dinilai benar/salah, dan menampilkan pembahasan. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-36 — Tampilan Lengkap Advance Deep Analysis — Mistake Pattern pada Akun Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-36` |
| **Modul / Fitur** | Mini Tryout / Full Tryout *(Premium)* — Advance Deep Analysis: Mistake Pattern |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §7 Advance Deep Analysis — Mistake Pattern (hlm. 27–29); Full Tryout §3 (hlm. 42) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Pengguna telah menyelesaikan `1` sesi **Mini Tryout** atau **Full Tryout** dengan minimal `3` jawaban salah (kombinasi pilihan Confidence Check `Yakin`, `Ragu-ragu`, dan `Menebak`). |
| **Test Data** | Sesi Tryout selesai dengan `>= 3` jawaban salah. |
| **Test Steps** | 1. Pada halaman hasil Tryout, buka bagian **Advance Deep Analysis → Mistake Pattern**.<br>2. Periksa komponen informasi yang ditampilkan (total kesalahan, distribusi kategori kesalahan seperti `Concept Error`, `Careless Error`, `Reading Error`, `Calculation Error`, `Guessing Error`, kategori dominan, serta subtes/kompetensi terdampak).<br>3. Ketuk salah satu kategori untuk melihat daftar soal terkait, jawaban pengguna vs jawaban benar, dan narasi analisis.<br>4. Uji tombol aksi pengguna: **Lihat Pembahasan**, **Masukkan ke Journal**, **Pelajari Materi Terkait**, dan **Kerjakan Soal Serupa**. |
| **Expected Result** | 1. Seluruh laporan **Mistake Pattern** terbuka penuh tanpa gembok/blur bagi pengguna Premium.<br>2. Jumlah total kesalahan sesuai dengan breakdown jawaban salah pada Result, lengkap dengan distribusi kategori, narasi interpretasi yang mudah dipahami, dan daftar soal terkait.<br>3. Seluruh tombol aksi pengguna berfungsi mengarahkan ke halaman tujuan yang tepat. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-37 — Tampilan Lengkap Advance Deep Analysis — Time Trap Alert & Accuracy vs Speed

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-37` |
| **Modul / Fitur** | Mini Tryout / Full Tryout *(Premium)* — Advance Deep Analysis: Time Trap & Accuracy vs Speed |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §7 Advance Deep Analysis — Time Trap Alert & Accuracy vs Speed (hlm. 29–31); Full Tryout §3 (hlm. 42) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Pengguna menyelesaikan sesi Mini/Full Tryout dengan variasi durasi pengerjaan (ada soal cepat `< 20 detik` dan ada soal sengaja dikerjakan lama `> 3 menit`). |
| **Test Data** | Sesi Tryout dengan durasi bervariasi per soal (`< 20 dtk` dan `> 3 mnt`). |
| **Test Steps** | 1. Dari halaman hasil Tryout, buka **Advance Deep Analysis → Time Trap Alert**.<br>2. Verifikasi data waktu per soal, rata-rata waktu pengerjaan, soal terlama, perbandingan terhadap acuan waktu, dan klasifikasi (`Time trap`, `Overthinking`, `Inefficient Solving`, `Unfinished Question`).<br>3. Pindah ke bagian **Accuracy vs Speed**.<br>4. Verifikasi persentase akurasi, rata-rata waktu, distribusi kuadran (`Fast & Accurate`, `Slow & Accurate`, `Fast but Inaccurate`, `Slow & Inaccurate`) per subtes, serta tombol aksi (lihat soal, latihan berwaktu, strategi pengerjaan). |
| **Expected Result** | 1. **Time Trap Alert** mendeteksi soal berdurasi `> 3 menit` dengan tepat dan menampilkan durasi aktual serta rekomendasi strategi.<br>2. **Accuracy vs Speed** menampilkan kuadran performa yang konsisten dengan akurasi dan kecepatan aktual pengguna beserta rekomendasi pengerjaan.<br>3. Seluruh CTA aksi (tinjau soal, latihan berwaktu, pelajari strategi) dapat dibuka dengan benar. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-38 — Navigasi Rekomendasi Pasca Tryout Premium ke 3 Topik Terlemah & Jurnal Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-38` |
| **Modul / Fitur** | Mini Tryout / Full Tryout *(Premium)* — Recommendation After Tryout |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | Mini Tryout §8 (hlm. 32); Full Tryout §4 Recommendation After Mini & Full Tryout (Premium) (hlm. 46) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif** dan berada pada halaman hasil Tryout yang memiliki minimal `1` jawaban salah. |
| **Test Data** | Halaman hasil Tryout dengan daftar 3 topik penguasaan terendah. |
| **Test Steps** | 1. Pada kartu rekomendasi **Tinjau soal yang salah di Jurnal**, ketuk **Simpan ke Jurnal** lalu **Buka Jurnal**.<br>2. Kembali ke halaman hasil Tryout; pada kartu **Perkuat 3 topik dengan penguasaan terendah**, ketuk salah satu topik yang direkomendasikan.<br>3. Kembali ke halaman hasil Tryout lalu ketuk **Lanjut ke Learning Path / Lanjutkan belajar**. |
| **Expected Result** | 1. Soal-soal salah tersimpan di **Oyen Journal** dan halaman Jurnal terbuka menampilkan daftar soal terkait.<br>2. Mengetuk salah satu dari **3 topik terlemah** langsung mengarahkan pengguna Premium ke materi/latihan topik tersebut di **Learning Center** tanpa paywall.<br>3. Tombol **Lanjutkan belajar** mengarahkan tepat ke jalur belajar personal di **Learning Path**. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-39 — Akses Katalog Full Tryout Premium Oyen & Soal Asli SNBT serta Tryout History

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-39` |
| **Modul / Fitur** | Full Tryout *(Premium)* — Premium Catalog, Soal Asli SNBT & Tryout History |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Full Tryout §2 Tryout Catalog & §4 Tryout History (hlm. 32, 36) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif** dan sudah pernah menyelesaikan minimal `1` paket Full Tryout.<br>2. Berada di **Exercise → Full Tryout** (kategori `UTBK SNBT`). |
| **Test Data** | Paket: `Premium Oyen` (lebih dari 1 paket) dan `Soal Asli SNBT`. |
| **Test Steps** | 1. Buka katalog **Full Tryout** pada kategori `UTBK SNBT`.<br>2. Verifikasi seluruh paket berlabel **Premium Oyen** dan **Soal Asli SNBT** berstatus terbuka (tidak terkunci paywall setelah percobaan gratis pertama).<br>3. Pilih salah satu paket Premium baru hingga masuk ke **Screen 2 — Exam Preparation**.<br>4. Kembali dan buka menu **Tryout History / Riwayat Pengerjaan** untuk membuka kembali hasil & analisis mendalam dari Tryout yang pernah diselesaikan. |
| **Expected Result** | 1. Seluruh paket **Premium Oyen** dan **Soal Asli SNBT** dapat diakses penuh tanpa batasan `1x gratis`.<br>2. **Screen 2 — Exam Preparation** menampilkan struktur subtes, durasi, aturan, dan tombol **Start** aktif.<br>3. **Tryout History** menampilkan seluruh riwayat sesi sebelumnya lengkap dengan hasil akhir, pembahasan, dan **Advance Deep Analysis** yang masih dapat dibuka kembali. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-40 — Pertandingan Clash Mode `Random Match` & `Public Challenge` hingga Match Result & Achievement

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-40` |
| **Modul / Fitur** | Clash — Random Match, Public Challenge & Battle Achievement |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Clash §2–§5, §7 Battle Achievement (hlm. 47–50) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dengan koneksi internet stabil.<br>2. Berada di **Exercise → Clash**. |
| **Test Data** | Kategori: `SNBT`, Subtes: `Penalaran Umum` / `Pengetahuan Kuantitatif`, Match Type: `Random Match` dan `Public Challenge`. |
| **Test Steps** | 1. Pilih kategori `SNBT`, pilih subtes, lalu pilih mode **`Random Match`**.<br>2. Tunggu proses *matchmaking* menemukan lawan (atau Rival Oyen selevel) dan *countdown* selesai.<br>3. Jawab seluruh soal duel hingga pertandingan berakhir dan amati layar **Match Result**.<br>4. Ulangi langkah 1–3 untuk mode **`Public Challenge`** (jika tersedia pada build). |
| **Expected Result** | 1. *Matchmaking* dan *countdown* berjalan mulus hingga soal tampil sinkron bersama indikator skor & timer per soal.<br>2. **Match Result** menampilkan status (`Victory`/`Defeat`/`Draw`), avatar & skor kedua pemain, jumlah benar, akurasi, *best streak*, durasi, XP, dan Battle Points.<br>3. Trigger **Battle Achievement** (mis. `First Battle`, `First Victory`, `Perfect Round`) tercatat jika kriteria terpenuhi. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-41 — PawPlay Mode `Chill` > 5 Soal & Difficulty `Easy`/`Medium`/`Hard` Tanpa Batas Kuota `3x`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-41` |
| **Modul / Fitur** | PawPlay *(Premium)* — Unlimited Quota, Custom Question Count (>5) & Exclusive Difficulty |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PawPlay §2A Chill (hlm. 53) & §3 Difficulty Selection (hlm. 59) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di **Exercise → PawPlay**. |
| **Test Data** | Sesi 1: Mode `Chill`, `10 soal`, Difficulty `Easy`.<br>Sesi 2: Mode `Chill`, `15`/`20 soal`, Difficulty `Medium`.<br>Sesi 3–4: Mode `Chill`, Difficulty `Hard` & `Mix` (lebih dari 3 sesi dalam sehari). |
| **Test Steps** | 1. Pada pengaturan PawPlay mode **Chill**, pilih jumlah soal `10` (atau opsi `> 5`) dan difficulty **`Easy`**, lalu mulai dan selesaikan sesi.<br>2. Ulangi dengan memilih difficulty **`Medium`** dan **`Hard`** pada subtes pilihan.<br>3. Lakukan lebih dari `3` sesi PawPlay berturut-turut (termasuk difficulty `Mix`) dalam hari yang sama. |
| **Expected Result** | 1. Opsi jumlah soal `> 5` (hingga batas maksimum Premium) serta seluruh pilihan difficulty **`Easy`**, **`Medium`**, **`Hard`** terbuka tanpa ikon gembok/paywall.<br>2. Setiap sesi memuat jumlah soal dan tingkat kesulitan yang sesuai pilihan.<br>3. Akun Premium dapat menjalankan sesi ke-4 dan seterusnya tanpa pemblokiran kuota `3x Free`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-42 — PawPlay Mode `Blitz` (Berwaktu) & `Endless` (Streak) hingga Summary, Insight & Achievement

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-42` |
| **Modul / Fitur** | PawPlay *(Premium)* — Mode Blitz & Mode Endless Happy Flow |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PawPlay §2B Blitz (hlm. 53), §2C Endless (hlm. 56), §4–§7 Summary, Insight & Achievement (hlm. 61–62) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di **Exercise → PawPlay**. |
| **Test Data** | Subtes: `Pengetahuan Kuantitatif`, Difficulty: `Medium` / `Mix`.<br>Mode 1: `Blitz`; Mode 2: `Endless` (jawab benar minimal 3 soal beruntun). |
| **Test Steps** | 1. Pilih mode **`Blitz`**, pilih subtes & difficulty, lalu tekan **Mulai**.<br>2. Jawab soal sebanyak mungkin sebelum timer habis hingga sesi berakhir dan amati **Session Summary**.<br>3. Kembali ke PawPlay, pilih mode **`Endless`**, lalu jawab benar minimal `3` soal beruntun untuk melihat kenaikan indikator *streak*, kemudian akhiri sesi.<br>4. Periksa **Session Summary**, **Performance Insight** (`Speed Improvement`, `Consistency`, `New Record`), **Mistake Review**, dan **PawPlay Achievement** (`Focus Mode`, `Accuracy Milestone`, `Personal Best`). |
| **Expected Result** | 1. Mode **`Blitz`** menampilkan timer hitung mundur aktif dan terus menyajikan soal baru secepat pengguna menjawab hingga waktu selesai.<br>2. Mode **`Endless`** terus menyajikan soal selama streak terjaga serta menampilkan penghitung *streak* secara real-time.<br>3. Kedua mode menampilkan **Session Summary** lengkap (total soal, benar, salah, kosong, akurasi, XP, waktu latihan, *best streak*), **Performance Insight**, serta **Achievement** yang sesuai kondisi sesi. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## 2.3 Detail Test Case — Negative Cases

---

### TC-EXC-11 — Pencarian Materi dengan Kata Kunci Tidak Ditemukan, Spasi Kosong, atau Karakter Spesial (`BUG-02`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-11` |
| **Modul / Fitur** | Learning Center — Search Input Validation |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §5 Pencarian Materi (hlm. 23) |
| **Preconditions** | 1. Pengguna berada di tab **Exercise** dan kolom pencarian berfungsi menerima input. |
| **Test Data** | Input 1: `"xyz123materitidakada"`; Input 2: `"     "` (hanya spasi); Input 3: `"<script>alert(1)</script> @#$%^&*"`. |
| **Test Steps** | 1. Ketik Input 1 pada kolom pencarian materi.<br>2. Hapus dan ketik Input 2 (hanya spasi).<br>3. Hapus dan ketik Input 3 (karakter spesial/script tag). |
| **Expected Result** | 1. Input 1 menampilkan *empty state* yang informatif (mis. `"Materi tidak ditemukan"`), bukan layar kosong/error *(terkait [BUG-02](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02))*.<br>2. Input 2 di-trim sehingga tidak merusak tampilan daftar atau memicu query error.<br>3. Input 3 disanitasi dengan aman; aplikasi tidak *crash*, tidak mengeksekusi script, dan menampilkan *empty state*. |
| **Actual Result** | Pencarian materi dengan kata kunci tidak ditemukan, spasi kosong, maupun karakter spesial ditangani dengan benar sesuai ekspektasi tanpa error/crash (terdokumentasi pada video evidence yang sama dengan `TC-EXC-01`). |
| **Evidence** | [tc_exc_01.mp4](./evidence/exercise/tc_exc_01.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-12 — Penolakan Pindah ke Soal Berikutnya Setelah Menjawab Tanpa Memilih Confidence Check

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-12` |
| **Modul / Fitur** | Mini Tryout — Mandatory Confidence Check Enforcement |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Mini Tryout §4 Confidence Check (hlm. 26) |
| **Preconditions** | 1. Pengguna sedang berada di soal nomor `1` pada sesi **Mini Tryout** aktif. |
| **Test Data** | Pilihan jawaban: `A` (dipilih), Confidence Check: *tidak dipilih*. |
| **Test Steps** | 1. Pilih opsi jawaban `A` pada soal nomor `1`.<br>2. Jangan memilih opsi Confidence Check (`Yakin` / `Ragu-ragu` / `Menebak`).<br>3. Ketuk tombol **Soal Berikutnya / Next** dan coba ketuk nomor `2` pada **Question Navigator**. |
| **Expected Result** | 1. Sistem **memblokir** perpindahan ke soal berikutnya selama jawaban terisi namun Confidence Check belum dipilih.<br>2. Muncul pesan/highlight peringatan agar pengguna memilih tingkat keyakinan terlebih dahulu (kecuali jika jawaban dikosongkan dan pengguna memilih tombol **Skip**). |
| **Actual Result** | Sistem menolak perpindahan ke soal berikutnya sebelum pengguna memilih Confidence Check sesuai ekspektasi pengujian (terdokumentasi pada video evidence yang sama dengan `TC-EXC-06`). |
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-13 — Penolakan Akses Fitur Premium Exercise oleh Pengguna Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-13` |
| **Modul / Fitur** | Exercise — Premium Access Control (Learning Center, Mini TO, Full TO) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Learning Center §7 (hlm. 24); Mini Tryout §6–§8 (hlm. 27, 32); Full Tryout §2, §4 (hlm. 32–36) |
| **Preconditions** | 1. Pengguna login dengan akun **Free** (tanpa langganan/trial Premium aktif) dan telah menyelesaikan `1` Mini Tryout. |
| **Test Data** | Akun Free: `qa.free@oyen.test`. |
| **Test Steps** | 1. Pada **Learning Center**, ketuk **Video Pembelajaran Eksklusif**, **Latihan Tingkat Lanjut**, dan **AI Pembahasan Soal**.<br>2. Pada halaman hasil **Mini Tryout**, ketuk **Advance Deep Analysis** dan tombol **Kerjakan Soal Sejenis** pada pembahasan.<br>3. Pada katalog **Full Tryout**, ketuk paket berlabel **Premium Oyen**. |
| **Expected Result** | 1. Seluruh fitur Premium tersebut berstatus terkunci (ikon gembok/badge Premium) dan **tidak dapat diakses**.<br>2. Setiap ketukan memunculkan *paywall* / prompt ajakan upgrade ke **Oyen Premium** tanpa membocorkan konten Premium di belakang layar. |
| **Actual Result** | Screenshot evidence layar **PawPlay (Mode Chill)** telah dilampirkan: pada pilihan **Jumlah soal**, opsi `5 soal` aktif terpilih, sedangkan opsi berbayar `10 soal`, `15 soal`, dan `20 soal` tampil terkunci dengan ikon gembok *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_13.jpeg](./evidence/exercise/tc_exc_13.jpeg) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-14 — Penolakan Pendaftaran TO Akbar Tanpa Bukti Syarat atau File Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-14` |
| **Modul / Fitur** | Full Tryout — TO Akbar Upload Validation |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout §3 TO Akbar (hlm. 35–36) |
| **Preconditions** | 1. Pengguna berada pada formulir pendaftaran **TO Akbar** (masih dalam periode sebelum H-1). |
| **Test Data** | Kasus A: Tidak mengunggah file bukti apapun.<br>Kasus B: Mengunggah file non-gambar (`dokumen.exe` / `script.txt`) atau file melebihi batas ukuran (mis. `25 MB`). |
| **Test Steps** | 1. Tanpa mengunggah bukti persyaratan, ketuk tombol **Daftar TO Akbar**.<br>2. Unggah sebagian bukti saja (mis. hanya 1 dari persyaratan yang wajib), lalu ketuk **Daftar TO Akbar**.<br>3. Coba unggah file berformat tidak didukung (`.exe`/`.txt`) atau berukuran terlalu besar (`25 MB`). |
| **Expected Result** | 1. Tombol **Daftar TO Akbar** nonaktif atau menolak submit dengan pesan validasi bahwa seluruh bukti persyaratan wajib diunggah terlebih dahulu.<br>2. File berformat tidak valid atau melebihi batas ukuran ditolak dengan pesan error yang jelas dan tidak tersimpan ke server. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_14.mp4](./evidence/exercise/tc_exc_14.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-EXC-15 — Penolakan Perubahan Jawaban Setelah Sesi Terkunci & Pencegahan Reset Timer

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-15` |
| **Modul / Fitur** | Full Tryout — Strict Simulation Lock & Timer Integrity |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout (hlm. 41) |
| **Preconditions** | 1. Pengguna mengerjakan paket **Full Tryout** dengan mode simulasi ketat (multi-subtes). |
| **Test Data** | Subtes 1 telah di-submit; saat ini berada pada Subtes 2 dengan sisa waktu `14:30`. |
| **Test Steps** | 1. Saat timer Subtes 2 menunjukkan `14:30`, tutup tampilan atau tekan tombol *Back* lalu buka kembali sesi — amati apakah timer dapat di-reset.<br>2. Coba kembali ke Subtes 1 yang sudah di-submit untuk mengubah pilihan jawaban.<br>3. Setelah seluruh subtes selesai/terkunci, coba akses kembali layar soal (melalui *back navigation* atau *deep link*) untuk mengubah jawaban. |
| **Expected Result** | 1. Timer **tidak pernah ter-reset** kembali ke durasi awal.<br>2. Pengguna **tidak dapat** kembali mengedit jawaban pada Subtes 1 maupun mengubah jawaban setelah sesi berakhir/terkunci; permintaan ubah jawaban ke backend ditolak (`403`/`400`). |
| **Actual Result** | Timer tidak dapat di-reset dan jawaban tidak dapat diubah setelah sesi/subtes terkunci sesuai ekspektasi pengujian (terdokumentasi pada video evidence yang sama dengan `TC-EXC-12` / `TC-EXC-06`). |
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-16 — Penanganan Deep Link `Challenge Friend` Kedaluwarsa, Rusak, atau Room Penuh (`BUG-13`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-16` |
| **Modul / Fitur** | Clash — Invalid / Expired Challenge Link Handling |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Clash §2–§3 (hlm. 47) |
| **Preconditions** | 1. Pengguna login pada aplikasi **Oyen Tembus PTN**. |
| **Test Data** | Link A: Tautan tantangan dari room yang sudah selesai/kedaluwarsa.<br>Link B: Tautan dengan token dimodifikasi (`.../clash/invalid_id_999`).<br>Link C: Tautan room yang sudah terisi penuh (2 pemain). |
| **Test Steps** | 1. Buka **Link A** melalui browser/chat.<br>2. Buka **Link B** melalui browser/chat.<br>3. Buka **Link C** saat `User A` dan `User B` sudah memulai pertandingan. |
| **Expected Result** | 1. Aplikasi **tidak** *hang*, *blank screen*, atau *infinite loading* *(regresi [BUG-13](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13))*.<br>2. Untuk setiap kasus, sistem menampilkan pesan error spesifik dan ramah (mis. `"Tantangan sudah berakhir"`, `"Tautan tantangan tidak valid"`, `"Room sudah penuh"`) disertai tombol CTA kembali ke lobby **Clash**. |
| **Actual Result** | Masih gagal (*reproducible*, terkait [BUG-13](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13)): tautan tantangan teman yang dibagikan hanya berbentuk **plain text** (bukan *deep link* yang dapat diklik/diproses aplikasi) sehingga gagal membuka atau menangani sesi tantangan (terdokumentasi pada video evidence yang sama dengan `TC-EXC-08`). |
| **Evidence** | [tc_exc_08.mp4](./evidence/exercise/tc_exc_08.mp4) |
| **Status** | `Fail` |

---

### TC-EXC-17 — Penolakan Akses Difficulty `Easy`/`Medium`/`Hard` & Jumlah Soal `> 5` di PawPlay Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-17` |
| **Modul / Fitur** | PawPlay — Entitlement Gate (Difficulty & Chill Question Limit) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | PawPlay §2A Chill (hlm. 53) & §3 Difficulty Selection (hlm. 59) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Free** dan berada di halaman pengaturan sesi **PawPlay**. |
| **Test Data** | Difficulty: `Easy`, `Medium`, `Hard`; Mode `Chill` opsi jumlah soal: `10` / `15` / `20`. |
| **Test Steps** | 1. Pilih mode **Chill** lalu coba pilih jumlah soal `10` (atau opsi lain `> 5`).<br>2. Pada bagian **Difficulty Selection**, ketuk masing-masing opsi **Easy**, **Medium**, dan **Hard**.<br>3. Coba tekan tombol **Mulai Latihan**. |
| **Expected Result** | 1. Opsi jumlah soal `> 5` pada mode `Chill` dan seluruh opsi difficulty **`Easy`**, **`Medium`**, **`Hard`** menampilkan indikator terkunci (**Premium**).<br>2. Mengetuk opsi tersebut memunculkan *upgrade prompt/paywall* ke Premium dan mencegah sesi dimulai dengan konfigurasi Premium. |
| **Actual Result** | Sesuai ekspektasi *(diuji pada perangkat Realme 5 Pro / `RMX1971` melalui Mobile MCP)*:<br>1. Pada halaman **Latihan → PawPlay** mode **Chill** (akun Free), opsi `5` soal dan difficulty **`Campuran`** (*Mix*, tertulis `"3/3 gratis tersisa"`) terbuka, sedangkan opsi jumlah soal **`10`**, **`15`**, **`20`** serta opsi difficulty **`Mudah`** (*Easy*), **`Sedang`** (*Medium*), dan **`Sulit`** (*Hard*) seluruhnya menampilkan ikon gembok terkunci.<br>2. Mengetuk masing-masing opsi **`10`**, **`15`**, **`20`** soal maupun **`Mudah`**, **`Sedang`**, **`Sulit`** langsung memunculkan modal paywall **"Fitur Premium"** (*"Tingkatkan ke Premium untuk menikmati fitur ini dan akses tanpa batas ke semua materi"*) dengan tombol CTA **`Lihat Paket Premium`** dan **`Nanti Saja`**.<br>3. Setelah modal ditutup, pilihan tetap terkunci pada konfigurasi Free (`5` soal & **`Campuran`**) sehingga pengguna tidak dapat memulai sesi dengan konfigurasi Premium. |
| **Evidence** | - [tc_exc_17_1_pawplay_locked.png](./evidence/exercise/tc_exc_17_1_pawplay_locked.png)<br>- [tc_exc_17_2_chill_10_paywall.png](./evidence/exercise/tc_exc_17_2_chill_10_paywall.png)<br>- [tc_exc_17_3_difficulty_paywall.png](./evidence/exercise/tc_exc_17_3_difficulty_paywall.png) |
| **Status** | `Pass` |

---

### TC-EXC-18 — Penolakan Memulai Ujian/Match Saat Status Koneksi Offline

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-18` |
| **Modul / Fitur** | Full Tryout (Exam Preparation) & Clash (Matchmaking) — Network Guard |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout Screen 2 Exam Preparation — Status Koneksi (hlm. 39); Clash §1 & §3 (hlm. 47) |
| **Preconditions** | 1. Pengguna berada di **Screen 2 — Exam Preparation** Full Tryout atau lobby **Clash**.<br>2. Aktifkan *Airplane Mode* / matikan Wi-Fi & data seluler. |
| **Test Data** | Status jaringan: `Offline` (0 kbps). |
| **Test Steps** | 1. Pada layar **Exam Preparation** Full Tryout, amati indikator **Status Koneksi** lalu tekan tombol **Start**.<br>2. Pindah ke **Clash**, pilih kategori & subtes, lalu tekan **Cari Lawan (Random Match)**. |
| **Expected Result** | 1. Indikator **Status Koneksi** di Exam Preparation langsung menampilkan status **Offline / Tidak Terhubung**, tombol **Start** dinonaktifkan atau menampilkan pesan peringatan koneksi sebelum timer/kuota terpotong.<br>2. Pada **Clash**, *matchmaking* tidak berjalan dan menampilkan pesan `"Koneksi internet diperlukan untuk mode Clash"` beserta tombol **Coba Lagi**. |
| **Actual Result** | Penanganan penolakan memulai ujian/match saat perangkat offline tidak sesuai ekspektasi (terdokumentasi pada video evidence). |
| **Evidence** | [tc_exc_18.mp4](./evidence/exercise/tc_exc_18.mp4) |
| **Status** | `Fail` |

---

### TC-EXC-43 — Penolakan / Handling Akses Kategori Ujian Berstatus `Segera` (`Ujian Mandiri`, `Kedinasan`, `TKA`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-43` |
| **Modul / Fitur** | Learning Center / Exercise — Coming Soon Exam Category Guard |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §2 (hlm. 22); Menu Exercise Dropdown (hlm. 24–25) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di tab **Exercise** (baik pada dropdown **Learning Center** maupun tab kategori **Full Tryout**). |
| **Test Data** | Kategori berstatus `Segera`: `Ujian Mandiri`, `Kedinasan`, `TKA SMA`, `TKA Mata Pelajaran Pilihan`. |
| **Test Steps** | 1. Buka dropdown **Kategori Pembelajaran** pada tab **Exercise**.<br>2. Ketuk masing-masing kategori berlabel `Segera` (`Ujian Mandiri`, `Kedinasan`, `TKA SMA`, `TKA Mata Pelajaran Pilihan`).<br>3. Buka juga katalog **Full Tryout** lalu ketuk tab `Ujian Mandiri`, `Kedinasan`, dan `TKA`. |
| **Expected Result** | 1. Aplikasi **tidak** *crash*, *blank screen*, atau memuat data kosong dengan error mentah.<br>2. Opsi berstatus `Segera` tidak dapat dipilih secara paksa atau menampilkan pesan/halaman *empty state* yang jelas (`"Segera hadir"`) sambil menjaga kategori aktif (`UTBK SNBT`) tetap utuh saat pengguna kembali. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-44 — Penolakan Simpan Catatan Materi Kosong & Pencarian Tidak Valid pada Formula Pocket (`BUG-20`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-44` |
| **Modul / Fitur** | Learning Center — Study Tools Input Validation (Catatan & Formula Pocket) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §5 — Catatan Materi & Formula Pocket (hlm. 23) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Learning Center → Alat Belajar**. |
| **Test Data** | Catatan: `""` (kosong) dan `"     "` (spasi saja).<br>Formula Pocket search: `"rumus_tidak_ada_999"` dan `"!@#$%^&*()"`. |
| **Test Steps** | 1. Buka **Catatan Materi**, ketuk tambah catatan, biarkan judul/isi kosong atau hanya berisi spasi (`"     "`), lalu ketuk **Simpan**.<br>2. Buka **Formula Pocket**, ketuk kolom pencarian rumus, lalu masukkan `"rumus_tidak_ada_999"` dan `"!@#$%^&*()"`.<br>3. Masukkan pula kata kunci rumus yang valid (mis. `"pythagoras"` atau `"logaritma"`) untuk memverifikasi respons filter pencarian. |
| **Expected Result** | 1. Sistem **menolak** menyimpan catatan kosong/spasi saja (tombol Simpan nonaktif atau muncul pesan validasi wajib isi).<br>2. Kolom pencarian **Formula Pocket** aktif memfilter hasil *(regresi [BUG-20](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-20))*, menampilkan *empty state* `"Rumus tidak ditemukan"` untuk input tidak valid, dan tidak *crash* pada karakter spesial. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-45 — Penolakan Input Kosong/Ekstrem & Penanganan Gagal Jaringan pada AI Pembahasan Soal Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-45` |
| **Modul / Fitur** | Learning Center / Tryout *(Premium)* — AI Pembahasan Soal Negative Handling |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §4 & §7 — AI Pembahasan Soal (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada pada layar chat **AI Pembahasan Soal**. |
| **Test Data** | Input 1: `""` / `"   "` (kosong/spasi).<br>Input 2: Teks karakter acak ekstrem (`> 1.500` karakter + simbol `<script>`).<br>Input 3: Kirim pertanyaan valid saat internet dimatikan (*Airplane Mode*). |
| **Test Steps** | 1. Biarkan kolom chat kosong atau ketik spasi saja, lalu coba ketuk tombol **Kirim**.<br>2. Tempel (*paste*) Input 2 ke kolom chat dan kirim.<br>3. Matikan koneksi internet perangkat, ketik `"Kenapa jawabannya B?"`, lalu ketuk **Kirim**. |
| **Expected Result** | 1. Pesan kosong/hanya spasi **tidak dapat dikirim** (tombol Kirim nonaktif).<br>2. Input ekstrem/karakter spesial disanitasi atau dibatasi dengan pesan batas karakter tanpa membuat aplikasi *freeze* atau *crash*.<br>3. Saat *offline*, muncul pesan kegagalan pengiriman yang jelas disertai tombol **Coba Lagi / Kirim Ulang**, bukan *infinite loading*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-46 — Penolakan Pemilihan/Penggantian Paket Soal Daily Mini Tryout Secara Manual oleh Pengguna

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-46` |
| **Modul / Fitur** | Mini Tryout — Daily Challenge Selection Rule |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Mini Tryout §1 Aturan — *"Tantangan mini tryout ditentukan oleh pihak Oyen dan tidak bisa dipilih oleh user"* (hlm. 25) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di halaman **Exercise → Mini Tryout (Daily TO)**. |
| **Test Data** | Hari uji: mis. `Kamis` (jadwal aktif `Pengetahuan Kuantitatif`), jadwal terkunci hari lain (`Jumat LBI`, `Sabtu LBE`, dst.). |
| **Test Steps** | 1. Pada halaman **Daily Mini Tryout**, coba ketuk subtes/jadwal hari mendatang atau hari lain yang bukan jadwal harian aktif.<br>2. Periksa apakah terdapat opsi memilih sendiri subtes/soal pada paket **Daily TO**.<br>3. Jika pengguna sudah menyelesaikan percobaan ke-1 hari ini lalu melakukan *retry*, periksa apakah skor *retry* menimpa peringkat harian percobaan pertama. |
| **Expected Result** | 1. Pengguna (termasuk akun **Premium**) **tidak dapat** memilih atau mengganti paket soal **Daily Mini Tryout** di luar jadwal yang ditetapkan sistem Oyen.<br>2. Jadwal hari mendatang berstatus terkunci dengan *countdown* waktu buka.<br>3. Percobaan ulang (*retry*) hanya dicatat sebagai latihan/attempt terpisah dan **tidak** menimpa atau memanipulasi hasil/peringkat harian percobaan pertama. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-47 — Peringatan/Konfirmasi Ketat Saat Submit Tryout Ketika Masih Ada Soal Belum Dijawab

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-47` |
| **Modul / Fitur** | Mini Tryout & Full Tryout — Incomplete Submission Guard |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Mini Tryout §3–§4 (hlm. 26); Full Tryout Screen 3 — *Status belum dijawab, Submit subtes* (hlm. 39, 41) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan sedang mengerjakan **Mini Tryout** atau salah satu subtes **Full Tryout**.<br>2. Baru menjawab sebagian soal (mis. `3` dari `20` soal terjawab; `17` soal masih kosong). |
| **Test Data** | Total soal: `20`; Terjawab: `3`; Belum dijawab: `17`. |
| **Test Steps** | 1. Buka **Question Navigator** dan periksa pembedaan indikator visual antara soal terjawab dan belum dijawab.<br>2. Langsung ketuk tombol **Submit / Submit Subtes** meskipun masih ada `17` soal kosong.<br>3. Pada dialog konfirmasi yang muncul, ketuk **Batal / Kembali Mengerjakan**.<br>4. Pastikan jawaban yang sudah terisi tetap aman dan pengguna bisa melanjutkan pengerjaan. |
| **Expected Result** | 1. **Question Navigator** menandai dengan jelas mana soal yang terjawab dan mana yang belum dijawab.<br>2. Sistem **tidak** langsung mengakhiri ujian tanpa konfirmasi; muncul dialog peringatan tegas yang menyebutkan jumlah soal belum dijawab (`17 soal belum dijawab`).<br>3. Menekan **Batal** mengembalikan pengguna ke layar soal tanpa menghilangkan jawaban sebelumnya dan tanpa menghentikan/me-reset timer. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-48 — Penolakan Melompati Urutan Subtes Secara Acak pada Full Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-48` |
| **Modul / Fitur** | Full Tryout — Sequential Subtest Enforcement |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout *"User mengerjakan subtes sesuai urutan yang ditentukan paket"* (hlm. 41) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan sedang mengerjakan **Subtes 1 (`Penalaran Umum`)** dari `7` subtes pada paket **Full Tryout** (`Simulasi SNBT`). |
| **Test Data** | Subtes aktif: `Subtes 1/7`; Target lompatan tidak valid: `Subtes 3/7` atau `Subtes 7/7`. |
| **Test Steps** | 1. Saat masih berada di **Subtes 1** (belum menekan **Submit Subtes**), coba akses daftar/progress subtes.<br>2. Coba ketuk langsung **Subtes 3** atau **Subtes 7** untuk melompati urutan.<br>3. Setelah men-submit Subtes 1 dan masuk ke **Subtes 2**, coba ketuk kembali **Subtes 1** atau melompat ke **Subtes 4**. |
| **Expected Result** | 1. Sistem **menolak** perpindahan acak ke subtes lain yang belum gilirannya (`Subtes 3..7` berstatus terkunci hingga subtes sebelumnya selesai).<br>2. Subtes yang sudah di-submit (`Subtes 1`) berstatus selesai/terkunci dan tidak dapat dibuka ulang saat mengerjakan `Subtes 2`.<br>3. Alur pengerjaan wajib mengikuti urutan subtes paket secara berurutan (`1 → 2 → ... → 7`). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-49 — Pembatalan Matchmaking (`Cancel`) & Penanganan Timeout Lawan pada Clash

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-49` |
| **Modul / Fitur** | Clash — Matchmaking Cancel & Opponent Search Timeout |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Clash §3 Match Flow — Matchmaking (hlm. 47) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Clash**. |
| **Test Data** | Match Type: `Random Match` / `Public Challenge` pada subtes pilihan. |
| **Test Steps** | 1. Mulai pencarian lawan (`Matchmaking`) pada mode **Random Match**.<br>2. Sebelum lawan ditemukan, segera ketuk tombol **Batal / Cancel** (atau tombol *Back*).<br>3. Verifikasi bahwa pengguna benar-benar keluar dari antrean matchmaking (tidak tiba-tiba ditarik masuk ke pertandingan setelah batal).<br>4. Mulai kembali pencarian pada mode **Public Challenge** di kondisi tidak ada lawan bergabung hingga melewati batas waktu tunggu (*timeout*). |
| **Expected Result** | 1. Menekan **Batal** segera menghentikan pencarian, mengembalikan pengguna ke lobby **Clash**, dan tidak mencatat kekalahan (`Defeat`) maupun pengurangan Battle Points.<br>2. Jika batas waktu tunggu habis tanpa lawan, sistem menghentikan matchmaking secara *graceful* dengan pesan informatif (mis. `"Lawan tidak ditemukan, coba lagi"` atau opsi melawan Rival Oyen) tanpa *infinite loading*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-50 — Penolakan Mulai Sesi PawPlay Tanpa Pilihan Wajib & Konfirmasi Keluar di Tengah Sesi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-50` |
| **Modul / Fitur** | PawPlay — Setup Validation & Mid-Session Exit Handling |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | PawPlay §3 Difficulty & Subtes Selection (hlm. 59); §4 Session Summary (hlm. 61) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → PawPlay**. |
| **Test Data** | Kasus A: Subtes/kompetensi dikosongkan (tidak dipilih) saat setup.<br>Kasus B: Mode `Chill` `10 soal`, pengguna keluar paksa lewat tombol `Back/Keluar` pada soal ke-`2` (baru jawab 1 soal). |
| **Test Steps** | 1. Pada halaman setup **PawPlay**, coba tekan tombol **Mulai** tanpa memilih subtes/kompetensi wajib (atau deselect pilihan default jika memungkinkan).<br>2. Mulai sesi `Chill` `10 soal` dengan pilihan valid, jawab soal nomor `1`, lalu pada soal nomor `2` tekan tombol **Keluar / Back**.<br>3. Amati dialog konfirmasi keluar; pilih **Batal** terlebih dahulu lalu tekan **Keluar / Back** lagi dan konfirmasi **Keluar Sesi**. |
| **Expected Result** | 1. Pada Kasus A, tombol **Mulai** nonaktif atau menampilkan pesan validasi untuk memilih subtes/kompetensi terlebih dahulu.<br>2. Pada Kasus B, menekan tombol keluar memunculkan dialog konfirmasi agar pengguna tidak keluar tidak sengaja; memilih **Batal** mempertahankan progres soal yang sedang berjalan.<br>3. Jika pengguna mengonfirmasi **Keluar Sesi**, sesi dihentikan dengan bersih tanpa *crash* dan tidak memberikan achievement penyelesaian penuh (mis. `Focus Mode` / `Personal Best` palsu). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## 2.4 Detail Test Case — Boundary Cases

---

### TC-EXC-19 — Batas Kuota Free Difficulty `Mix` di PawPlay: Sesi ke-`3` vs Sesi ke-`4`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-19` |
| **Modul / Fitur** | PawPlay — Free Quota Boundary (`Mix = 3x Free`) |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | PawPlay §3 Difficulty Selection — *"Mix (Cuman bisa 3x Free)"* (hlm. 59) |
| **Preconditions** | 1. Akun **Free** baru dengan pemakaian PawPlay difficulty `Mix` = `0x`. |
| **Test Data** | Nilai batas: `N = 2` (di bawah batas), `N = 3` (tepat di batas), `N = 4` (melebihi batas). |
| **Test Steps** | 1. Selesaikan sesi ke-1 dan sesi ke-2 PawPlay menggunakan difficulty **Mix**.<br>2. Mulai dan selesaikan sesi ke-3 (`N = 3`) dengan difficulty **Mix**.<br>3. Setelah sesi ke-3 selesai, coba mulai sesi ke-4 (`N = 4`) dengan difficulty **Mix**. |
| **Expected Result** | 1. Sesi ke-1, ke-2, dan ke-3 (`N = 3`) **berhasil** dijalankan hingga selesai, dengan indikator sisa kuota berkurang akurat (`3 → 2 → 1 → 0`).<br>2. Pada percobaan sesi ke-4 (`N = 4`), difficulty **Mix** terkunci dan menampilkan pesan bahwa kuota `3x Free` telah habis beserta CTA upgrade ke **Premium**. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-20 — Batas Jumlah Soal Mode `Chill` (`5` vs `6`) & Konsistensi Label Drill (`50` vs `10`) (`BUG-08`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-20` |
| **Modul / Fitur** | PawPlay (`Chill`) & Learning Center (`Drill`) — Question Count Boundary |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Learning Center §3 (hlm. 22); PawPlay §2A Chill — *"Jumlah soal 5 (gratis) sisanya premium"* (hlm. 53) |
| **Preconditions** | 1. Akun **Free** aktif di tab **Exercise**. |
| **Test Data** | PawPlay Chill: `5 soal` (batas atas Free) vs `6 soal` (batas bawah Premium).<br>Learning Center Drill: topik `PPU - Antonim` dengan label `50 soal`. |
| **Test Steps** | 1. Pada PawPlay mode **Chill**, pilih `5 soal` dan mulai sesi — verifikasi jumlah soal aktual tepat `5`.<br>2. Coba pilih `6 soal` (atau opsi tepat di atas 5) pada akun Free, lalu ulangi pengujian yang sama pada akun **Premium**.<br>3. Buka Learning Center topik `PPU - Antonim` (label `50 soal`), tekan **Drill topik ini**, dan cek indikator total soal. |
| **Expected Result** | 1. Akun Free dapat mengerjakan tepat **`5 soal`** (`1/5` s.d. `5/5`), sedangkan `6 soal` terkunci untuk Free namun terbuka penuh untuk **Premium**.<br>2. Pada fitur Drill, jumlah soal yang dimuat sesuai dengan label tombol (`50 soal`) **atau** tombol secara transparan menyebutkan batas per sesi (mis. `"Drill 10 dari 50 soal"`), sehingga tidak terjadi *mismatch* diam-diam *(regresi [BUG-08](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08))*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-21 — Batas Waktu Pendaftaran TO Akbar (Tepat H-1 vs Lewat H-1) & Pengumuman Ranking H+1

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-21` |
| **Modul / Fitur** | Full Tryout — TO Akbar Time Window Boundary |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Full Tryout §3 TO Akbar — *"pendaftaran maksimal H-1"*, *"Hasil dan ranking diumumkan H+1"* (hlm. 35–36) |
| **Preconditions** | 1. Environment staging/QA dengan jadwal TO Akbar dapat dikonfigurasi pada tanggal `T` (mis. `20 Mei 2026 08:00 WIB`). |
| **Test Data** | Waktu uji 1: `T - 1 hari` pukul `23:55 WIB` (H-1 valid).<br>Waktu uji 2: `T` pukul `00:01 WIB` (melewati H-1).<br>Waktu uji 3: Selesai ujian pada `T`, cek hasil pada `T` vs `T + 1 hari` (H+1). |
| **Test Steps** | 1. Dengan akun `User 1`, lakukan pendaftaran TO Akbar + upload bukti pada `H-1 23:55 WIB`.<br>2. Dengan akun `User 2`, coba mendaftar pada `Hari-H 00:01 WIB`.<br>3. Setelah `User 1` menyelesaikan TO Akbar pada Hari-H, cek halaman Ranking pada Hari-H, lalu cek kembali pada `H+1`. |
| **Expected Result** | 1. Pendaftaran `User 1` pada `H-1 23:55 WIB` **diterima**.<br>2. Pendaftaran `User 2` pada `Hari-H 00:01 WIB` **ditolak** dengan pesan bahwa pendaftaran telah ditutup (maksimal H-1).<br>3. Pada Hari-H, ranking belum diumumkan (status menunggu H+1); pada **H+1**, hasil dan ranking muncul dan hanya membandingkan peserta pada **periode TO Akbar yang sama**. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-22 — Timer Ujian Mencapai Tepat `00:00` (*Auto-Submit* & *Unfinished Question*)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-22` |
| **Modul / Fitur** | Mini Tryout / Full Tryout — Timer Expiration Boundary |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Mini Tryout §7 Time Trap — *Unfinished Question* (hlm. 30); Full Tryout Aturan Tryout (hlm. 41) |
| **Preconditions** | 1. Pengguna sedang mengerjakan **Mini Tryout** atau satu subtes **Full Tryout** dengan sisa waktu `10 detik`.<br>2. Masih terdapat `2 soal` yang belum dijawab. |
| **Test Data** | Sisa timer: `00:10 → 00:01 → 00:00`. |
| **Test Steps** | 1. Biarkan timer berjalan hingga menyentuh `00:00` tanpa menekan tombol **Submit**.<br>2. Tepat di `00:00`, coba ketuk pilihan jawaban pada soal yang sedang terbuka.<br>3. Amati perpindahan layar dan laporan hasil akhir / Advance Deep Analysis (untuk akun Premium). |
| **Expected Result** | 1. Tepat saat timer `00:00`, input jawaban langsung terkunci dan sistem melakukan **auto-submit** otomatis (lanjut ke subtes berikutnya pada Full TO atau ke halaman Result pada subtes terakhir/Mini TO).<br>2. Seluruh jawaban sebelum `00:00` tersimpan utuh; 2 soal yang tidak terjawab tercatat sebagai **Kosong** dan diklasifikasikan sebagai **Unfinished Question** pada Time Trap Alert. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-23 — Submit Mini Tryout dengan `0` Jawaban (Semua Skip Kosong) vs `100%` Jawaban Benar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-23` |
| **Modul / Fitur** | Mini Tryout — Score & Completeness Lower/Upper Boundary |
| **Tipe / Prioritas** | `Boundary` \| `Medium` |
| **Referensi PRD** | Mini Tryout §4 Skip Kosong & §6 Result (hlm. 26–27) |
| **Preconditions** | 1. Tersedia 2 akun uji (atau 2 attempt terpisah) pada paket Mini Tryout berisi `10 soal`. |
| **Test Data** | Kasus A: `0` dijawab (`10` Skip kosong).<br>Kasus B: `10` dijawab benar dengan Confidence Check `Yakin`. |
| **Test Steps** | 1. Pada **Kasus A**, tekan **Skip** pada semua 10 soal tanpa memilih opsi jawaban maupun Confidence Check, coba kembali ke soal nomor `1` (pastikan masih bisa kembali), lalu tekan **Submit**.<br>2. Pada **Kasus B**, jawab seluruh 10 soal dengan benar + pilih `Yakin`, lalu tekan **Submit**. |
| **Expected Result** | 1. Pada **Kasus A**: pengguna dapat melewati soal kosong via **Skip** tanpa diminta Confidence Check dan tetap bisa kembali ke soal tersebut sebelum Submit; halaman Result menampilkan **Skor `0`**, **Akurasi `0%`**, **Kosong `10`**, tanpa error pembagian nol (`NaN`/`Infinity`).<br>2. Pada **Kasus B**: halaman Result menampilkan **Akurasi `100%`**, **Benar `10`**, **Salah `0`**, **Kosong `0`**, dan tidak memunculkan rekomendasi *Review Mistakes*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-24 — Batas Akhir Timer Mode `Blitz` (`00:00`) & Batas Salah Pertama Mode `Endless`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-24` |
| **Modul / Fitur** | PawPlay — Mode Blitz & Mode Endless Termination Boundary |
| **Tipe / Prioritas** | `Boundary` \| `Medium` |
| **Referensi PRD** | PawPlay §2B Blitz (hlm. 53), §2C Endless (hlm. 56), §4 Session Summary (hlm. 61) |
| **Preconditions** | 1. Pengguna berada di **Exercise → PawPlay** dengan kuota aktif. |
| **Test Data** | Mode `Blitz`: jawab soal hingga timer mencapai `00:00`.<br>Mode `Endless`: Percobaan 1 salah di soal ke-`1` (`streak = 0`); Percobaan 2 benar `3` kali lalu salah di soal ke-`4` (`best_streak = 3`). |
| **Test Steps** | 1. Jalankan mode **Blitz**, jawab beberapa soal cepat hingga timer menyentuh tepat `00:00`.<br>2. Jalankan mode **Endless** (Percobaan 1): jawab **salah** pada soal pertama.<br>3. Jalankan mode **Endless** (Percobaan 2): jawab **benar** 3 soal berturut-turut, lalu jawab **salah** pada soal ke-4. |
| **Expected Result** | 1. Pada **Blitz**, sesi langsung berakhir saat `00:00` dan menampilkan Session Summary yang akurat terhadap jumlah soal yang berhasil diselesaikan.<br>2. Pada **Endless** Percobaan 1, sesi berakhir / streak terputus dengan `Best Streak = 0` tanpa error UI.<br>3. Pada **Endless** Percobaan 2, `Best Streak` tercatat tepat `3` dan personal record ter-update jika melampaui rekor sebelumnya. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## 2.5 Detail Test Case — Edge Cases

---

### TC-EXC-25 — Jeda (*Pause*) di Tengah Full Tryout lalu Lanjut (*Resume*) & Verifikasi Pengurangan Skor

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-25` |
| **Modul / Fitur** | Full Tryout — Mid-Exam Exit, Pause & Score Penalty Rule |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout *"keluar dari ujian menampilkan dialog konfirmasi"*, *"TO bisa dijeda dan lanjut dikerjakan namun ada pengurangan skor karena dijeda"* (hlm. 41–42) |
| **Preconditions** | 1. Tersedia 2 akun dengan jawaban identik (atau baseline skor diketahui) mengerjakan paket **Full Tryout** yang sama.<br>2. `Akun A` menyelesaikan tanpa jeda; `Akun B` melakukan jeda di tengah pengerjaan. |
| **Test Data** | Jawaban identik pada `Akun A` (tanpa jeda) dan `Akun B` (jeda pada soal nomor `5` selama `2 menit`). |
| **Test Steps** | 1. Pada `Akun B`, saat berada di soal nomor `5` Subtes 1, tekan tombol **Keluar / Back**.<br>2. Verifikasi dialog konfirmasi keluar/jeda (memuat informasi adanya **pengurangan skor** jika dijeda), lalu pilih **Jeda & Keluar**.<br>3. Tunggu `2 menit`, buka kembali paket Full Tryout tersebut dan pilih **Lanjutkan (Resume)**.<br>4. Selesaikan seluruh soal dengan jawaban identik `Akun A` hingga Submit, lalu bandingkan skor akhir `Akun B` vs `Akun A`. |
| **Expected Result** | 1. Dialog konfirmasi keluar muncul jelas beserta peringatan penalti pengurangan skor.<br>2. Saat *Resume*, jawaban soal `1–5` tetap tersimpan dan sesi dilanjutkan dari titik terakhir.<br>3. Skor akhir `Akun B` tercatat **lebih rendah** daripada `Akun A` sesuai formula pengurangan skor jeda, disertai keterangan penalti jeda pada riwayat/hasil. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-26 — Koneksi Terputus / *Force Close* di Tengah Ujian (*Auto-Save* & *Resume* Recovery)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-26` |
| **Modul / Fitur** | Mini Tryout & Full Tryout — Crash / Network Drop Resilience |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout *"Jika terjadi gangguan, sistem memiliki mekanisme resume sesuai kebijakan sesi"* (hlm. 41) |
| **Preconditions** | 1. Pengguna sedang mengerjakan **Full Tryout** / **Mini Tryout** dan telah menjawab soal `1–8`. |
| **Test Data** | Simulasi gangguan: (1) Matikan internet selama `45 detik` saat menjawab soal `9`; (2) *Force kill* aplikasi dari *Recent Apps* saat berada di soal `10`. |
| **Test Steps** | 1. Jawab soal `1–8`, lalu matikan jaringan internet perangkat.<br>2. Pilih jawaban soal `9`, tunggu `45 detik`, lalu nyalakan kembali internet.<br>3. Lanjut ke soal `10`, lalu *force close* (bunuh proses) aplikasi Oyen Tembus PTN.<br>4. Buka kembali aplikasi dan masuk ke tab **Exercise** / paket Tryout yang sedang berjalan. |
| **Expected Result** | 1. Saat offline, aplikasi menampilkan banner/indikator koneksi terputus dan menyinkronkan jawaban lokal begitu jaringan pulih.<br>2. Setelah *force close* dan aplikasi dibuka kembali, sistem menawarkan opsi **Lanjutkan Sesi (Resume)** dengan seluruh jawaban `1–9` tetap utuh dan sisa waktu mengikuti *server time* yang sah (tidak ter-reset). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-27 — Lawan *Disconnect* di Clash & Verifikasi *Completion Reward* untuk Kalah (`Defeat`) + Isolasi Battle Points

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-27` |
| **Modul / Fitur** | Clash — Opponent Disconnect Handling, Defeat Reward & Battle Points Isolation |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Clash §4–§6 Reward System & Battle Points (hlm. 49–50) |
| **Preconditions** | 1. `User A` dan `User B` sedang bertanding di **Clash**.<br>2. Catat nilai awal `XP`, `Battle Points`, dan `Performa Akademik` di tab **Insight** milik kedua pengguna. |
| **Test Data** | Skenario 1: `User B` mematikan internet / *force close* di tengah match.<br>Skenario 2: Pertandingan normal di mana `User B` kalah (`Defeat`). |
| **Test Steps** | 1. Pada **Skenario 1**, `User B` memutuskan koneksi di tengah pertandingan sementara `User A` terus menyelesaikan soal.<br>2. Amati penanganan match pada layar `User A` (tidak *freeze* menunggu lawan selamanya).<br>3. Pada **Skenario 2**, selesaikan match dengan hasil `User B = Defeat` dan `User A = Victory`.<br>4. Periksa Match Result `User B`, saldo XP, Battle Points, serta persentase kemampuan akademik di **Insight → Performa Saya**. |
| **Expected Result** | 1. Saat lawan *disconnect*, pertandingan pada `User A` tetap terselesaikan secara *graceful* (mis. timeout/forfeit lawan) tanpa *crash* atau macet.<br>2. Pengguna yang **kalah (`Defeat`) tetap menerima *completion reward*** (XP aktivitas battle), sedangkan pemenang mendapat *Victory Bonus*.<br>3. **Battle Points** hanya bertambah pada statistik/leaderboard **Clash**, **tidak** menggantikan XP, dan **tidak** mengubah metrik kemampuan akademik utama secara langsung. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-28 — Validasi Aturan Sistem *Advance Deep Analysis* (Accuracy vs Speed & Mistake Pattern)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-28` |
| **Modul / Fitur** | Advance Deep Analysis (Premium) — Logic Guardrails |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | Mini Tryout §7 Advance Deep Analysis — Aturan Sistem Mistake Pattern & Accuracy vs Speed (hlm. 29, 31) |
| **Preconditions** | 1. Akun **Premium** aktif.<br>2. Sesi Mini Tryout berisi `10 soal`. |
| **Test Data** | Profil pengerjaan ekstrem: seluruh `10 soal` dijawab super cepat (`< 5 detik/soal`) dengan `8 soal salah` (akurasi `20%`) dan Confidence Check `Menebak` pada 5 soal, serta `3 soal salah` tanpa pola perhitungan/bacaan jelas. |
| **Test Steps** | 1. Selesaikan Mini Tryout dengan pola *speed-clicking* ekstrem (`< 5 detik/soal`, akurasi `20%`).<br>2. Buka laporan **Advance Deep Analysis** → tab **Accuracy vs Speed** dan **Mistake Pattern**.<br>3. Verifikasi kategori yang diberikan sistem serta narasi kesimpulan analisis. |
| **Expected Result** | 1. Pada **Accuracy vs Speed**, performa diklasifikasikan sebagai **`Fast but Inaccurate`**; narasi **tidak boleh** menilai kecepatan sebagai performa positif karena akurasi masih rendah.<br>2. Pada **Mistake Pattern**, soal dengan indikasi kuat (mis. cepat + `Menebak`) diklasifikasikan secara logis (mis. `Guessing Error`), sedangkan kesalahan yang penyebabnya tidak dapat dipastikan **tidak** diberi label kategori secara asal/mengada-ada. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-29 — Anti-Eksploitasi *Comeback Reward* di PawPlay (Mengulang Tanpa Peningkatan)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-29` |
| **Modul / Fitur** | PawPlay — Comeback Reward Anti-Farming Validation |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | PawPlay §8 Comeback Reward — *"Reward diberikan berdasarkan perbaikan yang terukur, bukan sekadar mengulang soal"* (hlm. 62) |
| **Preconditions** | 1. Pengguna sebelumnya gagal/salah pada kompetensi `Silogisme` (akurasi `40%`). |
| **Test Data** | Sesi ulangan pada kompetensi `Silogisme` dengan hasil akurasi tetap `40%` atau turun ke `20%` (tanpa peningkatan). |
| **Test Steps** | 1. Dari **Mistake Review**, buka pembahasan lalu pilih **Kerjakan Ulang** pada kompetensi `Silogisme`.<br>2. Sengaja jawab salah sehingga akurasi sesi ulangan tidak meningkat (`<= 40%`).<br>3. Selesaikan sesi dan periksa apakah **Comeback Reward** atau achievement `Comeback` diberikan. |
| **Expected Result** | 1. Sesi tetap tercatat dan XP dasar/latihan diproses normal.<br>2. Sistem **tidak** memberikan **Comeback Reward** maupun achievement **Comeback** karena tidak terdapat peningkatan performa yang terukur, dan tetap merekomendasikan `Review Mistakes` / `Practice Weak Topic`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-30 — Navigasi *Back Stack* dari Sub-Fitur Exercise & Konsistensi Bahasa UI (`BUG-04`, `BUG-24`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-30` |
| **Modul / Fitur** | Exercise — Global Navigation Back Stack & UI Localization |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | §3.1 Arsitektur Navigasi (hlm. 3–4); Menu Exercise (hlm. 22–63) |
| **Preconditions** | 1. Pengguna sudah login dan membuka tab **Exercise**. |
| **Test Data** | Sub-halaman uji: `Learning Center → Detail Topik`, `Bookmark`, `Mini Tryout Catalog`, `Full Tryout Catalog`, `Clash Lobby`, `PawPlay Setup`. |
| **Test Steps** | 1. Dari tab **Exercise**, masuk ke masing-masing sub-halaman uji di atas secara bergantian.<br>2. Dari setiap sub-halaman, tekan tombol **Back** (ikon panah kiri di AppBar maupun *system back* Android).<br>3. Selama menelusuri seluruh layar tersebut, periksa konsistensi label bahasa (Bahasa Indonesia vs Bahasa Inggris), istilah tombol, dan ejaan (*typo*). |
| **Expected Result** | 1. Menekan tombol **Back** dari setiap sub-halaman mengembalikan pengguna tepat ke halaman sebelumnya di dalam tab **Exercise**, **bukan** melompat langsung ke tab **Beranda (Home)** *(regresi [BUG-24](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24))*.<br>2. Label bahasa pada seluruh elemen UI Exercise konsisten sesuai standar bahasa aplikasi (tidak campur aduk janggal ID/EN) dan bebas *typo* *(regresi [BUG-04](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04))*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## Bagian 3 ? Modul Premium

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Premium (`TC-PRM`) |
| **Fokus Pengujian** | Functional, Monetization, Entitlement Gating — Positive, Negative, Boundary & Edge Case |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§0.5, §3.1, Learning Path, Exercise/Tryout/PawPlay, Insight, & PREMIUM §1–§9) |
| **Total Test Case** | **27 Test Case** (`8 Positive` \| `6 Negative` \| `6 Boundary` \| `7 Edge Case`) |
| **Progres Eksekusi** | **3 Pass** \| **2 Fail** \| **15 Evidence Attached** *(konfirmasi status `TC-PRM-04`, `TC-PRM-05`, `TC-PRM-06`, `TC-PRM-07`, `TC-PRM-08`, `TC-PRM-09`, `TC-PRM-11`, `TC-PRM-12`, `TC-PRM-14`, `TC-PRM-16`, `TC-PRM-17`, `TC-PRM-20`, `TC-PRM-23`, `TC-PRM-24`, `TC-PRM-26`)* \| **7 Not Executed** |
| **Relasi Bug Eksisting** | [BUG-03](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-03) (Paket Premium gagal dimuat), [BUG-04](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04) (Bahasa campuran ID/EN), [BUG-24](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) (*Back stack* melompat ke Beranda) |
| **Status Dokumen** | In Progress |

---

## 3.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Positive Cases (8 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-PRM-01` | Menu Premium | Kelengkapan struktur & seluruh komponen utama halaman Premium | Positive | High | §3.1 (hlm. 4), Premium §1–§2 (hlm. 99) | `Pass` |
| `TC-PRM-02` | Subscription | Alur berlangganan Premium end-to-end berhasil hingga fitur aktif | Positive | Critical | Premium §7 (hlm. 104–105) | `Pass` |
| `TC-PRM-03` | Paw Spin | Pemutaran Paw Spin berhasil mendapatkan reward acak & tercatat di akun | Positive | High | Premium §3 (hlm. 99–102) | `Pass` |
| `TC-PRM-04` | Paw Spin / Checkout | Penerapan Kupon Diskon 10% / 30% dari Paw Spin saat checkout paket Premium | Positive | High | Premium §3 & §7 (hlm. 102, 104–105) | `Evidence Attached` |
| `TC-PRM-05` | AI Support (Navi) | Interaksi Floating AI Support (`Navi`) untuk info Premium, paket, benefit & FAQ | Positive | Medium | §3.1 (hlm. 4), Premium §8 (hlm. 105) | `Evidence Attached` |
| `TC-PRM-06` | FAQ | Akses & filter seluruh 7 kategori FAQ pada menu Premium | Positive | Medium | Premium §9 (hlm. 105) | `Evidence Attached` |
| `TC-PRM-07` | Entitlement (Learn/Exercise) | Pembukaan akses seluruh fitur eksklusif Premium pada Learning Path & Exercise | Positive | Critical | hlm. 11–12, 17, 24, 27, 32–36, 42, 46, 53, 59 | `Evidence Attached` |
| `TC-PRM-08` | Entitlement (Insight) | Pembukaan akses seluruh fitur eksklusif pada Oyen Insight Premium | Positive | High | Insight (hlm. 67, 73, 98–99) | `Evidence Attached` |

### B. Negative Cases (6 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-PRM-09` | Subscription | Penanganan error saat daftar paket / Play Billing gagal dimuat *(regresi BUG-03)* | Negative | Critical | Premium §7 (hlm. 104–105) | `Evidence Attached` |
| `TC-PRM-10` | Subscription | Pembayaran dibatalkan user atau ditolak payment gateway (akun tetap Free) | Negative | Critical | Premium §7 (hlm. 104–105) | `Fail` |
| `TC-PRM-11` | Access Control | Pengguna Free mengakses fitur berbayar/terkunci Premium di berbagai modul | Negative | Critical | hlm. 11–12, 17, 24, 27, 59, 98–99 | `Evidence Attached` |
| `TC-PRM-12` | Paw Spin | Penolakan putaran Paw Spin ketika kuota kesempatan spin habis (`0`) | Negative | High | Premium §3 (hlm. 102) | `Evidence Attached` |
| `TC-PRM-14` | Reward Rules | Penolakan penggunaan reward/kupon kedaluwarsa & larangan tukar uang | Negative | High | Premium §3–§4 (hlm. 102, 104) | `Evidence Attached` |
| `TC-PRM-16` | AI Support (Navi) | Input kosong/karakter tidak valid & gangguan jaringan pada Floating AI Support | Negative | Medium | Premium §8 (hlm. 105) | `Evidence Attached` |

### C. Boundary Cases (6 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-PRM-17` | Quota Boundary | Batas soal gratis PawPlay: soal ke-5 (diizinkan) vs soal ke-6 (paywall Premium) | Boundary | High | PawPlay (hlm. 53) | `Evidence Attached` |
| `TC-PRM-18` | Quota Boundary | Batas sesi gratis PawPlay Freestyle `Mix`: ke-3 (lolos) vs ke-4 (diblokir) | Boundary | High | PawPlay Freestyle §3 (hlm. 59) | `Not Executed` |
| `TC-PRM-19` | Expiry Boundary | Batas masa berlaku reward durasi pendek (`3j`, `6j`, `12j`, `24j`) tepat sebelum & sesudah expired | Boundary | High | Premium §3–§4 (hlm. 102, 104) | `Not Executed` |
| `TC-PRM-20` | Quota Boundary | Batas bonus `Oyen AI Tutor +10 chat` dari Paw Spin: chat ke-10 vs chat ke-11 | Boundary | High | Premium §3 (hlm. 102) | `Evidence Attached` |
| `TC-PRM-21` | Cycle Boundary | Batas siklus Daily Reward Day 1, Day 7, transisi ke Day 8, & pergantian hari `23:59`→`00:00` | Boundary | Medium | Premium §4 (hlm. 104) | `Not Executed` |
| `TC-PRM-22` | Promo Boundary | Batas kuota reward Testimoni Alumni PTN Rp250.000: peserta ke-20 vs ke-21 | Boundary | Low | Premium §6 (hlm. 104) | `Not Executed` |

### D. Edge Cases (7 Test Case)

| TC ID | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| `TC-PRM-23` | Payment Resilience | Koneksi putus / app *force close* tepat setelah bayar sukses sebelum callback selesai | Edge Case | Critical | Premium §7 (hlm. 104–105) | `Evidence Attached` |
| `TC-PRM-24` | Entitlement Stacking | Klaim/aktivasi reward `Premium 6j/12j` saat user sudah berlangganan Premium aktif | Edge Case | High | Premium §3–§4 (hlm. 102, 104) | `Evidence Attached` |
| `TC-PRM-25` | Mid-Session Expiry | Masa aktif Premium/trial habis tepat di tengah pengerjaan Full Tryout / Practice Hard | Edge Case | High | Exercise §2 (hlm. 41–42), Premium §3–§4, §9 | `Not Executed` |
| `TC-PRM-26` | Concurrency | Multi-tap cepat (*double tap / race condition*) pada tombol Spin, Klaim, dan Bayar | Edge Case | High | Premium §3, §4, §7 (hlm. 102, 104–105) | `Evidence Attached` |
| `TC-PRM-27` | Security & Sync | Sinkronisasi status Premium lintas perangkat/re-login & manipulasi jam perangkat (*clock tampering*) | Edge Case | High | §0.5 (hlm. 2), Premium §3–§4, §7 | `Not Executed` |
| `TC-PRM-28` | UX & Data Guard | *Back stack* & konsistensi bahasa UI di Premium (`BUG-04`, `BUG-24`) serta *Insufficient Data* di Insight Premium | Edge Case | Medium | §3.1 (hlm. 3–4), Insight AC (hlm. 99), Premium §2 | `Not Executed` |
| `TC-PRM-29` | Account Lifecycle | Pencegahan penghapusan akun saat langganan Premium masih aktif | Edge Case | Critical | §3.1 (hlm. 4), Premium §7 & §9 (hlm. 104–105) | `Fail` |

---

## 3.2 Detail Test Case — Positive Cases

---

### TC-PRM-01 — Kelengkapan Struktur & Seluruh Komponen Utama Halaman Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-01` |
| **Modul / Fitur** | Menu Premium — Struktur & Informasi Nilai Tambah |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §3.1 Struktur Menu Utama (hlm. 4), PREMIUM §1–§2 (hlm. 99) |
| **Preconditions** | 1. Pengguna sudah login menggunakan akun `Free` yang valid.<br>2. Koneksi internet stabil. |
| **Test Data** | Akun `Free` aktif pada aplikasi Production Android. |
| **Test Steps** | 1. Buka aplikasi **Oyen Tembus PTN**.<br>2. Ketuk tab **Premium** pada navigasi utama.<br>3. Gulir halaman dari atas hingga bawah dan periksa seluruh komponen utama yang ditampilkan. |
| **Expected Result** | Halaman **Premium** berhasil dimuat tanpa error dan menampilkan komponen utama (Paw Spin, manfaat/perbandingan Premium, langkah berlangganan & CTA pilih paket, AI Support, serta FAQ). |
| **Actual Result** | Halaman Premium berhasil dimuat dengan lengkap sesuai ekspektasi pengujian (terdokumentasi pada video evidence). |
| **Evidence** | [tc_prm_01.mp4](./evidence/premium/tc_prm_01.mp4) |
| **Status** | `Pass` |

---

### TC-PRM-02 — Alur Berlangganan Premium End-to-End Berhasil Hingga Fitur Aktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-02` |
| **Modul / Fitur** | Subscription Steps & Pembayaran (*Google Play Billing / Payment Gateway*) |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105) |
| **Preconditions** | 1. Pengguna login dengan akun `Free`.<br>2. Koneksi internet dan layanan Google Play Billing aktif. |
| **Test Data** | Paket langganan Premium yang tersedia pada menu **Aktifkan Premium**. |
| **Test Steps** | 1. Buka tab **Premium** dan tekan CTA **Aktifkan Premium / Pilih Paket**.<br>2. Verifikasi daftar paket dan harga tampil lengkap.<br>3. Pilih salah satu paket langganan.<br>4. Pilih metode pembayaran yang tersedia.<br>5. Lakukan **Konfirmasi Pembayaran** dan selesaikan transaksi.<br>6. Kembali ke aplikasi dan periksa status akun serta akses fitur Premium. |
| **Expected Result** | 1. Alur berlangganan berjalan mulus dari pemilihan paket, metode pembayaran, konfirmasi, hingga aktivasi Premium.<br>2. Status akun berubah menjadi **Premium Aktif** dan fitur Premium dapat diakses. *(Terkait verifikasi `BUG-03`).* |
| **Actual Result** | Alur berlangganan Premium berhasil dijalankan sesuai ekspektasi pengujian (terdokumentasi pada video evidence). |
| **Evidence** | [tc_prm_02.mp4](./evidence/premium/tc_prm_02.mp4) |
| **Status** | `Pass` |

---

### TC-PRM-03 — Pemutaran Paw Spin Berhasil Mendapatkan Reward Acak & Tercatat di Akun

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-03` |
| **Modul / Fitur** | Premium — Paw Spin |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin (hlm. 99–102) |
| **Preconditions** | 1. Pengguna login dengan akun yang memiliki minimal `1` kesempatan memutar **Paw Spin**. |
| **Test Data** | Akun uji dengan `spin_quota >= 1`. |
| **Test Steps** | 1. Masuk ke tab **Premium** → pilih fitur **Paw Spin**.<br>2. Periksa sisa kesempatan spin yang ditampilkan.<br>3. Tekan tombol **Spin / Putar**.<br>4. Tunggu animasi hadiah acak selesai.<br>5. Verifikasi reward tercatat di akun pengguna. |
| **Expected Result** | 1. Animasi Paw Spin berjalan lancar dan menghasilkan reward acak.<br>2. Sisa kesempatan spin berkurang tepat `1`.<br>3. Reward yang diperoleh tercatat pada akun pengguna. |
| **Actual Result** | Pemutaran Paw Spin berhasil dijalankan, menghasilkan reward, dan tercatat di akun sesuai ekspektasi pengujian (terdokumentasi pada video evidence). |
| **Evidence** | [tc_prm_03.mp4](./evidence/premium/tc_prm_03.mp4) |
| **Status** | `Pass` |

---

### TC-PRM-04 — Penerapan Kupon Diskon 10% / 30% dari Paw Spin Saat Checkout Paket Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-04` |
| **Modul / Fitur** | Paw Spin Reward → Checkout Langganan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin (hlm. 102), §7 Subscription Steps (hlm. 104–105) |
| **Preconditions** | 1. Pengguna memiliki reward **Kupon 10%** atau **Kupon 30%** aktif (belum kedaluwarsa) di akunnya.<br>2. Status akun masih `Free`. |
| **Test Data** | Harga paket normal + Kupon aktif (`Kupon 10%` / `Kupon 30%`). |
| **Test Steps** | 1. Masuk ke tab **Premium** → pilih **Aktifkan Premium**.<br>2. Pilih paket langganan.<br>3. Terapkan **Kupon 30%** (atau **Kupon 10%**) pada halaman rincian pembayaran.<br>4. Periksa kalkulasi potongan harga dan total akhir.<br>5. Selesaikan konfirmasi pembayaran. |
| **Expected Result** | 1. Potongan diskon terhitung akurat sesuai persentase kupon.<br>2. Jumlah tagihan pada payment gateway sesuai harga setelah diskon.<br>3. Setelah transaksi sukses, status kupon berubah menjadi **Terpakai** dan tidak dapat digunakan ulang. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_04.mp4](./evidence/premium/tc_prm_04.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-05 — Interaksi Floating AI Support (`Navi`) untuk Info Premium, Paket, Benefit & FAQ

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-05` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi`) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | §3.1 Menu Premium (hlm. 4), PREMIUM §8 AI Support (hlm. 105) |
| **Preconditions** | 1. Pengguna berada di tab **Premium** dengan koneksi internet aktif. |
| **Test Data** | Pertanyaan uji:<br>- *"Apa saja benefit Premium Oyen?"*<br>- *"Paket mana yang cocok untuk persiapan SNBT 3 bulan?"*<br>- *"Bagaimana cara berlangganan dan lihat FAQ pembatalan?"* |
| **Test Steps** | 1. Verifikasi tombol mengambang (**Floating AI Support `Navi`**) terlihat dan tidak menutupi CTA penting.<br>2. Ketuk tombol AI Support.<br>3. Kirimkan 3 pertanyaan uji secara bergantian.<br>4. Klik tautan/arahan menuju **FAQ** yang diberikan asisten. |
| **Expected Result** | 1. Jendela chat terbuka (di dalam aplikasi atau diarahkan ke bot chat WA sesuai PRD §3.1).<br>2. Asisten mampu menjawab pertanyaan Premium, membantu memilih paket, menjelaskan benefit, memandu langkah berlangganan, dan mengarahkan pengguna ke **FAQ**. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_05.mp4](./evidence/premium/tc_prm_05.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-06 — Akses & Filter Seluruh 7 Kategori FAQ pada Menu Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-06` |
| **Modul / Fitur** | Premium — FAQ |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | PREMIUM §9 FAQ (hlm. 105) |
| **Preconditions** | 1. Pengguna berada pada tab **Premium**. |
| **Test Data** | 7 Kategori FAQ PRD: `Akun`, `Pembayaran`, `Premium`, `Tryout`, `AI Tutor`, `Reward`, `Pembatalan dan masa aktif`. |
| **Test Steps** | 1. Gulir ke bagian **FAQ** di halaman **Premium**.<br>2. Periksa ketersediaan seluruh 7 kategori filter FAQ.<br>3. Pilih setiap kategori satu per satu.<br>4. Ketuk beberapa item pertanyaan (akordeon) untuk membuka dan menutup jawaban. |
| **Expected Result** | 1. Seluruh 7 kategori FAQ tersedia dan menyaring daftar pertanyaan dengan tepat.<br>2. Setiap akordeon pertanyaan dapat dibuka/tutup tanpa glitch layout, dan jawaban informatif serta sesuai kebijakan produk. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_06.mp4](./evidence/premium/tc_prm_06.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-07 — Pembukaan Akses Seluruh Fitur Eksklusif Premium pada Learning Path & Exercise

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-07` |
| **Modul / Fitur** | Cross-Module Entitlement — Learning Path & Exercise |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | Learning Path (hlm. 11–12, 17, 24), Mini/Full Tryout (hlm. 27, 32–36, 42, 46), PawPlay (hlm. 53, 59) |
| **Preconditions** | 1. Pengguna login dengan akun berstatus **Premium Aktif**. |
| **Test Data** | Akun Premium aktif. |
| **Test Steps** | 1. Buka **Learning Path** → buka Lesson → akses **Video pembelajaran eksklusif**, **Oyen AI / AI pembahasan soal**, dan pilih **Practice level Medium & Hard**.<br>2. Selesaikan **Mini Tryout** → buka **Advance Deep Analysis**, **Kerjakan Soal Sejenis**, dan **Rekomendasi 3 topik mastery terendah ke Learning Center**.<br>3. Buka **Full Tryout** → akses paket **Premium Oyen / Premium Kedinasan / TKA**.<br>4. Buka **PawPlay** → mulai sesi dengan jumlah soal **> 5 soal** dan pada **Freestyle** pilih difficulty **Easy, Medium, dan Hard**. |
| **Expected Result** | Seluruh ikon gembok/paywall tidak muncul dan seluruh fitur eksklusif Premium di atas dapat dibuka, dikerjakan, dan menampilkan hasil analisis secara penuh tanpa pembatasan kuota Free. |
| **Actual Result** | 3 file evidence telah dilampirkan (termasuk screenshot *Full Tryout* `Subtes 1/7 Penalaran Umum — Soal 1/30` yang berhasil terbuka serta 2 video pengujian) *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | - [tc_prm_07_1_full_tryout.jpeg](./evidence/premium/tc_prm_07_1_full_tryout.jpeg)<br>- [tc_prm_07_2.mp4](./evidence/premium/tc_prm_07_2.mp4)<br>- [tc_prm_07_3.mp4](./evidence/premium/tc_prm_07_3.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-08 — Pembukaan Akses Seluruh Fitur Eksklusif pada Oyen Insight Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-08` |
| **Modul / Fitur** | Cross-Module Entitlement — Oyen Insight Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Insight — Performa & Hak Akses Free vs Premium (hlm. 67, 73, 98–99) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Akun sudah memiliki riwayat pengerjaan latihan/tryout yang memadai untuk analisis. |
| **Test Data** | Akun Premium dengan minimal 2 riwayat Tryout & latihan. |
| **Test Steps** | 1. Masuk ke tab **Insight** → **Performa Saya**.<br>2. Akses bagian **Oyen Insight Premium**.<br>3. Buka komponen: **Strongest Area**, **Needs Improvement**, **Improvement Tracking**, **Evidence Detail**, **Personal Action Plan**, dan **Re-evaluation**.<br>4. Pilih perbandingan riwayat lintas periode (`7 hari`, `30 hari`, `keseluruhan`). |
| **Expected Result** | 1. Seluruh 6 fitur analisis mendalam Insight Premium terbuka penuh.<br>2. **Evidence Detail** menampilkan bukti data soal/performa yang dapat dibuka.<br>3. **Personal Action Plan** mengarah ke materi/latihan sesuai kelemahan prioritas, dan **Re-evaluation** membandingkan hasil sebelum & sesudah rekomendasi. |
| **Actual Result** | Screenshot evidence halaman **Overall Performance (Premium)** telah dilampirkan: tab *Strongest Area*, *Needs Improvement*, *Improvement Tracking*, 5 Jenis Insight (*Consistent Strength*, *Emerging Strength*, *High Accuracy*, *Speed Strength*, *Mastered Competency*), serta kartu *Rekomendasi Oyen → Action Plan* terbuka tanpa gembok *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_08.jpeg](./evidence/premium/tc_prm_08.jpeg) |
| **Status** | `Evidence Attached` |

---

## 3.3 Detail Test Case — Negative Cases

---

### TC-PRM-09 — Penanganan Error Saat Daftar Paket Langganan / Play Billing Gagal Dimuat *(Regresi BUG-03)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-09` |
| **Modul / Fitur** | Subscription — Load Package / Play Billing Failure |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105); Relasi: [BUG-03](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-03) |
| **Preconditions** | 1. Pengguna login dengan akun `Free`.<br>2. Simulasikan kondisi: (a) mode pesawat / internet mati, atau (b) akun Google Play tidak login / SKU billing timeout. |
| **Test Data** | Kondisi jaringan `Offline` / HTTP `500` / Play Billing `SERVICE_UNAVAILABLE`. |
| **Test Steps** | 1. Buka tab **Premium**.<br>2. Putuskan koneksi internet (atau intercept API/SKU agar gagal).<br>3. Ketuk tombol **Aktifkan Premium**.<br>4. Amati tampilan layar error.<br>5. Nyalakan kembali koneksi internet lalu tekan tombol **Coba Lagi / Retry**. |
| **Expected Result** | 1. Aplikasi **tidak** *crash* atau *infinite loading*.<br>2. Muncul pesan error yang informatif disertai tombol **Coba Lagi / Muat Ulang**.<br>3. Setelah jaringan pulih dan tombol **Coba Lagi** ditekan, seluruh paket langganan & harga langsung termuat normal. |
| **Actual Result** | Evidence video yang sama dengan `TC-PRM-02` telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_02.mp4](./evidence/premium/tc_prm_02.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-10 — Pembayaran Dibatalkan Pengguna atau Ditolak Payment Gateway

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-10` |
| **Modul / Fitur** | Subscription — Payment Cancellation / Decline |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` dan berada pada layar pembayaran paket Premium. |
| **Test Data** | Skenario A: Pengguna menekan *Cancel / Back* pada modal pembayaran.<br>Skenario B: Kartu/saldo tidak mencukupi (*Test Card: Always Declines*). |
| **Test Steps** | 1. Pilih paket Premium dan lanjutkan ke metode pembayaran.<br>2. Jalankan Skenario A (batalkan pembayaran sebelum konfirmasi).<br>3. Ulangi langkah 1 lalu jalankan Skenario B (pembayaran ditolak oleh gateway).<br>4. Periksa status akun pada halaman Premium dan coba akses fitur Premium. |
| **Expected Result** | 1. Muncul notifikasi jelas bahwa pembayaran dibatalkan/gagal beserta alasan singkat.<br>2. Status akun **tetap Free** (tidak ada aktivasi palsu).<br>3. Jika pengguna sempat menerapkan kupon Paw Spin, status kupon **dikembalikan menjadi Aktif** (tidak hangus). |
| **Actual Result** | Gagal (`Fail`) — perilaku saat pembayaran dibatalkan/ditolak tidak sesuai ekspektasi (terdokumentasi pada video evidence). |
| **Evidence** | [tc_prm_10.mp4](./evidence/premium/tc_prm_10.mp4) |
| **Status** | `Fail` |

---

### TC-PRM-11 — Pengguna Free Mencoba Mengakses Fitur Terkunci Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-11` |
| **Modul / Fitur** | Cross-Module Access Control (Paywall Enforcement) |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | Learning Path (hlm. 11–12, 17, 24), Exercise (hlm. 27, 59), Insight (hlm. 98–99) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` tanpa reward trial aktif. |
| **Test Data** | Akun `Free` tanpa langganan aktif. |
| **Test Steps** | 1. Pada **Learning Path**, coba buka **Practice Medium/Hard** dan **Video eksklusif**.<br>2. Setelah selesai **Mini Tryout**, coba buka **Advance Deep Analysis** dan tombol **Kerjakan Soal Sejenis**.<br>3. Pada **PawPlay Freestyle**, coba pilih difficulty **Easy / Medium / Hard**.<br>4. Pada **Oyen Insight**, coba buka **Strongest Area / Personal Action Plan / Re-evaluation**.<br>5. *(API/Deep-link check)* Coba akses endpoint/deep-link fitur Premium secara langsung menggunakan token akun Free. |
| **Expected Result** | 1. Setiap titik masuk UI menampilkan indikator terkunci (*paywall*) dan mengarahkan pengguna ke halaman/penawaran **Premium**.<br>2. Sistem **menolak** akses baik di sisi UI maupun backend (`HTTP 403 Forbidden`), tidak ada kebocoran konten Premium bagi akun Free. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_11.mp4](./evidence/premium/tc_prm_11.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-12 — Penolakan Pemutaran Paw Spin Ketika Kesempatan Spin Habis (`0`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-12` |
| **Modul / Fitur** | Premium — Paw Spin |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin — Aturan (hlm. 102) |
| **Preconditions** | 1. Pengguna login dengan akun yang sudah menghabiskan seluruh kesempatan spin (`spin_quota = 0`). |
| **Test Data** | Akun dengan `spin_quota = 0`. |
| **Test Steps** | 1. Buka tab **Premium** → fitur **Paw Spin**.<br>2. Verifikasi indikator sisa kesempatan menunjukkan `0`.<br>3. Coba ketuk tombol **Spin / Putar**. |
| **Expected Result** | 1. Tombol **Spin** dalam keadaan nonaktif (*disabled*) atau menampilkan pesan bahwa kesempatan spin telah habis beserta informasi cara mendapatkan kesempatan berikutnya.<br>2. Roda/animasi tidak berputar, kuota tidak menjadi negatif (`-1`), dan tidak ada reward baru yang masuk ke akun. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_12.mp4](./evidence/premium/tc_prm_12.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-14 — Penolakan Reward/Kupon Kedaluwarsa & Larangan Penukaran ke Uang

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-14` |
| **Modul / Fitur** | Paw Spin & Daily Reward — Validasi Masa Berlaku & Aturan Reward |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | PREMIUM §3–§4 — *"Reward memiliki masa berlaku; Reward tidak dapat ditukar dengan uang"* (hlm. 102, 104) |
| **Preconditions** | 1. Pengguna memiliki reward kupon (`Kupon 10%/30%`) dan reward fitur (`Tryout Premium 1x`) yang telah melewati tanggal kedaluwarsa. |
| **Test Data** | Kupon/Reward dengan `expired_at < current_server_time`. |
| **Test Steps** | 1. Buka riwayat reward akun pada menu **Premium**.<br>2. Verifikasi status reward yang telah lewat masa berlakunya.<br>3. Coba gunakan kupon kedaluwarsa saat checkout paket langganan.<br>4. Coba aktifkan/gunakan reward fitur yang sudah kedaluwarsa.<br>5. Periksa seluruh opsi aksi pada detail reward (pastikan tidak ada opsi pencairan dana/refund tunai). |
| **Expected Result** | 1. Reward berstatus **Kedaluwarsa / Expired** dan tidak dapat diaktifkan maupun memotong harga pembayaran.<br>2. Muncul pesan validasi bahwa kupon/reward sudah melewati masa berlaku.<br>3. Tidak tersedia opsi penukaran reward menjadi uang tunai/saldo dan ketentuan tersebut tertulis jelas. |
| **Actual Result** | Screenshot evidence modal **Paw Spin** telah dilampirkan: menampilkan ketentuan tertulis **`"Hadiah tidak bisa ditukar dengan uang."`** tanpa opsi pencairan dana (sekaligus memperlihatkan kondisi **`"Putaran hari ini habis"`** dengan tombol *Tutup* yang juga relevan untuk `TC-PRM-12`) *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_14.jpeg](./evidence/premium/tc_prm_14.jpeg) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-16 — Input Tidak Valid & Gangguan Jaringan pada Floating AI Support (`Navi`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-16` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi`) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | PREMIUM §8 AI Support (hlm. 105) |
| **Preconditions** | 1. Pengguna membuka jendela chat **Floating AI Support** dari tab Premium. |
| **Test Data** | 1. String kosong / spasi saja: `"   "`<br>2. Karakter spesial / script injection: `<script>alert(1)</script>` & teks panjang `> 2000` karakter<br>3. Pertanyaan *out-of-scope*: *"Buatkan resep nasi goreng"*<br>4. Kondisi offline saat mengirim pesan valid. |
| **Test Steps** | 1. Coba kirim pesan kosong/hanya spasi.<br>2. Kirim payload karakter spesial/XSS dan teks sangat panjang.<br>3. Kirim pertanyaan di luar topik Premium/Oyen.<br>4. Matikan internet lalu kirim pesan valid *"Harga paket 3 bulan?"*. |
| **Expected Result** | 1. Pesan kosong/spasi tidak dapat dikirim (tombol kirim nonaktif).<br>2. Input spesial disanitasi dengan aman (tidak dieksekusi/merusak UI) dan teks ekstrem dibatasi atau ditangani tanpa crash.<br>3. Pertanyaan *out-of-scope* ditolak dengan sopan dan diarahkan kembali ke topik Premium/FAQ.<br>4. Saat offline, muncul indikator gagal kirim dengan opsi **Kirim Ulang**, bukan crash. |
| **Actual Result** | Screenshot evidence layar **Tutor Oyen** telah dilampirkan: saat kolom input kosong (`"Tanya Oyen apa aja..."`), tombol kirim (`↑`) dalam keadaan nonaktif (*disabled*) sehingga pesan kosong tidak dapat dikirim *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_16.jpeg](./evidence/premium/tc_prm_16.jpeg) |
| **Status** | `Evidence Attached` |

---

## 3.4 Detail Test Case — Boundary Cases

---

### TC-PRM-17 — Batas Kuota Gratis PawPlay: Soal ke-5 vs Soal ke-6

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-17` |
| **Modul / Fitur** | PawPlay — Batas Jumlah Soal Gratis vs Premium |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Exercise / PawPlay — *"Jumlah soal 5 (gratis) sisanya premium"* (hlm. 53) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` (tanpa reward `Unlimited PawPlay 24 jam`). |
| **Test Data** | Pilihan jumlah soal: `5` (batas atas gratis) dan `6` / opsi di atas `5` (batas bawah Premium). |
| **Test Steps** | 1. Buka menu **Exercise** → **PawPlay**.<br>2. Pilih/mulai sesi latihan dengan **5 soal** (nilai batas atas Free).<br>3. Selesaikan soal ke-1 hingga soal ke-5 dan verifikasi hasil.<br>4. Mulai sesi baru dan coba pilih jumlah soal **> 5** (atau lanjut ke soal ke-6). |
| **Expected Result** | 1. Pada nilai batas **5 soal**, seluruh 5 soal dapat dikerjakan dan disubmit dengan normal tanpa paywall.<br>2. Pada nilai batas **ke-6 / > 5 soal**, sistem mengunci opsi atau menampilkan paywall **Upgrade ke Premium**. |
| **Actual Result** | Screenshot evidence layar **PawPlay (Mode Chill)** telah dilampirkan: pada menu pilihan **Jumlah soal**, batas gratis `5 soal` aktif terpilih, sedangkan opsi di atas 5 soal (`10 soal`, `15 soal`, `20 soal`) tampil terkunci dengan ikon gembok *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_17.jpeg](./evidence/premium/tc_prm_17.jpeg) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-18 — Batas Kuota Gratis PawPlay Freestyle Mode `Mix`: Sesi ke-3 vs Sesi ke-4

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-18` |
| **Modul / Fitur** | PawPlay Freestyle — Batas Kuota Difficulty `Mix` |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | PawPlay Freestyle §3 Difficulty Selection — *"Mix (Cuman bisa 3x Free)"* (hlm. 59) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` baru (`freestyle_mix_used = 0`). |
| **Test Data** | Percobaan `1`, `2`, `3` (batas atas) dan `4` (melewati batas). |
| **Test Steps** | 1. Buka **PawPlay → Freestyle** → pilih difficulty **Mix**.<br>2. Jalankan dan selesaikan sesi ke-1, ke-2, dan ke-3.<br>3. Periksa sisa kuota setelah sesi ke-3.<br>4. Coba mulai sesi Freestyle mode **Mix** untuk ke-4 kalinya. |
| **Expected Result** | 1. Sesi ke-1, ke-2, dan tepat sesi **ke-3** berhasil dijalankan secara penuh untuk pengguna Free.<br>2. Setelah sesi ke-3 selesai, sisa kuota menjadi `0`.<br>3. Pada percobaan **ke-4**, sistem memblokir sesi dan menampilkan prompt **Upgrade ke Premium**. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-19 — Batas Masa Aktif Reward Durasi Pendek (`3j`, `6j`, `12j`, `24j`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-19` |
| **Modul / Fitur** | Paw Spin & Daily Reward — Boundary Durasi Aktif |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | PREMIUM §3–§4 (`Premium 3 jam`, `6 jam`, `12 jam`, `Deep Analysis 24 jam`, `Unlimited PawPlay 24 jam`, hlm. 102, 104) |
| **Preconditions** | 1. Akun `Free` mengaktifkan reward berdurasi pendek (dapat dipercepat via konfigurasi staging/server time). |
| **Test Data** | Waktu uji: `T_expired - 1 menit` (masih aktif) dan `T_expired + 1 detik` (tepat kedaluwarsa). |
| **Test Steps** | 1. Catat waktu aktivasi (`T_start`) dan hitung batas akhir (`T_expired = T_start + durasi`).<br>2. Pada `T_expired - 1 menit`, buka fitur Premium (`Practice Hard` / `Oyen Insight Premium`).<br>3. Tunggu hingga tepat melewati `T_expired + 1 detik` (berdasarkan waktu server).<br>4. Refresh halaman Premium dan coba buka fitur Premium baru. |
| **Expected Result** | 1. Pada `T_expired - 1 menit`, status akun masih **Premium** dan fitur dapat diakses penuh.<br>2. Pada `T_expired + 1 detik`, entitlement otomatis kembali ke **Free**, countdown berakhir, dan akses fitur Premium baru kembali terkunci. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-20 — Batas Kuota Bonus `Oyen AI Tutor +10 Chat` dari Paw Spin: Chat ke-10 vs ke-11

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-20` |
| **Modul / Fitur** | Paw Spin Reward → Kuota Oyen AI Tutor |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin — `Oyen AI Tutor +10 chat` (hlm. 102) |
| **Preconditions** | 1. Akun `Free` dengan kuota gratis AI Tutor sudah habis (`0`), lalu memenangkan dan mengaktifkan reward `Oyen AI Tutor +10 chat` dari Paw Spin. |
| **Test Data** | 11 pesan pertanyaan belajar valid ke **Oyen AI Tutor**. |
| **Test Steps** | 1. Verifikasi kuota chat AI Tutor bertambah tepat `+10`.<br>2. Kirim pertanyaan ke-1 hingga ke-9 dan pastikan kuota berkurang 1 setiap balasan valid.<br>3. Kirim pertanyaan tepat ke-10 (batas atas).<br>4. Coba kirim pertanyaan ke-11 (melewati batas). |
| **Expected Result** | 1. Pertanyaan ke-1 sampai **ke-10** diproses dan dijawab normal oleh Oyen AI Tutor; sisa kuota menjadi `0`.<br>2. Pada pertanyaan **ke-11**, pengiriman diblokir dan pengguna diarahkan untuk berlangganan **Premium** (atau mendapatkan bonus kuota baru). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_20.mp4](./evidence/premium/tc_prm_20.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-21 — Batas Siklus Daily Reward: Day 1, Day 7, Transisi Day 8 & Pergantian Hari (`23:59` → `00:00`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-21` |
| **Modul / Fitur** | Premium — Daily Reward Cycle & Midnight Reset |
| **Tipe / Prioritas** | `Boundary` \| `Medium` |
| **Referensi PRD** | PREMIUM §4 Daily Reward (Day 1 s.d. Day 7, hlm. 104) |
| **Preconditions** | 1. Akun uji berada pada transisi hari (timezone `WIB / UTC+7`) untuk menguji batas siklus `Day 1`, `Day 7`, dan `Day 8`. |
| **Test Data** | Waktu server: `23:59:50` (Hari ke-N) dan `00:00:05` (Hari ke-N+1); status `Day 7` selesai diklaim. |
| **Test Steps** | 1. Klaim reward **Day 1** pada pukul `23:59:50` setelah menyelesaikan aktivitas harian.<br>2. Tunggu melewati pukul `00:00:05` (hari baru), refresh **Daily Reward**, dan periksa ketersediaan **Day 2**.<br>3. Uji akun yang baru saja mengklaim **Day 7**, lalu cek tampilan progress pada hari berikutnya (**Day 8**). |
| **Expected Result** | 1. Klaim pukul `23:59:50` sah terhitung di Day 1, dan setelah `00:00:05` sistem membuka progres Day 2 dengan benar tanpa *off-by-one error*.<br>2. Setelah **Day 7** diklaim, pada hari ke-8 siklus ter-reset rapi kembali ke **Day 1** (atau mengikuti aturan siklus sistem) tanpa UI rusak/stuck. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-22 — Batas Kuota Penerima Reward Testimoni Alumni PTN Rp250.000 (Peserta ke-20 vs ke-21)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-22` |
| **Modul / Fitur** | Premium — Testimoni Alumni PTN (Versi 2) |
| **Tipe / Prioritas** | `Boundary` \| `Low` |
| **Referensi PRD** | PREMIUM §6 Testimoni Versi 2 — *"Dapet reward 250rb bagi 20 orang pertama"* (hlm. 104) |
| **Preconditions** | 1. Fitur submisi testimoni alumni PTN (v2) aktif pada environment staging dengan 19 pendaftar yang sudah terverifikasi. |
| **Test Data** | Pendaftar ke-20 (batas atas kuota reward) & Pendaftar ke-21 (di luar kuota 20 orang pertama), lengkap dengan foto almamater, cerita perkembangan, dan persetujuan publikasi. |
| **Test Steps** | 1. Submit dan verifikasi testimoni alumni PTN sebagai **pendaftar ke-20**.<br>2. Periksa status kelayakan reward Rp250.000.<br>3. Submit dan verifikasi testimoni alumni PTN sebagai **pendaftar ke-21**.<br>4. Periksa status kelayakan reward untuk pendaftar ke-21. |
| **Expected Result** | 1. **Pendaftar ke-20** masih tercatat berhak menerima reward Rp250.000 dan testimoni dapat dipublikasikan.<br>2. **Pendaftar ke-21** tetap dapat mengirim testimoni (dengan persetujuan publikasi), namun sistem secara akurat menandai kuota reward 20 orang pertama telah terpenuhi sehingga tidak terjadi *over-payout*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## 3.5 Detail Test Case — Edge Cases

---

### TC-PRM-23 — Koneksi Putus / App *Force Close* Tepat Setelah Pembayaran Sukses Sebelum Callback Selesai

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-23` |
| **Modul / Fitur** | Subscription — Payment Recovery & Anti Double-Charge |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` dan menjalankan checkout paket Premium pada sandbox payment. |
| **Test Data** | Akun `Free` + metode pembayaran sandbox. |
| **Test Steps** | 1. Pilih paket Premium dan selesaikan otorisasi pembayaran.<br>2. Tepat ketika gateway menyetujui pembayaran (sebelum layar konfirmasi aplikasi tampil), segera matikan internet atau lakukan *force close* aplikasi.<br>3. Nyalakan kembali internet dan buka kembali aplikasi **Oyen Tembus PTN**.<br>4. Buka tab **Premium** dan periksa status langganan serta riwayat tagihan/purchase token. |
| **Expected Result** | 1. Aplikasi otomatis melakukan rekonsiliasi/sinkronisasi *purchase token* (*restore purchase* / webhook backend) saat dibuka kembali.<br>2. Status akun berubah menjadi **Premium Aktif** tanpa perlu membayar dua kali.<br>3. Tidak terjadi *double charge* maupun status menggantung permanen (*stuck pending*). |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_23.mp4](./evidence/premium/tc_prm_23.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-24 — Aktivasi Reward `Premium 6 Jam / 12 Jam` Saat User Sudah Berlangganan Premium Aktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-24` |
| **Modul / Fitur** | Entitlement Stacking — Subscription Aktif + Reward Premium Sementara |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin (`Premium 6j/12j`), §4 Daily Reward (`Premium 6j/3j`), hlm. 102, 104 |
| **Preconditions** | 1. Pengguna sudah memiliki langganan **Premium Bulanan aktif** (misal sisa masa aktif 25 hari).<br>2. Pengguna memenangkan/mengklaim reward `Premium 12 jam` atau `Premium 6 jam`. |
| **Test Data** | Akun Premium aktif (`expiry = T + 25 hari`) + Reward `Premium 12 jam`. |
| **Test Steps** | 1. Catat tanggal & jam berakhir langganan Premium sebelum klaim reward.<br>2. Lakukan Paw Spin / klaim Daily Reward hingga memperoleh `Premium 12 jam` (atau `6 jam`).<br>3. Periksa tanggal berakhir masa aktif Premium setelah reward diterima.<br>4. Tunggu atau simulasikan lewat dari 12 jam dan periksa kembali status akun. |
| **Expected Result** | 1. Reward sementara **tidak menimpa/memperpendek** masa aktif langganan utama.<br>2. Masa aktif langganan bertambah (`T + 25 hari + 12 jam`) **atau** reward tersimpan untuk digunakan setelah langganan berakhir sesuai aturan bisnis yang transparan.<br>3. Setelah 12 jam berlalu, status akun tetap **Premium Aktif**. |
| **Actual Result** | Screenshot evidence halaman **Premium** pada akun berlangganan aktif telah dilampirkan: fitur **Paw Spin** tetap aktif dengan kuota `3 putaran siap` (*Gratis 1x sehari, Premium 3x*) beserta tombol **Putar** dan opsi **Kelola langganan** *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_24.jpeg](./evidence/premium/tc_prm_24.jpeg) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-25 — Masa Aktif Premium Habis Tepat di Tengah Pengerjaan Full Tryout / Practice Hard

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-25` |
| **Modul / Fitur** | Mid-Session Expiry Handling |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Exercise §2 Aturan Tryout (hlm. 41–42), PREMIUM §3–§4 & §9 (hlm. 102–105) |
| **Preconditions** | 1. Pengguna memiliki sisa masa aktif Premium/trial hanya `2 menit`. |
| **Test Data** | Sesi aktif: **Full Tryout Premium** (atau **Practice Hard**) dimulai saat `T_expired - 2 menit`. |
| **Test Steps** | 1. Mulai mengerjakan **Full Tryout Premium** / **Practice Hard** saat status masih Premium.<br>2. Terus mengerjakan soal hingga waktu melewati `T_expired` (masa aktif Premium habis di tengah sesi).<br>3. Selesaikan dan tekan **Submit** pada sesi tersebut.<br>4. Coba mulai sesi Premium baru setelah sesi tersebut selesai. |
| **Expected Result** | 1. Aplikasi **tidak** *crash* atau tiba-tiba menendang pengguna keluar tanpa menyimpan jawaban.<br>2. Sesi yang sudah terlanjur dimulai dapat diselesaikan/disimpan (*graceful completion*) dan hasil dasar tetap tercatat.<br>3. Akses ke sesi Premium berikutnya atau *Advance Deep Analysis* baru langsung terkunci dengan pesan bahwa masa aktif Premium telah berakhir. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-26 — Multi-Tap Cepat (*Race Condition*) pada Tombol Spin, Klaim Reward, dan Konfirmasi Bayar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-26` |
| **Modul / Fitur** | Concurrency / Idempotency — Paw Spin, Daily Reward, Checkout |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | PREMIUM §3, §4, §7 (hlm. 102, 104–105) |
| **Preconditions** | 1. Pengguna memiliki `1` kesempatan Paw Spin, `1` Daily Reward siap klaim, dan berada pada alur checkout.<br>2. Kondisi jaringan agak lambat (*throttled 3G / high latency*) untuk memicu *race condition*. |
| **Test Data** | 5x ketukan cepat berturut-turut (`< 1 detik`) pada tombol aksi. |
| **Test Steps** | 1. Lakukan *rapid multi-tap* (5x cepat) pada tombol **Spin** di Paw Spin.<br>2. Lakukan *rapid multi-tap* (5x cepat) pada tombol **Klaim** di Daily Reward.<br>3. Lakukan *rapid multi-tap* (5x cepat) pada tombol **Lanjut / Konfirmasi Pembayaran** di halaman pilih paket. |
| **Expected Result** | 1. Tombol langsung masuk *loading/disabled state* sejak ketukan pertama (*debounce/lock*).<br>2. Backend memproses transaksi secara *idempotent*: hanya `1` spin yang tereksekusi (1 reward, kuota berkurang 1), hanya `1` Daily Reward yang terklaim, dan hanya `1` sesi/tagihan pembayaran yang terbentuk. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_prm_26.mp4](./evidence/premium/tc_prm_26.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-PRM-27 — Sinkronisasi Status Premium Lintas Perangkat & Manipulasi Jam Perangkat (*Clock Tampering*)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-27` |
| **Modul / Fitur** | Cross-Platform Sync & Anti-Tampering Security |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | §0.5 Platform Android/iOS/Web (hlm. 2), PREMIUM §3–§4, §7 (hlm. 102–105) |
| **Preconditions** | 1. Akun pengguna yang sama dapat diakses pada 2 perangkat (misal Android & Web/Android kedua).<br>2. Akun juga memiliki reward berjangka waktu (`Premium 6 jam`) untuk uji manipulasi jam. |
| **Test Data** | Device A (Android), Device B (Web/Android), Pengaturan tanggal perangkat dimundurkan `-2 hari` atau dimajukan `+2 hari`. |
| **Test Steps** | 1. Beli/aktifkan Premium pada **Device A**, lalu login akun yang sama pada **Device B** (dan coba Logout–Login ulang di Device A).<br>2. Pada akun dengan reward `Premium 6 jam` yang sudah expired, ubah pengaturan tanggal/jam lokal ponsel mundur `-2 hari` (matikan *Automatic date & time*).<br>3. Buka kembali aplikasi dan coba akses fitur Premium atau klaim Daily Reward lebih awal dengan memajukan jam lokal `+1 hari`. |
| **Expected Result** | 1. Status **Premium Aktif** dan riwayat reward tersinkronisasi konsisten di Device A, Device B, maupun setelah Logout–Login ulang.<br>2. Manipulasi jam perangkat lokal **gagal** memperpanjang masa aktif reward maupun membuka Daily Reward hari berikutnya karena seluruh validasi waktu bergantung pada **server time (UTC)**, bukan jam lokal perangkat. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-28 — *Back Stack*, Konsistensi Bahasa UI di Premium (`BUG-04`, `BUG-24`), & *Insufficient Data* di Insight Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-28` |
| **Modul / Fitur** | Global UX Integration & Insight Premium Data Guard |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | §3.1 Arsitektur Navigasi (hlm. 3–4), Insight Acceptance Criteria — *"Sistem tidak menghasilkan kesimpulan jika data belum mencukupi"* (hlm. 99), PREMIUM §2 & §9 (hlm. 99, 105) |
| **Preconditions** | 1. Akun **baru** yang baru saja mengaktifkan **Premium** tetapi **belum pernah mengerjakan** latihan/tryout sama sekali (`total_attempts = 0`). |
| **Test Data** | Akun Premium baru dengan `0` riwayat latihan/TO. |
| **Test Steps** | 1. Dari tab **Premium**, buka sub-halaman/modal (misal **Detail Paket**, **Paw Spin**, **FAQ**, dan **AI Support**), lalu tekan tombol **Back** (hardware/app bar).<br>2. Periksa konsistensi label bahasa (ID vs EN) pada seluruh komponen halaman Premium.<br>3. Buka tab **Insight** → **Oyen Insight Premium** menggunakan akun Premium baru yang belum memiliki data pengerjaan. |
| **Expected Result** | 1. Menekan tombol **Back** mengembalikan pengguna tepat ke halaman **Premium** sebelumnya, **bukan** melompat langsung ke Beranda *(regresi [BUG-24](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24))*.<br>2. Label bahasa pada seluruh elemen halaman Premium konsisten dan bebas typo/campuran bahasa janggal *(regresi [BUG-04](./BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04))*.<br>3. Pada **Oyen Insight Premium**, sistem **tidak** memunculkan kesimpulan/angka palsu, melainkan menampilkan *empty state* informatif yang mengajak pengguna mengerjakan latihan/Tryout terlebih dahulu. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-29 — Pencegahan Penghapusan Akun Saat Langganan Premium Masih Aktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-29` |
| **Modul / Fitur** | Premium — Account Lifecycle & Active Subscription Protection |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | §3.1 Menu Lainnya — Pengaturan Akun (hlm. 4), PREMIUM §7 Subscription Steps & §9 FAQ — *Akun, Pembatalan dan masa aktif* (hlm. 104–105) |
| **Preconditions** | 1. Pengguna sudah login menggunakan akun dengan status **Premium Aktif** (langganan berbayar sedang berjalan). |
| **Test Data** | Akun dengan status langganan **Premium Aktif** pada Production Android. |
| **Test Steps** | 1. Buka aplikasi **Oyen Tembus PTN** dengan akun yang berstatus **Premium Aktif**.<br>2. Masuk ke menu **Lainnya** → **Pengaturan / Akun**.<br>3. Pilih opsi **Hapus Akun**.<br>4. Ikuti alur konfirmasi penghapusan akun dan amati respons sistem. |
| **Expected Result** | 1. Sistem **mencegah / memblokir** penghapusan akun secara langsung selama langganan **Premium masih aktif**.<br>2. Muncul peringatan jelas bahwa akun masih memiliki langganan Premium aktif dan mengarahkan pengguna untuk membatalkan langganan terlebih dahulu (misal di Google Play) agar sisa masa aktif berbayar tidak hangus dan tidak terjadi penagihan berulang (*auto-renewal*) tanpa akun. |
| **Actual Result** | **Gagal (`Fail`)** — Akun dengan status **Premium Aktif** tetap **berhasil dihapus** secara langsung tanpa pemblokiran atau kewajiban membatalkan langganan aktif terlebih dahulu *(berisiko menyebabkan pengguna kehilangan akses berbayar maupun tetap tertagih auto-renewal)*. |
| **Evidence** | [tc_prm_29.mp4](./evidence/premium/tc_prm_29.mp4) |
| **Status** | `Fail` |


## Section 4: Partner Test Cases (test-cases folder)

> **New Test Cases Found:** 64

### TC-001 — Profile Icon: Mengamati respons aplikasi ketika ikon profil pada bagian kiri atas Homepage diklik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-001` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Akun Free |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Aplikasi memberikan respons ketika ikon profil diklik. |
| **Actual Result** | Setelah ikon profil diklik, aplikasi mengarahkan pengguna ke halaman Lainnya. |
| **Status** | `PASS` |
| **Evidence** | - Free: [TC-001-Icon Profile(Free)](../../../evidence/TC-001-profile-navigation.mp4)<br>- Premium: [TC-001-Icon profile(premium)](../../../evidence/TC-001-Icon%20profile(premium).mp4) |

---

### TC-002 — Streak Icon Navigation: Mengamati respons aplikasi ketika ikon streak berbentuk api pada Homepage diklik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-002` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Akun Free |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Aplikasi memberikan respons ketika ikon streak diklik. |
| **Actual Result** | Setelah ikon api diklik, aplikasi mengarahkan pengguna ke halaman Jadwal. |
| **Status** | `PASS` |
| **Evidence** | - [TC-002-Icon streak](../../../evidence/TC-002-Icon%20streak.mp4) |

---

### TC-003 — Lightning Icon: Mengamati respons aplikasi ketika ikon petir yang berada di sebelah angka pada Homepage diklik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-003` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Akun Free |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Aplikasi memberikan respons terhadap interaksi pengguna pada ikon petir. |
| **Actual Result** | Setelah ikon petir diklik, aplikasi mengarahkan pengguna ke halaman Performa Saya. |
| **Status** | `PASS` |
| **Evidence** | [TC-003-Icon petir](../../../evidence/TC-003-Icon%20petir.mp4) |

---

### TC-004 — Streak Status Indicator: Memastikan perubahan tampilan ikon streak dan jumlah streak setelah pengguna menyelesaikan misi harian.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-004` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Akun Free |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | 1. Sebelum misi harian diselesaikan, ikon streak ditampilkan berwarna abu-abu tanpa angka. |
| **Actual Result** | Sebelum misi harian diselesaikan, ikon api berwarna abu-abu dan tidak menampilkan angka. Setelah misi harian diselesaikan, ikon api berubah menjadi oranye dan menampilkan angka 1. |
| **Status** | `PASS` |
| **Evidence** | - [TC-004-Icon streak mati](../../../evidence/TC-004-Icon%20streak%20mati.jpg)<br>- [TC-004-Icon streak nyala](../../../evidence/TC-004-Icon%20streak%20nyala.jpg) |

---

### TC-005 — XP Indicator Update: Mengamati perubahan jumlah XP setelah pengguna melakukan aktivitas belajar.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-005` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - XP awal: 37 |
| **Test Steps** | 1. Catat jumlah XP pada Homepage sebelum mengerjakan soal. |
| **Expected Result** | Aplikasi memperbarui jumlah XP setelah pengguna melakukan aktivitas yang menghasilkan XP. |
| **Actual Result** | Jumlah XP pada indikator petir meningkat setelah pengguna mengerjakan 6 soal, dengan 3 jawaban benar dan 3 jawaban salah. Keterangan XP yang muncul setelah menjawab soal menunjukkan penambahan XP, tetapi jumlahnya dapat bervariasi. |
| **Status** | `IN PROGRESS` |
| **Evidence** | - [TC-005-Jumlah xp bertambah](../../../evidence/TC-005-Jumlah%20xp%20bertambah.mp4) |

---

### TC-006 — Mission Chest Popup: Mengamati tampilan informasi peti misi serta respons tombol yang tersedia ketika ikon peti misi pada Homepage diklik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-006` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Akun Free |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | 1. Aplikasi menampilkan pop-up informasi peti misi. |
| **Actual Result** | 1. Ketika ikon peti misi diklik, aplikasi menampilkan pop-up dengan gambar peti dan keterangan "Peti misi masih terkunci". |
| **Status** | `PASS` |
| **Evidence** | - [TC-006-Icon peti misi](../../../evidence/TC-006-Icon%20peti%20misi.mp4) |

---

### TC-007 — Notification Page: Mengamati navigasi, informasi, dan pengaturan notifikasi yang tersedia pada halaman Notification.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-007` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Ikon Notification pada bagian kanan atas Homepage. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | 1. Ikon Notification mengarahkan pengguna ke halaman Notification. |
| **Actual Result** | 1. Ketika ikon Notification diklik, aplikasi mengarahkan pengguna ke halaman Notification. |
| **Status** | `IN PROGRESS` |
| **Evidence** | - [TC-007-Tombol notifikasi](../../../evidence/TC-007-Tombol%20notifikasi.mp4) |

---

### TC-008 — Search Icon Navigation & Search Input: Mengamati navigasi ikon pencarian dan interaksi kolom pencarian pada halaman Exercise.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-008` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Ikon pencarian pada Homepage. |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | 1. Ikon pencarian dapat diklik dan mengarahkan pengguna ke halaman Exercise. |
| **Actual Result** | 1. Ketika ikon pencarian diklik, aplikasi mengarahkan pengguna ke halaman Exercise. |
| **Status** | `PASS` |
| **Evidence** | - [TC-008-Icon pencarian](../../../evidence/TC-008-Icon%20pencarian.mp4) |

---

### TC-009 — Search Results: Memastikan fitur pencarian menampilkan hasil yang sesuai dengan kata kunci yang dimasukkan pengguna.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-009` |
| **Modul / Fitur** | Homepage & Exercise |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Kata kunci pencarian yang tersedia di aplikasi. |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Aplikasi menampilkan topik atau paket soal yang relevan dan sesuai dengan kata kunci pencarian. |
| **Actual Result** | Hasil pencarian yang ditampilkan sesuai dengan kata kunci yang dimasukkan pengguna. |
| **Status** | `PASS` |
| **Evidence** | - [TC-009-Kata kunci pencarian paket](../../../evidence/TC-009-Kata%20kunci%20pencarian%20paket.mp4) |

---

### TC-010 — Search Category Filter: Mengamati perubahan daftar referensi pada halaman pencarian ketika pengguna memilih kategori Semua, Paket Soal, dan Topik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-010` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Kategori Semua. |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Aplikasi menampilkan daftar referensi sesuai kategori yang dipilih pengguna, yaitu Semua, Paket Soal, atau Topik. |
| **Actual Result** | Ketika pengguna memilih kategori Semua, Paket Soal, atau Topik, daftar referensi di bawah kolom pencarian berubah dan menampilkan konten sesuai kategori yang dipilih. |
| **Status** | `PASS` |
| **Evidence** | - [TC-010-Kategori pencarian paket](../../../evidence/TC-010-Kategori%20pencarian%20paket.mp4) |

---

### TC-011 — Topic Navigation: Memastikan referensi topik yang ditampilkan pada kategori Topik dapat diklik dan mengarahkan pengguna ke halaman sesuai judul topik yang dipilih.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-011` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Daftar referensi topik yang sudah dipelajari pengguna. |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | Ketika salah satu referensi topik diklik, aplikasi mengarahkan pengguna ke halaman yang sesuai dengan judul topik yang dipilih. |
| **Actual Result** | Referensi topik dapat diklik dan aplikasi mengarahkan pengguna ke halaman sesuai dengan judul topik yang dipilih. |
| **Status** | `PASS` |
| **Evidence** | [TC-011-Referensi topik](../../../evidence/TC-011-Referensi%20topik.mp4) |

---

### TC-012 — University Profile & UTBK Schedule Popup: Memastikan informasi jurusan dan universitas ditampilkan pada Homepage serta pop-up jadwal UTBK-SNBT dapat dibuka dan ditutup.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-012` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Jurusan: Arsitektur. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | 1. Ikon universitas menampilkan warna yang menyesuaikan universitas yang dipilih. |
| **Actual Result** | 1. Ikon universitas menampilkan warna yang menyesuaikan warna almamater universitas yang dipilih. |
| **Status** | `PASS` |
| **Evidence** | - [TC-012-Tombol univ](../../../evidence/TC-012-Tombol%20univ.mp4)<br>**Notes:** Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. |

---

### TC-013 — View Study Schedule Navigation: Memastikan tombol Lihat jadwal belajar pada pop-up UTBK-SNBT mengarahkan pengguna ke halaman Jadwal.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-013` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Tombol Lihat jadwal belajar. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman Jadwal ketika tombol Lihat jadwal belajar dipilih. |
| **Actual Result** | Ketika tombol Lihat jadwal belajar diklik, aplikasi mengarahkan pengguna ke halaman Jadwal. |
| **Status** | `PASS` |
| **Evidence** | - [TC-013-Lihat jadwal belajar](../../../evidence/TC-013-Lihat%20jadwal%20belajar.mp4) |

---

### TC-014 — Change UTBK Date: Memastikan pengguna dapat mengubah tanggal UTBK-SNBT melalui pilihan tanggal yang tersedia dan melihat perubahan informasi tanggal pada pop-up.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-014` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Pilihan tanggal UTBK-SNBT: Selasa, 20 April 2027 sampai Kamis, 29 April 2027. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan tanggal UTBK-SNBT yang tersedia. |
| **Actual Result** | Ketika pilihan Ubah tanggal UTBK-ku diklik, aplikasi menampilkan pilihan tanggal mulai Selasa, 20 April sampai Kamis, 29 April. Setelah pengguna memilih tanggal yang berbeda, keterangan tanggal pada kolom bagian atas pop-up berubah menyesuaikan tanggal yang dipilih. |
| **Status** | `PASS` |
| **Evidence** | - [TC-014-Ubah tanggal utbk](../../../evidence/TC-014-Ubah%20tanggal%20utbk.mp4) |

---

### TC-015 — Add Exam Date to Calendar: Memastikan fitur Tambah hari ujian ke kalender dapat membuka Google Calendar dan menambahkan jadwal hari ujian ke kalender pengguna.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-015` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Pilihan Tambah hari ujian ke kalender. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan aplikasi untuk membuka tautan. |
| **Actual Result** | Ketika pilihan Tambah hari ujian ke kalender diklik, perangkat menampilkan pilihan "Open with" berupa Chrome atau Mi Browser. Setelah salah satu browser dipilih, aplikasi mengarahkan pengguna ke Google Calendar. Jadwal hari ujian berhasil ditambahkan ke Google Calendar. |
| **Status** | `PASS` |
| **Evidence** | - [TC-015](../../../evidence/TC-015-Tambah%20tgl%20google%20calender.mp4)<br>- [TC-015](../../../evidence/TC-015-Tambah%20tgl.jpg) |

---

### TC-016 — Add Study Schedule to Calendar: Memastikan fitur Tambah jadwal belajar dapat membuka Google Calendar dan menambahkan jadwal belajar berulang ke kalender pengguna.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-016` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Pilihan Tambah jadwal belajar. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan aplikasi untuk membuka tautan. |
| **Actual Result** | Ketika pilihan Tambah jadwal belajar diklik, perangkat menampilkan pilihan "Open with" berupa Chrome atau Mi Browser. Setelah browser dipilih, aplikasi mengarahkan pengguna ke Google Calendar. Jadwal belajar mingguan ditampilkan untuk hari Senin, Selasa, Rabu, Kamis, Jumat, dan Sabtu, dengan tanggal akhir 21 April 2027. Jadwal berhasil ditambahkan ke Google Calendar. |
| **Status** | `PASS` |
| **Evidence** | - [TC-016](../../../evidence/TC-016-Hari%20belajar%20google%20calender.mp4)<br>- [TC-016](../../../evidence/TC-016-Tambah%20hari%20belajar.mp4) |

---

### TC-017 — UTBK Countdown Icon Navigation: Memastikan ikon kalender dan informasi hitung mundur UTBK pada Homepage dapat diklik dan mengarahkan pengguna ke pop-up Menuju UTBK-SNBT.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-017` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Ikon kalender dengan keterangan tanggal 21 APR. |
| **Test Steps** | 1. Login menggunakan akun Free. |
| **Expected Result** | 1. Homepage menampilkan ikon kalender dengan tanggal UTBK-SNBT dan informasi hitung mundur. |
| **Actual Result** | Pada Homepage terdapat ikon kalender dengan keterangan tanggal 21 APR dan informasi hitung mundur 117 hari lagi. Ketika ikon kalender atau informasi hitung mundur diklik, aplikasi menampilkan pop-up Menuju UTBK-SNBT yang sama dengan pop-up yang muncul ketika identitas universitas diklik. |
| **Status** | `PASS` |
| **Evidence** | - [TC-017](../../../evidence/TC-017-Tombol%20kalender.mp4) |

---

### TC-018 — Daily Rewards Popup: Mengamati tampilan pop-up Hadiah Harian dan informasi hadiah yang tersedia selama tujuh hari.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-018` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Exploratory` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Ikon hadiah di samping ikon kalender. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | Aplikasi menampilkan pop-up Hadiah Harian beserta informasi hadiah yang tersedia untuk setiap hari selama tujuh hari. |
| **Actual Result** | Ketika ikon hadiah diklik, aplikasi menampilkan pop-up dengan judul "Hadiah Harian" dan keterangan "Belajar tiap hari, hadiahnya makin besar." |
| **Status** | `PASS` |
| **Evidence** | - [TC-018](../../../evidence/TC-018-Tombol%20hadiah.mp4) |

---

### TC-019 — Daily Reward Progress: Mengamati persyaratan dan perubahan progres pengguna untuk memperoleh hadiah harian.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-019` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Persyaratan: Menjawab 5 soal hari ini. |
| **Test Steps** | 1. Buka pop-up Hadiah Harian. |
| **Expected Result** | 1. Aplikasi menampilkan persyaratan untuk memperoleh hadiah harian. |
| **Actual Result** | Pada bagian hadiah hari pertama ditampilkan persyaratan "Jawab 5 soal hari ini" dengan progres awal 0/5. Jumlah progres dapat berubah menyesuaikan jumlah soal yang telah dikerjakan pengguna. Di bawahnya terdapat garis indikator yang bergerak mengikuti progres pengerjaan soal. Terdapat pula keterangan "Atau selesaikan satu pelajaran". |
| **Status** | `PASS` |
| **Evidence** | - [TC-019](../../../evidence/TC-019-Garis%20indikator%20berubah.jpg)<br>- [TC-019](../../../evidence/TC-019-Persyaratan%20hadiah.jpg)<br>**Notes:** Persyaratan hadiah hari pertama dapat dipenuhi melalui pengerjaan lima soal atau menyelesaikan satu pelajaran. |

---

### TC-020 — Daily Reward Start Learning Navigation: Memastikan tombol Mulai Belajar pada pop-up Hadiah Harian mengarahkan pengguna ke halaman video pembelajaran berdasarkan misi pertama pada hari tersebut.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-020` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Tombol Mulai Belajar. |
| **Test Steps** | 1. Buka pop-up Hadiah Harian. |
| **Expected Result** | Ketika tombol Mulai Belajar diklik, aplikasi mengarahkan pengguna ke halaman video pembelajaran yang sesuai dengan misi pertama pada hari tersebut. |
| **Actual Result** | Ketika tombol Mulai Belajar diklik, aplikasi mengarahkan pengguna ke halaman video pembelajaran berdasarkan misi pertama pada hari tersebut. |
| **Status** | `PASS` |
| **Evidence** | - [TC-020](../../../evidence/TC-020-Mulai%20belajar-hadiah.mp4)<br>**Notes:** Pengujian berfokus pada navigasi dari pop-up Hadiah Harian menuju video pembelajaran berdasarkan misi pertama hari tersebut. |

---

### TC-021 — Daily Reward Claim Availability: Mengamati perubahan indikator hadiah dan tampilan pop-up ketika persyaratan hadiah harian telah diselesaikan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-021` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen. |
| **Test Data** | - Hadiah hari pertama: +10 XP. |
| **Test Steps** | 1. Selesaikan persyaratan hadiah harian. |
| **Expected Result** | 1. Ikon hadiah berubah menjadi warna oranye dan menampilkan titik oranye sebagai penanda hadiah yang dapat diklaim. |
| **Actual Result** | Setelah persyaratan hadiah harian diselesaikan, ikon hadiah pada Homepage berubah menjadi oranye dan menampilkan titik oranye. Ketika ikon diklik, aplikasi menampilkan pop-up Hadiah Harian. Bagian persyaratan pengerjaan soal tidak lagi ditampilkan dan digantikan dengan tombol "Ambil +10 XP" di bawah kolom hadiah hari pertama sampai hari ketujuh. |
| **Status** | `PASS` |
| **Evidence** | -[TC-021](../../../evidence/TC-021-Syarat%20terpenuhi-hadiah.mp4) |

---

### TC-022 — Locked Score Prediction Popup: Mengamati informasi persyaratan untuk membuka fitur Prediksi Skor pada Homepage.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-022` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login. |
| **Test Data** | - Kartu Prediksi skor terkunci. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | Aplikasi menampilkan pop-up informasi persyaratan membuka Prediksi Skor, daftar subtes, progres pengerjaan, dan informasi perhitungan. |
| **Actual Result** | Ketika kartu Prediksi skor terkunci diklik, muncul pop-up "Buka prediksi skor" dengan keterangan "Jawab minimal 3 soal di tiap subtes · 0/7 siap". Pop-up menampilkan tujuh subtes, yaitu Penalaran Umum, Pengetahuan dan Pemahaman Umum, Pemahaman Bacaan dan Menulis, Pengetahuan Kuantitatif, Literasi Bahasa Indonesia, Literasi Bahasa Inggris, dan Penalaran Matematika. Setiap subtes menampilkan progres 0/3 dan tombol Latih. Terdapat bagian Cara Oyen menghitung dan tombol Tutup. |
| **Status** | `PASS` |
| **Evidence** | -[TC-022](../../../evidence/TC-022-Prediksi%20skor.mp4) |

---

### TC-023 — Score Prediction Practice Navigation: Memastikan tombol Latih pada daftar subtes Prediksi Skor mengarahkan pengguna ke halaman latihan sesuai subtes yang dipilih.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-023` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna berada di Homepage. |
| **Test Data** | - Subtes Penalaran Umum (PU). |
| **Test Steps** | 1. Buka pop-up Buka prediksi skor. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman latihan sesuai subtes yang dipilih. |
| **Actual Result** | Setelah tombol Latih pada Penalaran Umum diklik, aplikasi mengarahkan pengguna ke halaman Drill PU. Halaman menampilkan topik latihan "Semua, sebagian, tidak ada" dan soal latihan Penalaran Umum. |
| **Status** | `PASS` |
| **Evidence** | - [TC-023](../../../evidence/TC-023-Latih%20prediksi%20skor.mp4) |

---

### TC-024 — Completed Challenge Detail Popup: Mengamati informasi detail Challenge ketika pengguna memilih misi yang telah diselesaikan pada jalur belajar Homepage.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-024` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna berada di Homepage. |
| **Test Data** | - Challenge: Simpulan & maksud penulis. |
| **Test Steps** | 1. Buka Homepage. |
| **Expected Result** | Aplikasi menampilkan detail Challenge yang dipilih, termasuk status penyelesaian dan informasi pencapaian pengguna. |
| **Actual Result** | Ketika Challenge "Simpulan & maksud penulis" diklik, aplikasi menampilkan pop-up detail dengan informasi: |
| **Status** | `PASS` |
| **Evidence** | - [TC-024](../../../evidence/TC-024-Challenges%20selesai.mp4) |

---

### TC-025 — Learning Video Detail Popup: Mengamati informasi detail video pembelajaran ketika pengguna memilih video pada jalur belajar Homepage.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-025` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna berada di Homepage. |
| **Test Data** | - Video 2. |
| **Test Steps** | 1. Buka Homepage. |
| **Expected Result** | Aplikasi menampilkan informasi video pembelajaran dan pilihan tindakan yang tersedia. |
| **Actual Result** | Aplikasi menampilkan pop-up dengan informasi: |
| **Status** | `PASS` |
| **Evidence** | - [TC-025](../../../evidence/TC-025-Challenges%20belum%20dikerjakan.mp4) |

---

### TC-026 — Learning Video Player Navigation: Memastikan tombol Tonton video membuka halaman pemutar video pembelajaran dan menampilkan kontrol pemutaran yang tersedia.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-026` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna berada di Homepage. |
| **Test Data** | - Video 3: Data diganti. |
| **Test Steps** | 1. Buka pop-up detail video pembelajaran. |
| **Expected Result** | Aplikasi membuka halaman pemutar video dan menampilkan konten serta kontrol pembelajaran yang tersedia. |
| **Actual Result** | Setelah tombol Tonton video diklik, aplikasi membuka halaman pemutar video "Data diganti". Halaman menampilkan: |
| **Status** | `PASS` |
| **Evidence** | - [TC-026](../../../evidence/TC-026-Tonton%20vidio.mp4) |

---

### TC-027 — Oyen Skill Scan Navigation: Mengamati navigasi dari informasi Oyen Skill Scan pada Homepage menuju halaman pengenalan Skill Scan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-027` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna sudah login. |
| **Test Data** | - Tautan "Coba Oyen Skill Scan untuk tahu mulai dari mana". |
| **Test Steps** | 1. Buka Homepage. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman pengenalan Oyen Skill Scan yang menampilkan informasi dan pilihan untuk memulai atau melewati fitur. |
| **Actual Result** | Setelah informasi Oyen Skill Scan diklik, aplikasi menampilkan halaman pengenalan Oyen Skill Scan. Halaman menjelaskan bahwa fitur digunakan untuk mengetahui kemampuan awal pengguna melalui beberapa soal singkat, tanpa nilai. Terdapat tombol Mulai scan dan Lewati dulu. |
| **Status** | `PASS` |
| **Evidence** | - [TC-027](../../../evidence/TC-027-Skill%20scan.mp4) |

---

### TC-028 — Locked Mission Chest Popup: Mengamati informasi peti misi ketika pengguna memilih peti yang masih terkunci pada jalur belajar Homepage.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-028` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | 1. Pengguna berada di Homepage. |
| **Test Data** | - Peti Misi. |
| **Test Steps** | 1. Buka Homepage. |
| **Expected Result** | Aplikasi menampilkan informasi bahwa peti masih terkunci beserta jumlah misi yang harus diselesaikan dan pilihan tindakan yang tersedia. |
| **Actual Result** | Ketika Peti Misi diklik, aplikasi menampilkan pop-up dengan keterangan "Peti masih terkunci". Di bawahnya terdapat informasi "Tuntaskan 8 misi lagi hari ini untuk membukanya." Pop-up menyediakan tombol Lanjut dan Tutup. |
| **Status** | `PASS` |
| **Evidence** | - [TC-028](../../../evidence/TC-028-Peti%20terkunci.mp4) |

---

### TC-029 — Prediksi Skor: Memastikan prediksi skor ditampilkan setelah seluruh subtest memenuhi minimal 3 soal yang dijawab.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-029` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login dan berada di halaman Homepage. |
| **Test Data** | - 7 subtest UTBK. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | - Kolom Prediksi Skor menampilkan hasil prediksi setelah seluruh subtest memenuhi persyaratan. |
| **Actual Result** | - Setelah seluruh subtest dikerjakan minimal 3 soal, kolom Prediksi Skor menampilkan hasil prediksi. |
| **Status** | `PASS` |
| **Evidence** | - [TC-029](../../../evidence/TC-029-Prediksi%20skor%20terisi.jpg) |

---

### TC-030 — Navigasi Kolom Prediksi Skor: Memastikan kolom Prediksi Skor dapat diklik dan mengarahkan user ke halaman Performa Saya.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-030` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login dan berada di halaman Homepage. |
| **Test Data** | Kolom Prediksi Skor pada Homepage. |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Performa Saya. |
| **Actual Result** | - Setelah kolom Prediksi Skor diklik, user berpindah ke halaman Performa Saya. |
| **Status** | `PASS` |
| **Evidence** | - [TC-030](../../../evidence/TC-030-Klik%20Prediksi%20skor.mp4) |

---

### TC-031 — Replay Completed Mission: Memastikan misi yang sudah diselesaikan pada hari sebelumnya dapat dibuka dan dikerjakan kembali.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-031` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Learning Path. |
| **Expected Result** | - Misi yang sudah selesai dapat dibuka kembali. |
| **Actual Result** | - Saat misi yang sudah selesai diklik, muncul pilihan **Main Lagi**. |
| **Status** | `PASS` |
| **Evidence** | - [TC-031](../../../evidence/TC-031-Misi%20yang%20selesai.mp4) |

---

### TC-032 — Mission Detail Popup: Memastikan popup misi yang belum dikerjakan menampilkan pilihan tindakan yang tersedia.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-032` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Learning Path. |
| **Expected Result** | - Sistem menampilkan detail misi dan pilihan tindakan yang tersedia. |
| **Actual Result** | - Popup menampilkan pilihan: |
| **Status** | `PASS` |
| **Evidence** | -[TC-032](../../../evidence/TC-032-Misi%20bisa%20dikerjakan.mp4) |

---

### TC-033 — Watch Learning Video Navigation: Memastikan pilihan Tonton Video mengarahkan user ke halaman pembelajaran video.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-033` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Klik salah satu misi yang belum dikerjakan. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Tonton Video yang sesuai dengan misi yang dipilih. |
| **Actual Result** | - Setelah memilih Tonton Video, user diarahkan ke halaman Tonton Video. |
| **Status** | `PASS` |
| **Evidence** | - [TC-033](../../../evidence/TC-033-Pilih%20tonton%20vidio.mp4) |

---

### TC-034 — Video Player Controls: Memastikan tombol kontrol video dapat digunakan untuk menjalankan dan menghentikan sementara video.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-034` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Amati kontrol pemutar video. |
| **Expected Result** | - Video dapat dijalankan dan dihentikan sementara melalui tombol kontrol. |
| **Actual Result** | - Tombol kontrol dapat digunakan untuk menjalankan video. |
| **Status** | `PASS` |
| **Evidence** | - [TC-034](../../../evidence/TC-034-Tombol%20kontrol.mp4) |

---

### TC-035 — Video Playback Mode — Otomatis: Memastikan video dapat berjalan secara otomatis dari awal hingga akhir ketika mode Otomatis dipilih.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-035` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Cari pilihan mode pembelajaran di bawah pemutar video. |
| **Expected Result** | - Video berjalan secara otomatis dari awal hingga akhir. |
| **Actual Result** | - Pada mode Otomatis, video berjalan dari awal hingga akhir. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-036 — Video Playback Mode — Ketuk per Langkah: Memastikan video berhenti pada setiap langkah dan hanya melanjutkan setelah user memberikan tindakan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-036` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive / Negative` | `High` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Pilih mode **Ketuk per Langkah**. |
| **Expected Result** | - Video berhenti pada setiap langkah. |
| **Actual Result** | - Video tetap berjalan terus secara otomatis meskipun mode Ketuk per Langkah sudah dipilih. |
| **Status** | `FAIL` |
| **Evidence** |  |

---

### TC-037 — Video Playback Mode — Coba Sendiri: Memastikan user dapat menjawab sendiri pada bagian video yang menyediakan pilihan jawaban.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-037` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Pilih mode **Coba Sendiri**. |
| **Expected Result** | - User dapat memilih dan memberikan jawaban sendiri. |
| **Actual Result** | - Pada mode Coba Sendiri, user dapat menjawab sendiri ketika bagian interaktif dengan pilihan jawaban muncul. |
| **Status** | `PASS` |
| **Evidence** |  |

---

### TC-038 — Text / Translation Toggle: Memastikan pengaturan Teks Nyala dapat menampilkan dan menyembunyikan terjemahan atau teks pendamping video.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-038` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Amati pilihan **Teks Nyala**. |
| **Expected Result** | - Ketika Teks Nyala aktif, terjemahan atau teks pendamping ditampilkan. |
| **Actual Result** | - Saat Teks Nyala diaktifkan, terjemahan ditampilkan. |
| **Status** | `PASS` |
| **Evidence** | - [TC-038](../../../evidence/TC-038-Teks%20nyala%20mati%20vidio.mp4) |

---

### TC-039 — Oyen Voice Toggle: Memastikan pengaturan Suara Oyen dapat mengaktifkan dan menonaktifkan suara narasi pada video.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-039` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Amati pilihan **Suara Oyen**. |
| **Expected Result** | - Ketika Suara Oyen aktif, suara narasi terdengar. |
| **Actual Result** | - Saat Suara Oyen aktif, suara Oyen terdengar. |
| **Status** | `PASS` |
| **Evidence** | - [TC-039](../../../evidence/TC-039-Tombol%20mute.mp4) |

---

### TC-040 — Transkrip & Adegan: Memastikan pilihan judul adegan pada bagian Transkrip & Adegan dapat mengarahkan pemutaran video ke bagian waktu yang sesuai.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-040` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Buka bagian **Transkrip & Adegan**. |
| **Expected Result** | - Transkrip menampilkan isi video berdasarkan waktu atau detik tertentu. |
| **Actual Result** | - Transkrip menampilkan isi video berdasarkan waktu dan judul adegan. |
| **Status** | `PASS` |
| **Evidence** | - [TC-040](../../../evidence/TC-040-Tombol%20transkrip.mp4) |

---

### TC-041 — Replay Video: Memastikan video dapat diputar ulang setelah selesai ditonton.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-041` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Putar video hingga selesai. |
| **Expected Result** | - Setelah video selesai, tersedia pilihan Putar Ulang. |
| **Actual Result** | - Setelah video selesai, tersedia fitur Putar Ulang. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-042 — Continue to Exercise: Memastikan tombol Lanjut ke Latihan mengarahkan user ke halaman latihan soal yang relevan dengan video pembelajaran.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-042` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** |  |
| **Test Steps** | 1. Amati bagian bawah halaman Tonton Video. |
| **Expected Result** | - Sistem mengarahkan user ke halaman latihan soal. |
| **Actual Result** | - Setelah tombol Lanjut ke Latihan diklik, user berpindah ke halaman latihan soal yang relevan dengan video. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-043 — Exercise Result: Memastikan sistem menampilkan hasil setelah user menyelesaikan latihan soal dari video pembelajaran.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-043` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `High` |
| **Preconditions** | - User sudah menyelesaikan latihan soal yang berasal dari video pembelajaran. |
| **Test Data** |  |
| **Test Steps** | 1. Masuk ke halaman latihan soal melalui tombol Lanjut ke Latihan. |
| **Expected Result** | - Sistem menampilkan hasil pengerjaan latihan. |
| **Actual Result** | - Setelah latihan selesai, sistem menampilkan hasil berupa: |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Nilai XP, akurasi, combo, dan Cakar mengikuti hasil pengerjaan user. |

---

### TC-044 — Review Topic Drill Navigation: Memastikan user dapat membuka latihan ulang berdasarkan topik yang perlu dipelajari kembali.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-044` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah menyelesaikan latihan soal. |
| **Test Data** |  |
| **Test Steps** | 1. Amati bagian topik yang perlu diulang pada halaman hasil latihan. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Drill. |
| **Actual Result** | - Ketika pilihan Latihan diklik, user berpindah ke halaman Drill sesuai topik yang perlu diulang. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-045 — Exercise Result Action: Memastikan halaman hasil latihan menyediakan pilihan untuk melanjutkan atau mengulangi latihan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-045` |
| **Modul / Fitur** | Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah menyelesaikan latihan soal. |
| **Test Data** |  |
| **Test Steps** | 1. Amati bagian bawah halaman hasil latihan. |
| **Expected Result** | - Tersedia pilihan Lanjut dan Ulangi. |
| **Actual Result** | - Halaman hasil latihan menampilkan dua pilihan, yaitu Lanjut dan Ulangi. |
| **Status** | `IN PROGRESS` |
| **Evidence** | **Notes:** Perilaku setelah masing-masing tombol diklik masih perlu diuji secara terpisah. |

---

### TC-046 — Locked Mission Popup: Memastikan sistem menampilkan popup ketika user memilih misi yang belum terbuka karena misi sebelumnya belum diselesaikan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-046` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** | - Misi sebelumnya: Rata-rata & jumlah data. |
| **Test Steps** | 1. Buka halaman Learning Path. |
| **Expected Result** | - Sistem menampilkan popup dengan informasi bahwa misi belum terbuka. |
| **Actual Result** | - Ketika misi terkunci diklik, muncul popup bertuliskan **Belum Terbuka**. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-047 — Locked Mission – Lanjut Navigation: Memastikan tombol Lanjut pada popup misi terkunci mengarahkan user ke misi sebelumnya yang harus diselesaikan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-047` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Klik misi yang masih terkunci. |
| **Expected Result** | - Sistem mengarahkan user ke halaman misi sebelumnya yang harus diselesaikan terlebih dahulu. |
| **Actual Result** | - Setelah tombol Lanjut diklik, user diarahkan ke halaman misi Rata-rata & jumlah data. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-048 — Locked Mission – Tutup Popup: Memastikan tombol Tutup dapat menutup popup misi terkunci.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-048` |
| **Modul / Fitur** | Homepage / Learning Path |
| **Tipe / Prioritas** | `Positive` | `Low` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Klik salah satu misi yang masih terkunci. |
| **Expected Result** | - Popup tertutup. |
| **Actual Result** | - Setelah tombol Tutup diklik, popup tertutup. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-049 — Floating Button – Lanjut Belajar: Memastikan tombol Lanjut Belajar muncul saat user melakukan scroll ke bawah dan dapat mengarahkan tampilan kembali ke bagian Learning Path misi hari ini.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-049` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | - Tombol Lanjut Belajar muncul ketika user melakukan scroll ke bawah. |
| **Actual Result** | - Setelah user melakukan scroll ke bawah, tombol Lanjut Belajar muncul. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Tombol berfungsi sebagai shortcut untuk memudahkan user kembali ke bagian misi hari ini tanpa harus melakukan scroll secara manual. |

---

### TC-050 — Tanya Oyen Navigation: Memastikan tombol Tanya Oyen mengarahkan user ke halaman Tutor Oyen AI.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-050` |
| **Modul / Fitur** | Homepage |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Homepage. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Tutor Oyen AI. |
| **Actual Result** | - Setelah fitur Tanya Oyen diklik, user diarahkan ke halaman Tutor Oyen AI. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-051 — AI Permission Popup: Memastikan tombol Atur Izin AI menampilkan popup penjelasan mengenai penggunaan data oleh fitur AI.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-051` |
| **Modul / Fitur** | Tutor Oyen AI |
| **Tipe / Prioritas** | `Positive` | `High` |
| **Preconditions** | - User berada di halaman Tutor Oyen AI. |
| **Test Data** |  |
| **Test Steps** | 1. Klik tombol **Atur Izin AI**. |
| **Expected Result** | - Sistem menampilkan popup penjelasan izin AI. |
| **Actual Result** | - Setelah tombol Atur Izin AI diklik, muncul popup berisi penjelasan mengenai data yang dikirim dan tidak dikirim. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** |

---

### TC-052 — AI Permission Action: Memastikan sistem memberikan respons sesuai pilihan user pada popup izin AI.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-052` |
| **Modul / Fitur** | Tutor Oyen AI |
| **Tipe / Prioritas** | `Positive` | `High` |
| **Preconditions** | - Popup pengaturan izin AI sedang ditampilkan. |
| **Test Data** |  |
| **Test Steps** | 1. Klik tombol Atur Izin AI. |
| **Expected Result** | - Ketika Nanti Dulu dipilih, popup tertutup. |
| **Actual Result** | - Ketika Nanti Dulu diklik, popup menghilang. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Pengujian ini mencakup respons kedua pilihan pada popup. Detail fungsi room chat akan didokumentasikan pada test case berikutnya. |

---

### TC-053 — Performa – Rekomendasi Topik: Memeriksa tampilan rekomendasi topik berdasarkan performa user.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-053` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User sudah login dan memiliki riwayat pengerjaan soal. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Insight. |
| **Expected Result** | Sistem menampilkan akurasi, mata pelajaran yang perlu diperkuat, dan rekomendasi topik berikutnya sesuai performa user. |
| **Actual Result** | Keterangan menampilkan akurasi 63%, menyebut Literasi Bahasa Inggris sebagai bagian yang perlu diperkuat, dan merekomendasikan Connectors. Tersedia pilihan **Latih Topik Ini** dan **Bahas dengan Tutor Oyen**. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Tampilan sudah teramati pada satu akun. Kesesuaian rekomendasi dengan riwayat akun lain belum diuji. |

---

### TC-054 — Navigasi Latih Topik Ini: Memastikan tombol Latih Topik Ini membuka drill sesuai topik rekomendasi.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-054` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User berada di Insight → Performa dan rekomendasi topik tersedia. |
| **Test Data** | Literasi Bahasa Inggris (LBE) – Connectors. |
| **Test Steps** | 1. Klik **Latih Topik Ini** pada bagian rekomendasi. |
| **Expected Result** | Sistem membuka halaman drill sesuai topik yang direkomendasikan. |
| **Actual Result** | User diarahkan ke halaman drill LBE yang menampilkan soal beserta jawaban untuk topik Connectors. |
| **Status** | `PASS` |
| **Evidence** |  |

---

### TC-055 — Navigasi Bahas dengan Tutor Oyen: Memastikan tombol Bahas dengan Tutor Oyen membuka halaman Tutor Oyen AI.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-055` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User berada di Insight → Performa dan rekomendasi topik tersedia. |
| **Test Data** |  |
| **Test Steps** | 1. Klik **Bahas dengan Tutor Oyen**. |
| **Expected Result** | Sistem mengarahkan user ke halaman Tutor Oyen AI. |
| **Actual Result** | Setelah tombol diklik, user diarahkan ke halaman Tutor Oyen AI. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** TC ini belum mencakup apakah topik Connectors otomatis terbawa ke chat. |

---

### TC-056 — Performa – Ringkasan Performa: Memastikan ringkasan performa ditampilkan pada halaman Performa.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-056` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah login dan memiliki riwayat pengerjaan soal. |
| **Test Data** |  |
| **Test Steps** | 1. Buka halaman Insight → Performa. |
| **Expected Result** | Ringkasan menampilkan akurasi, jumlah soal dikerjakan, rata-rata waktu per soal, penguasaan materi, dan grafik akurasi. |
| **Actual Result** | Pada akun yang diuji, ringkasan menampilkan akurasi 63%, 118 soal dikerjakan, rata-rata 9 detik per soal, dan penguasaan materi 53%, beserta grafik akurasi. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Angka merupakan data akun saat pengujian, bukan nilai tetap untuk semua user. |

---

### TC-057 — Performa – Filter Rentang Waktu: Memastikan user dapat memilih rentang waktu 7 hari, 30 hari, dan Semua pada Ringkasan Performa.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-057` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User sudah berada di bagian Ringkasan Performa. |
| **Test Data** | 7 hari, 30 hari, Semua. |
| **Test Steps** | 1. Pilih **7 hari** dan amati ringkasan serta grafik. |
| **Expected Result** | Pilihan aktif berubah sesuai filter yang dipilih. Ringkasan dan grafik menampilkan data sesuai rentang waktu tersebut. |
| **Actual Result** | Ketiga pilihan dapat dipilih. Pada 7 hari dan 30 hari, grafik menampilkan akurasi per hari latihan. Pada Semua, grafik menampilkan akurasi per minggu. Angka ringkasan yang terlihat pada rekaman tetap sama. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** PASS untuk interaksi filter dan perubahan tampilan grafik. Ketepatan perhitungan data setiap rentang belum diverifikasi. |

---

### TC-058 — Performa – Grafik Akurasi Interaktif: Memastikan titik pada grafik akurasi dapat dipilih untuk melihat persentase pada waktu tertentu.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-058` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | - User berada di Ringkasan Performa. |
| **Test Data** |  |
| **Test Steps** | 1. Amati grafik akurasi. |
| **Expected Result** | Persentase akurasi muncul pada titik yang dipilih dan berubah sesuai titik data yang dipilih. |
| **Actual Result** | Pada rekaman, label persentase terlihat pada titik grafik yang aktif, termasuk 54% pada 24 Desember dan 64% pada 17 Desember di tampilan Semua. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Nilai persentase mengikuti data akun dan rentang waktu yang dipilih. |

---

### TC-059 — Performa – Peta Penguasaan Materi: Memeriksa tampilan peta penguasaan materi pada subtes dengan data yang belum cukup dan subtes yang sudah memiliki data.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-059` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User sudah login dan berada di Insight → Performa. |
| **Test Data** |  |
| **Test Steps** | 1. Scroll ke bagian Peta Penguasaan Materi. |
| **Expected Result** | Kartu menampilkan informasi penguasaan sesuai data yang tersedia. Jika data belum cukup, sistem menampilkan keterangannya. |
| **Actual Result** | Beberapa subtes menampilkan keterangan belum cukup soal atau belum ada data. Pengetahuan Kuantitatif menampilkan penguasaan 67%. Detail kartu juga memuat kompetensi terkuat, terlemah, dan rata-rata waktu jika datanya tersedia. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Persentase mengikuti data akun saat pengujian. |

---

### TC-060 — Performa – Detail Unit Subtes: Memastikan kartu subtes membuka halaman unit yang sesuai.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-060` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User berada di Peta Penguasaan Materi. |
| **Test Data** |  |
| **Test Steps** | 1. Klik kartu Penalaran Umum. |
| **Expected Result** | Sistem membuka halaman unit sesuai subtes yang dipilih dan menampilkan topik terkait. |
| **Actual Result** | Penalaran Umum membuka Unit PU dengan topik “Semua, sebagian, tidak ada”. Pengetahuan Kuantitatif membuka Unit PK dengan topik “Sifat bilangan, FPB & KPK”. |
| **Status** | `PASS` |
| **Evidence** |  |

---

### TC-061 — Performa – Lihat Materi dari Peta Penguasaan: Memastikan tombol Lihat Materi membuka materi sesuai topik yang dipilih.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-061` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User berada di halaman Unit PU atau Unit PK. |
| **Test Data** |  |
| **Test Steps** | 1. Pilih topik pada halaman unit. |
| **Expected Result** | Materi yang terbuka sesuai dengan topik yang dipilih. |
| **Actual Result** | Pada rekaman, halaman materi menampilkan topik “Semua, sebagian, tidak ada” dan “Sifat bilangan, FPB & KPK”, beserta penjelasan masing-masing. |
| **Status** | `PASS` |
| **Evidence** |  |

---

### TC-062 — Performa – Latihan Soal dari Peta Penguasaan: Memastikan tombol Latihan Soal membuka drill sesuai topik.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-062` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User berada di halaman unit subtes. |
| **Test Data** |  |
| **Test Steps** | 1. Pilih topik “Semua, sebagian, tidak ada”. |
| **Expected Result** | Sistem membuka drill PU dengan soal sesuai topik yang dipilih. |
| **Actual Result** | Halaman Drill PU terbuka dan menampilkan soal dengan pilihan jawaban. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** Belum mencakup pengiriman jawaban atau hasil latihan. |

---

### TC-063 — Performa – Topik yang Perlu Diperkuat: Memeriksa informasi topik yang perlu diperkuat pada halaman Performa Saya.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-063` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Positive` | `Medium` |
| **Preconditions** | User memiliki riwayat pengerjaan soal. |
| **Test Data** |  |
| **Test Steps** | 1. Buka Insight → Performa. |
| **Expected Result** | Sistem menampilkan topik yang perlu diperkuat beserta informasi penguasaan dan pilihan untuk membuka materi atau latihan. |
| **Actual Result** | Kartu “Sifat bilangan, FPB & KPK” menampilkan informasi penguasaan, jumlah soal yang dikerjakan, akurasi, serta tombol **Lihat Materi** dan **Latihan Soal**. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** TC ini mencakup tampilan kartu, bukan navigasi kedua tombol dari bagian ini. |

---

### TC-117 — PTN Insight – Form Kampus Impian: Memastikan form penambahan kampus impian menyediakan tombol Batal dan Simpan serta tombol Batal dapat membatalkan aksi penambahan pilihan.

| **Field** | **Value** |
| :--- | :--- |
| **Test Case ID** | `TC-117` |
| **Modul / Fitur** | Insight |
| **Tipe / Prioritas** | `Functional Testing` | `Medium` |
| **Preconditions** | - Pengguna berada di halaman kategori Kampus. |
| **Test Data** |  |
| **Test Steps** | 1. Klik tombol Tambah Pilihan. |
| **Expected Result** | - Form menyediakan tombol Batal dan Simpan. |
| **Actual Result** | Pada form penambahan kampus impian tersedia tombol Batal dan Simpan. Ketika tombol Batal diklik, aksi penambahan pilihan berhasil dibatalkan. |
| **Status** | `PASS` |
| **Evidence** | **Notes:** - |

---

