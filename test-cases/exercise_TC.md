# Test Case ? Modul Exercise

> Bagian dari dokumentasi QA **Oyen Tembus PTN**. [? Kembali ke Master Index & Release Governance](../TEST_CASE_OYEN_TEMBUS_PTN.md)

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Exercise — Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, dan PawPlay (`TC-EXC`) |
| **Fokus Pengujian** | Functional, Access Control, Scoring & Resilience — Positive, Negative, Boundary, Edge Case, **User Critical Journey (UCJ)**, dan **Risk-Based Testing (RBT)** (`Likelihood 1–5 × Impact 1–5 = Risk Score 1–25`) beserta **Acceptance Criteria (AC)** |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§3.1, Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, PawPlay, Jurnal Soal, & Gamification XP — hlm. 3–4, 22–63, 69, 111) & Observasi Live `mobile-mcp` di dalam tab `Exercise` (`192.168.1.14:41929`, Navigation Lock) |
| **Total Test Case** | **75 Test Case** (`22 Positive` \| `16 Negative` \| `6 Boundary` \| `6 Edge Case` \| `8 User Critical Journey` \| `17 Risk-Based Testing`) |
| **Progres Eksekusi** | **17 Pass** \| **3 Fail** \| **3 Partial** (`TC-EXC-05`, `TC-EXC-13`, `TC-EXC-49`) \| **52 Not Executed** *(termasuk `TC-EXC-51` s.d. `TC-EXC-75`)* |
| **Relasi Bug Eksisting** | [BUG-02](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02) (Pencarian materi tidak menerima input), [BUG-08](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08) (Ketidaksesuaian jumlah soal Drill 50 vs 10), [BUG-09](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-09) (Bookmark soal tidak berfungsi), [BUG-13](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13) (Link Tantangan Teman gagal memuat soal), [BUG-20](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-20) (Filter search pencarian rumus tidak berfungsi), [BUG-04](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04) (Bahasa campuran ID/EN), [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) (*Back stack* melompat ke Beranda — terkonfirmasi live saat observasi MCP) |
| **Status Dokumen** | In Progress |

---

## 2.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Positive Cases (22 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-01` | `RISK-EX-04` | `High (16)` | Learning Center | Filter kategori ujian & pencarian materi UTBK-SNBT berfungsi akurat *(regresi BUG-02)* | Positive | High | hlm. 22–25 | `Pass` | `2026-12-28` | QA Manual | `BUG-02` |
| `TC-EXC-02` | `RISK-EX-04` | `Critical (20)` | Learning Center | Penyelesaian Drill per topik & sinkronisasi mastery ke Learning Path *(regresi BUG-08)* | Positive | High | hlm. 22–23 | `Pass` | `2026-12-28` | QA Manual | `BUG-08` |
| `TC-EXC-03` | `RISK-EX-02` | `Critical (20)` | Mini Tryout | Pengerjaan paket harian Mini Tryout end-to-end dengan Confidence Check hingga Result & Rekomendasi | Positive | High | hlm. 25–27, 32 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-04` | `RISK-EX-04` | `High (16)` | Mini Tryout / Tools | Simpan soal via Oyen Bookmark & keterhubungan dengan daftar Bookmark / Oyen Journal *(regresi BUG-09)* | Positive | High | hlm. 23, 26–27, 69 | `Pass` | `2026-12-28` | QA Manual | `BUG-09` |
| `TC-EXC-05` | `RISK-EX-02` | `High (16)` | Mini Tryout | Retry paket Mini Tryout selesai menggunakan soal yang sama & riwayat attempt tersimpan terpisah | Positive | Medium | hlm. 25, 32 | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-EXC-06` | `RISK-EX-03` | `Critical (25)` | Full Tryout | Alur lengkap Full Tryout multi-subtes (Catalog → Prep → Exam → Final Result + `100 XP`) | Positive | High | hlm. 36–41, 111 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-07` | `RISK-EX-06` | `High (16)` | TO Akbar | Pendaftaran TO Akbar valid dengan upload bukti syarat lengkap & countdown jadwal | Positive | High | hlm. 24, 35–36 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-08` | `RISK-EX-05` | `High (16)` | Clash | Pertandingan Clash `Challenge Friend` via tautan berbagi hingga tampilan Match Result *(regresi BUG-13)* | Positive | High | hlm. 47–49 | `Pass` | `2026-12-28` | QA Manual | `BUG-13` |
| `TC-EXC-09` | `RISK-EX-04` | `High (16)` | PawPlay | Pengerjaan mode `Chill` (`5 soal` Free, `Mix`) hingga Session Summary, Mistake Review, & urutan rekomendasi | Positive | High | hlm. 50–53, 59–63 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-10` | `RISK-EX-05` | `Medium (10)` | PawPlay | Pemicu **Comeback Reward** setelah pengguna memperbaiki kesalahan pada kompetensi terkait | Positive | Medium | hlm. 61–62 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-31` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Akses & pemutaran **Video Pembelajaran Eksklusif** tanpa paywall pada akun Premium | Positive | High | hlm. 23–24 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-32` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Pengerjaan **Latihan Tingkat Lanjut (`Medium` & `Hard`)** & tampilan **Pembahasan Mendalam** | Positive | High | hlm. 11, 23–24 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-33` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Penggunaan **AI Pembahasan Soal (Oyen AI)** pada layar pembahasan tanpa batas kuota Free | Positive | High | hlm. 23–24 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-34` | `RISK-EX-04` | `Medium (9)` | Learning Center *(Tools)* | Filter kesulitan & status penguasaan serta akses **Catatan Materi**, **Formula Pocket**, dan **Flash Cards** | Positive | Medium | hlm. 23 | `Partial` | `2027-01-01` | QA Live (MCP) | - |
| `TC-EXC-35` | `RISK-EX-01` | `High (16)` | Mini Tryout *(Premium)* | Fitur **Kerjakan Soal Sejenis** (generate langsung dari halaman Pembahasan Mini Tryout) | Positive | High | hlm. 27 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-36` | `RISK-EX-02` | `High (16)` | Deep Analysis *(Premium)* | Tampilan lengkap **Advance Deep Analysis — Mistake Pattern** (5 kategori kesalahan & aksi tindak lanjut) | Positive | High | hlm. 27–29 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-37` | `RISK-EX-02` | `High (16)` | Deep Analysis *(Premium)* | Tampilan lengkap **Advance Deep Analysis — Time Trap Alert & Accuracy vs Speed** per subtes | Positive | High | hlm. 29–31 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-38` | `RISK-EX-04` | `Medium (10)` | Recommendation *(Premium)* | Navigasi **Rekomendasi Pasca Tryout Premium** ke 3 topik terlemah di Learning Center & Jurnal Soal | Positive | Medium | hlm. 32, 46 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-39` | `RISK-EX-01` | `High (16)` | Full Tryout *(Premium)* | Akses katalog paket **Full Tryout Premium Oyen** & **Soal Asli SNBT** serta riwayat di **Tryout History** | Positive | High | hlm. 32, 36 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-40` | `RISK-EX-05` | `High (16)` | Clash | Pertandingan Clash mode **`Random Match`** & **`Public Challenge`** hingga Match Result & Battle Achievement | Positive | High | hlm. 47–50 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-41` | `RISK-EX-01` | `High (16)` | PawPlay *(Premium)* | Pengerjaan mode **`Chill` > 5 soal** (`10`/`20`/`50`) & difficulty **`Easy`/`Medium`/`Hard`** tanpa batas kuota `3x` | Positive | High | hlm. 53, 59 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-42` | `RISK-EX-01` | `High (16)` | PawPlay *(Premium)* | Pengerjaan mode **`Blitz`** (berwaktu) & **`Endless`** (streak) hingga Session Summary, Insight & Achievement | Positive | High | hlm. 53, 56, 61–62 | `Not Executed` | `-` | `-` | - |

### B. Negative Cases (16 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-11` | `RISK-EX-04` | `Medium (9)` | Learning Center | Pencarian materi dengan kata kunci tidak ada, spasi kosong, atau karakter spesial *(regresi BUG-02)* | Negative | Medium | hlm. 23 | `Pass` | `2026-12-29` | QA Live (MCP) | `BUG-02` |
| `TC-EXC-12` | `RISK-EX-02` | `Critical (20)` | Mini Tryout | Penolakan pindah ke soal berikutnya setelah menjawab tanpa memilih Confidence Check | Negative | High | hlm. 26 | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-EXC-13` | `RISK-EX-01` | `Critical (25)` | Tryout & Learning | Penolakan akses fitur Premium (Advance Deep Analysis, Soal Sejenis, Video/Latihan Lanjut) oleh akun Free | Negative | High | hlm. 24, 27, 32–36 | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-EXC-14` | `RISK-EX-06` | `High (16)` | TO Akbar | Penolakan pendaftaran TO Akbar tanpa upload bukti syarat atau format/ukuran file tidak valid | Negative | High | hlm. 35–36 | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-EXC-15` | `RISK-EX-03` | `Critical (25)` | Full Tryout | Penolakan ubah jawaban setelah sesi/subtes terkunci (simulasi ketat) & pencegahan reset timer | Negative | High | hlm. 41 | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-EXC-16` | `RISK-EX-06` | `High (16)` | Clash | Penanganan tautan `Challenge Friend` kedaluwarsa, rusak (*malformed*), atau room penuh *(regresi BUG-13)* | Negative | High | hlm. 47 | `Fail` | `2026-12-28` | QA Manual | `BUG-13` |
| `TC-EXC-17` | `RISK-EX-01` | `Critical (25)` | PawPlay | Penolakan akses difficulty `Easy`/`Medium`/`Hard` & jumlah soal `> 5` mode `Chill` untuk akun Free | Negative | High | hlm. 53, 59 | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-EXC-18` | `RISK-EX-06` | `Critical (20)` | Full TO & Clash | Penolakan memulai ujian/match saat perangkat *offline* pada Exam Preparation / Matchmaking | Negative | High | hlm. 39, 47 | `Fail` | `2026-12-28` | QA Manual | `DEF-EX-01` |
| `TC-EXC-43` | `RISK-EX-06` | `Medium (9)` | Learning Center / Exercise | Penolakan/handling akses kategori ujian berstatus **`Segera`** (`Ujian Mandiri`, `Kedinasan`, `TKA`) | Negative | Medium | hlm. 22, 24–25 | `Pass` | `2027-01-01` | QA Live (MCP) | - |
| `TC-EXC-44` | `RISK-EX-04` | `Medium (9)` | Learning Center *(Tools)* | Penolakan simpan **Catatan Materi** kosong & pencarian tidak valid pada **Formula Pocket** *(regresi BUG-20)* | Negative | Medium | hlm. 23 | `Not Executed` | `-` | `-` | `BUG-20` |
| `TC-EXC-45` | `RISK-EX-06` | `Medium (10)` | Learning Center *(AI)* | Penolakan input kosong/ekstrem & penanganan gagal jaringan pada **AI Pembahasan Soal** Premium | Negative | Medium | hlm. 23–24 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-46` | `RISK-EX-02` | `High (16)` | Mini Tryout | Penolakan pemilihan/penggantian paket soal **Daily Mini Tryout** secara manual oleh pengguna | Negative | High | hlm. 25 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-47` | `RISK-EX-03` | `High (16)` | Mini & Full TO | Peringatan/konfirmasi ketat saat menekan **Submit** sementara masih terdapat soal berstatus belum dijawab | Negative | High | hlm. 26, 39, 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-48` | `RISK-EX-03` | `High (16)` | Full Tryout | Penolakan melompati urutan subtes secara acak sebelum subtes sebelumnya diselesaikan/di-submit | Negative | High | hlm. 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-49` | `RISK-EX-06` | `Medium (10)` | Clash | Pembatalan matchmaking (*Cancel*) & penanganan *timeout* saat lawan tidak ditemukan pada `Random`/`Public` | Negative | Medium | hlm. 47 | `Partial` | `2027-01-01` | QA Live (MCP) | - |
| `TC-EXC-50` | `RISK-EX-06` | `Medium (10)` | PawPlay | Penolakan mulai sesi tanpa memilih subtes/kompetensi & konfirmasi keluar di tengah sesi PawPlay | Negative | Medium | hlm. 59, 61 | `Fail` | `2027-01-01` | QA Live (MCP) | - |

### C. Boundary Cases (6 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-19` | `RISK-EX-01` | `Critical (25)` | PawPlay | Batas kuota Free difficulty `Mix`: sesi ke-`3` diizinkan vs sesi ke-`4` terkunci paywall | Boundary | High | hlm. 59 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-20` | `RISK-EX-01` | `High (16)` | PawPlay & Drill | Batas jumlah soal Free mode `Chill` (`5` vs `6` soal) & konsistensi label jumlah soal Drill (`50` vs `10`) *(regresi BUG-08)* | Boundary | High | hlm. 22, 53 | `Not Executed` | `-` | `-` | `BUG-08` |
| `TC-EXC-21` | `RISK-EX-03` | `High (16)` | TO Akbar | Batas waktu pendaftaran TO Akbar tepat di **H-1 (23:55)** vs lewat H-1, serta pengumuman ranking **H+1** | Boundary | High | hlm. 35–36 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-22` | `RISK-EX-03` | `Critical (25)` | Mini & Full TO | Timer mencapai tepat `00:00` (*auto-submit*) & pelabelan soal belum selesai (*Unfinished Question*) | Boundary | High | hlm. 30, 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-23` | `RISK-EX-02` | `Medium (10)` | Mini Tryout | Submit dengan `0` jawaban (semua Skip kosong tanpa Confidence Check) vs `100%` jawaban benar | Boundary | Medium | hlm. 26–27 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-24` | `RISK-EX-06` | `High (16)` | PawPlay | Batas akhir timer mode `Blitz` (`00:00`) & batas salah pertama pada mode `Endless` (`streak = 0` vs `>= 1`) | Boundary | Medium | hlm. 53, 56, 61 | `Not Executed` | `-` | `-` | - |

### D. Edge Cases (6 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-25` | `RISK-EX-03` | `Critical (25)` | Full Tryout | Jeda (*pause*) di tengah Full Tryout lalu lanjut (*resume*) memicu dialog konfirmasi & pengurangan skor | Edge Case | High | hlm. 41–42 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-26` | `RISK-EX-06` | `Critical (20)` | Mini & Full TO | Koneksi terputus / aplikasi *force close* di tengah ujian — verifikasi *auto-save* & mekanisme *resume* | Edge Case | High | hlm. 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-27` | `RISK-EX-05` | `Critical (20)` | Clash | Lawan *disconnect* di tengah battle, pemain kalah (`Defeat`) tetap dapat *completion reward*, & isolasi Battle Points | Edge Case | High | hlm. 49–50 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-28` | `RISK-EX-02` | `High (16)` | Deep Analysis | Validasi aturan sistem *Advance Deep Analysis* (cepat tapi tidak akurat tidak dinilai positif; *Mistake Pattern* tidak asal) | Edge Case | Medium | hlm. 29, 31 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-29` | `RISK-EX-05` | `High (16)` | PawPlay | Anti-eksploitasi *Comeback Reward* — mengulang soal tanpa peningkatan akurasi tidak memicu reward | Edge Case | Medium | hlm. 62 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-30` | `RISK-EX-06` | `High (16)` | Global Exercise | Navigasi *Back Stack* dari seluruh sub-fitur Exercise & konsistensi bahasa UI ID/EN *(regresi BUG-04, BUG-24)* | Edge Case | Medium | hlm. 3–4 | `Not Executed` | `-` | `-` | `BUG-04`/`BUG-24` |

### E. User Critical Journey (UCJ) Tambahan — Exercise (8 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Pendekatan | Acceptance Criteria (Ringkas) | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-51` | `RISK-EX-04` | `Critical (20)` | Learning Center | *End-to-End Study Loop* (Subtes UTBK-SNBT → Drill → Catatan/Bookmark → Pembaruan Indikator Mastery & Sync Learning Path) | **UCJ** | Indikator `x/12 materi` & `% mastery` bertambah akurat ≤5 dtk pasca Drill; Catatan/Bookmark persisten setelah restart; gagal jaringan menampilkan retry tanpa hilang progres. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-52` | `RISK-EX-02` | `Critical (20)` | Mini Tryout | *Daily Retention Journey* Akun Free (`10 Soal / 15 Menit / 7 Subtes` + Ubah Jawaban & Confidence Check → Refleksi Streak/XP di Exercise Hub) | **UCJ** | Seluruh 10 soal selesai tanpa paywall; ubah jawaban memaksa re-konfirmasi Confidence Check; hasil & peningkatan streak/XP tampil konsisten di header `Latihan`; timeout submit menampilkan retry aman. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-53` | `RISK-EX-01` | `Critical (25)` | Full Tryout & TO Akbar | Pemisahan Hak Akses & Filter Katalog `TO Akbar GRATIS` (`Daftar Gratis`) vs `Paket Tryout PRO` (`[Lock]`) pada Akun Free | **UCJ** | Akun Free sukses daftar TO Akbar & muncul di tab `Tersedia`/`Riwayat`, namun seluruh `Paket Tryout PRO` tetap terkunci (`[Lock]`); error API katalog menampilkan state retry tanpa crash. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-54` | `RISK-EX-03` | `Critical (25)` | Full Tryout & TO Akbar | Pemulihan Sesi Multi-Subtes Full Tryout (`160 Soal / 195 Menit`) Pasca Interupsi OS Real Device (Panggilan Masuk / App Switch) | **UCJ** | Kembali ke aplikasi memulihkan subtes, nomor soal, jawaban tersimpan, dan sisa timer akurat (selisih ≤3 dtk vs server); jika koneksi putus saat resume, tampil dialog reconnect tanpa reset sesi. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-55` | `RISK-EX-05` | `High (16)` | Clash | *End-to-End* `Ruang Publik` (`Grup` hingga 10 Orang) hingga Pembaruan Statistik Arena (`Menang`/`Kalah`, `Win Streak`, `BP`) | **UCJ** | Match grup berjalan sinkron hingga papan peringkat akhir; statistik `Menang`/`Kalah`, badge `BP`, dan kredit (`+50 XP & +25 BP` / `+10 XP`) terupdate akurat; disconnect 1 peserta tidak membatalkan match. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-56` | `RISK-EX-05` | `High (16)` | Clash | Aktivasi Bonus `Win Streak` BP (`Lawan Acak / Cepat` ≥2x Menang Beruntun) lalu Reset Streak saat Kalah | **UCJ** | Menang beruntun ≥2x meningkatkan `Win Streak` & mengkreditkan bonus BP terukur; kalah 1x mereset `Win Streak` ke `0` tanpa mengurangi saldo BP kumulatif dan tetap memberi `+10 XP`. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-57` | `RISK-EX-04` | `High (16)` | PawPlay | *Cross-Mode Progression* Akun Premium (`Chill → Blitz → Endless`) dengan Isolasi Riwayat Mode & Sinkronisasi Mastery | **UCJ** | Ketiga mode dapat dijalankan berurutan tanpa paywall; ringkasan & achievement tersimpan terpisah per mode; mastery kompetensi tersinkron ke Learning Center/Learning Path tanpa error state. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-58` | `RISK-EX-06` | `High (16)` | Global Exercise | Kontainmen Navigasi 5 Sub-Fitur (`<-` In-App & Hardware `Back`) & Isolasi State Dropdown Ujian (`UTBK SNBT v` vs `Segera`) | **UCJ** | Tombol `<-` in-app dan hardware `Back` dari 5 sub-fitur selalu kembali ke hub `Latihan` (tidak melompat ke Home / regresi `BUG-24`); dropdown `Segera` tidak merusak state daftar `UTBK SNBT`. | `Not Executed` | `-` | `-` | `BUG-24` |

### F. Risk-Based Testing (RBT) Tambahan — Exercise (17 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Pendekatan | Acceptance Criteria (Ringkas) | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-59` | `RISK-EX-01` | `Critical (25)` | Full Tryout & TO Akbar | Proteksi Bypass Entitlement & *Mid-Session Downgrade* (Premium Expired → Free) pada `Paket Tryout PRO` | **RBT** | Permintaan mulai ujian PRO pasca-expired / via deep link / token cache ditolak server (`403`), menampilkan paywall bersih tanpa crash atau kebocoran soal PRO. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-60` | `RISK-EX-01` | `Critical (25)` | PawPlay | Penegakan *Server-Side* Kuota Free (`3x Mix`) & Lock `Blitz`/`Endless` terhadap *Clear Cache*, *Restart*, & Multi-Device | **RBT** | Kuota sesi ke-4 (`Mix`) dan mode `Blitz`/`Endless` tetap terkunci pasca restart/clear cache/login device kedua; respons timeout (>10 dtk) gagal aman (*fail-closed*, tidak membuka lock). | `Not Executed` | `-` | `-` | - |
| `TC-EXC-61` | `RISK-EX-01` | `Critical (20)` | Learning Center | Konsistensi Gating saat Downgrade Premium di Tengah Sesi Learning Center (`Video`, `Oyen AI`, `Drill Medium/Hard`) | **RBT** | Akses fitur Premium berikutnya diblokir paywall seketika tanpa crash; progres mastery, `Catatan`, dan `Bookmark` yang sudah dibuat tetap tersimpan utuh. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-62` | `RISK-EX-02` | `Critical (20)` | Mini Tryout | Integritas State Confidence Check saat Pengubahan Jawaban (`A → B`) & *Rapid Double-Tap* Navigasi Soal | **RBT** | Mengubah opsi jawaban mereset/mewajibkan konfirmasi ulang Confidence Check; *rapid double-tap* `Selanjutnya` hanya memindahkan tepat 1 soal tanpa melompati validasi. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-63` | `RISK-EX-02` | `High (16)` | Mini Tryout | Akurasi Kalibrasi Confidence Check vs Skor & Bebas *Stale Cache* pada Attempt Retry Beruntun | **RBT** | Attempt #2 menampilkan akurasi & kalibrasi keyakinan terbaru (bukan cache attempt #1); riwayat attempt #1 & #2 tersimpan terpisah dan konsisten setelah force-close. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-64` | `RISK-EX-03` | `Critical (25)` | Full Tryout & TO Akbar | Akumulasi Penalti Skor & Anti-Double Penalty pada Siklus *Pause/Resume* Berulang di Full Tryout | **RBT** | Penalti diterapkan konsisten sesuai aturan PRD per pause volunter, tanpa duplikasi penalti pada 1 siklus pause atau saat reconnect; detail penalti terlihat jelas di hasil akhir. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-65` | `RISK-EX-03` | `Critical (25)` | Full Tryout & TO Akbar | Ketahanan Timer *Server-Authoritative* Full Tryout terhadap Manipulasi Jam Perangkat & *Airplane Mode* saat Pause | **RBT** | Memundurkan jam OS atau mengaktifkan Airplane Mode tidak menambah durasi `195 menit`; saat online kembali, sisa waktu tersinkron ke server & *auto-submit* jika waktu habis. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-66` | `RISK-EX-03` | `Critical (20)` | Full Tryout & TO Akbar | Keadilan Penalti: Interupsi Involunter (OS Kill / Panggilan Masuk / Crash) vs *Pause* Volunter di Full Tryout | **RBT** | Interupsi involunter yang di-resume dalam jendela toleransi menyimpan 100% jawaban terisi tanpa memicu penalti *pause* ganda/tidak sah; kegagalan sync menampilkan opsi retry eksplisit. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-67` | `RISK-EX-04` | `Critical (20)` | Learning Center | Anti-*Race Condition* Sinkronisasi Mastery ke Learning Path dari Multi-Sumber Exercise (Drill + Mini TO + PawPlay) | **RBT** | Penyelesaian paralel/berdekatan pada subtes sama menghasilkan agregasi mastery deterministik (tidak turun/hilang karena *overwrite*); nilai mastery di Learning Center & API sinkron 100%. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-68` | `RISK-EX-04` | `High (16)` | Learning Center | Antrean *Offline* & Sinkronisasi Idempoten untuk Progres Drill, `Catatan`, dan `Bookmark` saat Koneksi Pulih | **RBT** | Aksi saat koneksi drop tersimpan aman lokal/menampilkan status tertunda; saat jaringan pulih, sinkronisasi otomatis/retry berjalan 1x (tanpa duplikasi catatan/bookmark/XP). | `Not Executed` | `-` | `-` | - |
| `TC-EXC-69` | `RISK-EX-05` | `Critical (25)` | Clash | Isolasi Ketat Ledger **Learning XP** vs **Battle Points (BP)** pada Semua Hasil Clash (`Menang`, `Kalah`, `Seri`) & Fitur Non-Clash | **RBT** | Menang Clash mengkreditkan tepat `+50 XP` ke Learning XP & `+25 BP` (+bonus streak) ke saldo `BP`; Kalah hanya `+10 XP` & `+0 BP`; Drill/TO/PawPlay tidak pernah mengubah saldo `BP`. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-70` | `RISK-EX-05` | `Critical (20)` | Clash | Anti-Farming & Anti-Collusion pada `Lawan Teman` (*Rematch* Berulang & *Instant Forfeit* < 5 Detik) | **RBT** | *Instant forfeit* atau *rematch* berulang melampaui ambang batas tidak memicu kredit penuh `+50 XP / +25 BP` atau bonus `Win Streak`; notifikasi kebijakan tampil jelas tanpa error. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-71` | `RISK-EX-06` | `Critical (20)` | Clash | Ketahanan *Network Handoff* (Wi-Fi ↔ 4G/5G) & *Reconnect Timeout* (>10 Detik) di Tengah Pertandingan Clash | **RBT** | Perpindahan Wi-Fi ↔ seluler menyambung ulang ≤10 dtk tanpa kehilangan skor/soal; putus >10 dtk menutup sesi secara *graceful* (bukan *infinite spinner*) dengan status match yang konsisten. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-72` | `RISK-EX-06` | `Critical (20)` | Mini Tryout | Idempotensi *Submit* & Proteksi *Double-Credit* XP/Attempt saat Koneksi Terputus / *Timeout* (>10 Detik) | **RBT** | Retry *submit* pasca timeout hanya mencatat tepat 1 attempt Mini Tryout & 1x kredit XP/streak di backend; layar menampilkan feedback timeout jelas dalam ≤10 dtk tanpa crash. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-73` | `RISK-EX-06` | `High (16)` | Full Tryout & TO Akbar | Idempotensi Pendaftaran `TO Akbar` (`Daftar Gratis`) & Penanganan *Timeout*/Retry Upload Bukti Syarat | **RBT** | Timeout (>10 dtk) saat upload bukti menampilkan pesan error + tombol `Coba Lagi`/`Batal`; retry sukses menghasilkan tepat 1 registrasi aktif tanpa duplikasi peserta atau *stuck loading*. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-74` | `RISK-EX-06` | `High (16)` | PawPlay | Ketahanan Timer `Blitz` & `Endless` Streak terhadap *App Backgrounding*, Panggilan Masuk, & *Network Drop* | **RBT** | Kembali dari panggilan/background tidak menyebabkan timer `Blitz` membeku/negatif atau *streak* `Endless` tereset salah; jika *offline* saat akhir sesi, hasil di-retry aman pasca online. | `Not Executed` | `-` | `-` | - |
| `TC-EXC-75` | `RISK-EX-05` | `High (16)` | PawPlay | Idempotensi Kredit XP & *Comeback Reward* PawPlay serta Isolasi Total dari Saldo `Battle Points (BP)` | **RBT** | Retry submit hasil PawPlay pasca gangguan koneksi hanya mengkreditkan tepat 1x XP & 1x *Comeback Reward* (jika memenuhi syarat) dan saldo `BP` Clash tetap berubah `0`. | `Not Executed` | `-` | `-` | - |

---

## 2.2 Detail Test Case — Positive Cases

---

### TC-EXC-01 — Filter Kategori Ujian & Pencarian Materi UTBK-SNBT Berfungsi Akurat (`BUG-02`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-01` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Learning Center / Exercise — Exam Category Dropdown & Search Materi |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §2–§3, §5 (hlm. 22–23); Menu Exercise Dropdown (hlm. 24–25) |
| **Preconditions** | 1. Pengguna sudah login dan berada pada tab **Exercise**.<br>2. Koneksi internet aktif. |
| **Test Data** | Kategori: `UTBK SNBT`, `Ujian Mandiri`, `Kedinasan`, `TKA`. Kata kunci pencarian: `"Logika"`, `"Silogisme"`. |
| **Test Steps** | 1. Pada dropdown kategori ujian di halaman **Exercise**, ganti kategori dari `UTBK SNBT` ke `Kedinasan`, lalu kembali ke `UTBK SNBT`.<br>2. Ketuk kolom pencarian **"Cari materi UTBK-SNBT"**.<br>3. Ketik `"Logika"` melalui keyboard perangkat.<br>4. Hapus teks lalu ketik `"Silogisme"`. |
| **Expected Result** | 1. Daftar modul/konten Exercise langsung berubah menyesuaikan kategori yang dipilih.<br>2. Kolom pencarian menerima input ketikan secara responsif (teks tampil di field) dan memfilter daftar materi yang relevan secara akurat *(regresi [BUG-02](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02))*.<br>3. Menghapus kata kunci mengembalikan daftar materi lengkap sesuai kategori aktif. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_01.mp4](../evidence/exercise/tc_exc_01.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-02 — Penyelesaian Drill per Topik & Sinkronisasi Mastery ke Learning Path (`BUG-08`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-02` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Learning Center — Latihan per Topik (Drill) & Integrasi Learning Path |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §3–§6 (hlm. 22–23) |
| **Preconditions** | 1. Pengguna berada pada tab **Exercise → Learning Center**.<br>2. Topik uji (mis. `Aljabar` atau `PPU - Antonim`) berstatus belum dikuasai pada Learning Path. |
| **Test Data** | Topik: `Aljabar` (tercantum jumlah soal mis. `10 soal`), seluruh soal dijawab benar. |
| **Test Steps** | 1. Buka modul subtes dan pilih topik uji; catat jumlah soal yang tertera pada kartu/tombol **Drill topik ini**.<br>2. Ketuk **Drill topik ini** dan periksa indikator total soal di layar kuis.<br>3. Jawab seluruh soal hingga selesai dan tekan **Submit**.<br>4. Buka halaman **Home → Learning Path** pada lesson yang berkaitan dengan topik tersebut. |
| **Expected Result** | 1. Jumlah soal yang dimuat di layar kuis **sama persis** dengan jumlah yang diinformasikan pada tombol/label *(atau secara eksplisit mencantumkan informasi sesi per batch, regresi [BUG-08](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08))*.<br>2. Progres latihan tersimpan, *mastery* topik diperbarui, dan lesson terkait pada **Learning Path** ikut ter-update tanpa mengubah struktur jalur belajar. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_02.mp4](../evidence/exercise/tc_exc_02.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-03 — Pengerjaan Paket Harian Mini Tryout End-to-End dengan Confidence Check

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-03` |
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Mini Tryout — Daily Challenge, Confidence Check, Result & Recommendation |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §1–§4, §6, §8 (hlm. 25–27, 32) |
| **Preconditions** | 1. Pengguna belum mengerjakan paket harian **Mini Tryout** hari ini.<br>2. Berada di tab **Exercise → Mini Tryout**. |
| **Test Data** | Paket harian aktif (ditentukan sistem Oyen). Variasi pilihan Confidence Check: `Yakin`, `Ragu-ragu`, `Menebak`. |
| **Test Steps** | 1. Verifikasi katalog menampilkan judul paket, subtes, jumlah soal, estimasi waktu, tingkat kesulitan, status, tombol **Start**, dan tidak ada opsi user memilih soal sendiri.<br>2. Ketuk **Start** dan periksa elemen Exam Interface (nomor soal, timer, progress, navigator, bookmark, Confidence Check, Submit).<br>3. Pada setiap soal, pilih jawaban lalu pilih salah satu **Confidence Check** (`Yakin` / `Ragu-ragu` / `Menebak`), kemudian lanjut ke soal berikutnya.<br>4. Selesaikan semua soal dan tekan **Submit**.<br>5. Periksa halaman **Mini Tryout Result** dan bagian **Recommendation**. |
| **Expected Result** | 1. Setelah memilih Confidence Check, pengguna dapat berpindah ke soal berikutnya dan status soal tercatat pada navigator.<br>2. Halaman Result menampilkan: **Skor**, **Akurasi**, breakdown **Benar/Salah/Kosong**, **Waktu pengerjaan**, **Time per question**, **Analisis materi**, **Pembahasan teks**, dan **Rekomendasi latihan** (Review ke Journal, Perkuat 3 topik terlemah, Ulangi Mini TO, Continue Learning Journey).<br>3. Status paket harian di katalog berubah menjadi selesai. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_03.mp4](../evidence/exercise/tc_exc_03.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-04 — Fitur Oyen Bookmark Soal & Integrasi ke Daftar Bookmark / Oyen Journal (`BUG-09`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-04` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Oyen Bookmark — Study Tools & Journal Integration |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §5 (hlm. 23); Mini Tryout §5 Oyen Bookmark (hlm. 26–27); Jurnal Soal (hlm. 69) |
| **Preconditions** | 1. Pengguna sedang mengerjakan soal pada **Lesson/Drill** atau **Mini Tryout** di tab **Exercise**.<br>2. Daftar Bookmark saat ini kosong. |
| **Test Data** | Soal nomor `2` pada sesi latihan/Mini Tryout aktif. |
| **Test Steps** | 1. Ketuk ikon **Bookmark** di pojok kanan atas layar soal nomor `2`.<br>2. Amati perubahan status visual ikon/pesan konfirmasi (*toast*).<br>3. Keluar dari sesi lalu buka **Alat Belajar → Bookmark** serta **Insight → Jurnal Soal → Soal Ditandai**.<br>4. Dari daftar Bookmark, buka kembali soal tersebut, lihat **Pembahasan**, dan pilih **Kerjakan Ulang**. |
| **Expected Result** | 1. Ikon Bookmark langsung berubah state menjadi aktif dan muncul umpan balik visual bahwa soal tersimpan *(regresi [BUG-09](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-09))*.<br>2. Soal nomor `2` tampil di daftar **Bookmark** maupun filter **Soal Ditandai** pada **Oyen Journal**.<br>3. Pengguna dapat membuka kembali soal, membaca pembahasan, dan mengerjakan ulang soal dari daftar tersebut. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_04.mp4](../evidence/exercise/tc_exc_04.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-05 — Retry Paket Mini Tryout Selesai dengan Soal Sama & Riwayat Attempt Terpisah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-05` |
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Mini Tryout — Retry Mechanism & Attempt History |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | Mini Tryout §1 Aturan & §8 Recommendation (hlm. 25, 32) |
| **Preconditions** | 1. Pengguna telah menyelesaikan `1` attempt paket harian Mini Tryout (skor awal mis. `60%`). |
| **Test Data** | Paket Mini Tryout yang sama; Attempt #2 dijawab lebih baik (mis. `90%`). |
| **Test Steps** | 1. Buka paket Mini Tryout yang sudah berstatus selesai.<br>2. Ketuk tombol **Ulangi Mini Tryout**.<br>3. Verifikasi munculnya pop-up konfirmasi (`Ulangi` / `Batal`), lalu pilih **Ulangi**.<br>4. Cocokkan daftar soal dengan Attempt #1, lalu kerjakan hingga Submit.<br>5. Buka bagian **Riwayat Attempt** pada katalog Mini Tryout. |
| **Expected Result** | 1. Pop-up konfirmasi **Ulangi / Batal** tampil sebelum sesi retry dimulai.<br>2. Sesi retry memuat **paket soal yang sama** dengan Attempt #1.<br>3. Kedua percobaan (`Attempt #1` dan `Attempt #2`) tersimpan sebagai **riwayat terpisah** tanpa menimpa hasil sebelumnya. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_exc_05.jpeg](../evidence/exercise/tc_exc_05.jpeg) hanya menampilkan halaman **Hasil tryout** beserta CTA *"Ambil paket mini tryout lagi untuk latihan"*, **belum** memverifikasi eksekusi retry aktual (soal yang sama & pemisahan riwayat attempt #1 vs #2). Perlu eksekusi lanjutan untuk menutup ke `Pass`/`Fail`. |
| **Evidence** | [tc_exc_05.jpeg](../evidence/exercise/tc_exc_05.jpeg) |
| **Status** | `Partial` |

---

### TC-EXC-06 — Alur Lengkap Full Tryout Multi-Subtes hingga Final Result & Reward `100 XP`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-06` |
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Full Tryout — Multi-Subtes Simulation Flow & XP Reward |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Full Tryout §2, §4–§5, Aturan Tryout (hlm. 32–41); Gamification XP (hlm. 111) |
| **Preconditions** | 1. Pengguna memiliki akses valid ke satu paket **Full Tryout** (mis. kategori `UTBK SNBT`).<br>2. Catat total XP pengguna sebelum memulai (`XP_awal`). |
| **Test Data** | Paket Full Tryout multi-subtes (mis. Subtes 1: PU, Subtes 2: PPU, dst.). |
| **Test Steps** | 1. Pada **Screen 1 (Tryout Catalog)**, pilih paket Full Tryout dan cek metadata (nama paket, jenis simulasi, jumlah subtes, jumlah soal, durasi, tingkat kesulitan).<br>2. Pada **Screen 2 (Exam Preparation)**, verifikasi struktur subtes, durasi per subtes, aturan pengerjaan, dan status koneksi **Online**, lalu ketuk **Start**.<br>3. Kerjakan Subtes 1 pada **Screen 3 (Exam Interface)** hingga selesai, lalu ketuk **Submit Subtes** untuk lanjut berurutan ke Subtes 2 hingga subtes terakhir.<br>4. Setelah subtes terakhir selesai, amati **Screen 4 (Final Result)** dan cek total XP profil. |
| **Expected Result** | 1. Subtes berjalan berurutan sesuai paket dengan timer aktif yang tidak bisa di-reset.<br>2. **Final Result** menampilkan: skor keseluruhan, skor tiap subtes, akurasi, breakdown benar/salah/kosong, durasi, estimasi skor, dan pembahasan.<br>3. Attempt tersimpan sebagai `1` sesi pada Tryout History dan total XP bertambah **`+100 XP`** (`XP_awal + 100`). |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_06.mp4](../evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-07 — Pendaftaran TO Akbar Valid dengan Upload Bukti Syarat & Countdown Jadwal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-07` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Full Tryout — TO Akbar Registration & Verification Flow |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Menu Exercise Banner TO Akbar (hlm. 24); Full Tryout §3 TO Akbar (hlm. 35–36) |
| **Preconditions** | 1. Terdapat jadwal **TO Akbar SNBT** yang akan berlangsung `H-2` dari tanggal pengujian.<br>2. Pengguna sudah menyiapkan gambar bukti syarat (Follow IG & TikTok Oyen, Like & Share poster, Repost konten edukasi, Tag 3 teman, Join komunitas). |
| **Test Data** | File bukti valid: `bukti_to_akbar.jpg` (`< 2 MB`). |
| **Test Steps** | 1. Buka tab **Exercise** dan ketuk banner informasi **TO Akbar** di bagian atas halaman.<br>2. Periksa daftar persyaratan pendaftaran dan teks peringatan batas daftar maksimal **H-1**.<br>3. Unggah seluruh bukti persyaratan yang diminta (`bukti_to_akbar.jpg`).<br>4. Ketuk tombol **Daftar TO Akbar**.<br>5. Verifikasi status pendaftaran setelah submit (dan setelah admin memverifikasi dalam batas `24 jam`). |
| **Expected Result** | 1. Banner TO Akbar menampilkan timer *countdown* menuju pelaksanaan dan peringatan teks pendaftaran maksimal **H-1**.<br>2. Bukti berhasil diunggah dan status pendaftaran berubah menjadi **Menunggu Verifikasi (maks. 24 jam)**.<br>3. Setelah diverifikasi, status berubah menjadi **Terdaftar** dan pengguna dapat mengakses TO Akbar tepat saat jadwal dibuka. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_07.mp4](../evidence/exercise/tc_exc_07.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-08 — Pertandingan Clash `Challenge Friend` via Link Berbagi & Match Result (`BUG-13`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-08` |
| **Risk Mapping** | `RISK-EX-05` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Clash — Challenge Friend (Deep Link) & Match Result |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Clash §1–§5, §7 (hlm. 47–50) |
| **Preconditions** | 1. Tersedia 2 akun aktif pada 2 perangkat (`User A` sebagai penantang, `User B` sebagai penerima).<br>2. Kedua perangkat terhubung ke internet stabil. |
| **Test Data** | Kategori: `SNBT`, Subtes: `Penalaran Umum`, Match Type: `Challenge Friend`. |
| **Test Steps** | 1. Pada perangkat `User A`, buka **Exercise → Clash**, pilih kategori `SNBT`, subtes `Penalaran Umum`, dan jenis **Challenge Friend**, lalu salin/bagikan tautan tantangan.<br>2. Pada perangkat `User B`, ketuk tautan tantangan tersebut untuk membuka aplikasi **Oyen Tembus PTN**.<br>3. Setelah *matchmaking* terhubung dan *countdown* selesai, kedua pengguna menjawab seluruh soal hingga pertandingan berakhir.<br>4. Amati layar **Match Result** pada kedua perangkat. |
| **Expected Result** | 1. *Deep link* tantangan diproses dengan benar, `User B` langsung masuk ke room Clash yang sama dan paket soal dimuat secara penuh *(regresi [BUG-13](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13))*.<br>2. Layar **Match Result** menampilkan status (`Victory`/`Defeat`/`Draw`), avatar lawan, skor pengguna & lawan, jumlah benar, akurasi, *best streak*, durasi, XP, Battle Points, dan Achievement (mis. `First Battle` / `First Victory` jika memenuhi trigger). |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_08.mp4](../evidence/exercise/tc_exc_08.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-09 — Pengerjaan PawPlay Mode `Chill` Free (`5 Soal`, `Mix`) & Prioritas Rekomendasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-09` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | PawPlay — Mode Chill, Session Summary, Mistake Review & Recommendation |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | PawPlay §1–§6, §9 (hlm. 50–53, 59, 61–63) |
| **Preconditions** | 1. Akun **Free** dengan sisa kuota difficulty `Mix` masih tersedia (`< 3x`).<br>2. Berada di tab **Exercise → PawPlay**. |
| **Test Data** | Mode: `Chill`, Jumlah soal: `5`, Difficulty: `Mix`, Subtes: `Pengetahuan Kuantitatif`. Jawaban: `3 benar`, `2 salah`. |
| **Test Steps** | 1. Pilih mode **Chill**, jumlah `5 soal`, difficulty **Mix**, dan subtes `Pengetahuan Kuantitatif`, lalu mulai sesi.<br>2. Verifikasi tidak ada batas waktu hitung mundur yang memaksa selesai (waktu bebas).<br>3. Jawab 3 soal benar dan 2 soal salah hingga sesi selesai.<br>4. Amati halaman **Session Summary**, **Performance Insight**, **Mistake Review**, dan urutan tombol **Recommendation**. |
| **Expected Result** | 1. **Session Summary** menampilkan: total soal (`5`), benar (`3`), salah (`2`), kosong (`0`), akurasi (`60%`), XP, waktu latihan, dan *best streak*.<br>2. **Mistake Review** menampilkan 2 soal yang salah beserta opsi: buka pembahasan, kerjakan ulang, buka materi terkait, dan tambah ke bookmark.<br>3. Rekomendasi utama menempatkan **`Review Mistakes`** pada urutan prioritas pertama (diikuti `Practice Weak Topic` → `Continue Learning` → `Practice Again`). |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_09.mp4](../evidence/exercise/tc_exc_09.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-10 — Pemicu **Comeback Reward** Saat Pengguna Memperbaiki Kompetensi Lemah di PawPlay

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-10` |
| **Risk Mapping** | `RISK-EX-05` \| **Risk Level:** `Medium (10)` |
| **Modul / Fitur** | PawPlay — Comeback Reward & Comeback Achievement |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | PawPlay §5, §7, §8 Comeback Reward (hlm. 61–62) |
| **Preconditions** | 1. Pada sesi PawPlay sebelumnya, pengguna menjawab salah pada kompetensi `Persamaan Kuadrat` (akurasi `20%`). |
| **Test Data** | Kompetensi: `Persamaan Kuadrat`. Sesi perbaikan: akurasi meningkat menjadi `100%`. |
| **Test Steps** | 1. Dari halaman **Mistake Review** sesi sebelumnya, buka **Pembahasan** dan **Materi Terkait** untuk kompetensi `Persamaan Kuadrat`.<br>2. Setelah membaca materi, pilih **Kerjakan Kembali** pada kompetensi tersebut.<br>3. Jawab soal-soal pada sesi perbaikan dengan benar sehingga akurasi meningkat signifikan (`20% → 100%`).<br>4. Selesaikan sesi dan periksa notifikasi reward serta Performance Insight. |
| **Expected Result** | 1. Sistem mendeteksi peningkatan performa terukur pada kompetensi yang sebelumnya salah.<br>2. Muncul notifikasi **Comeback Reward** serta insight/achievement **Comeback** pada Session Summary. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_10.mp4](../evidence/exercise/tc_exc_10.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-31 — Akses & Pemutaran Video Pembelajaran Eksklusif Tanpa Paywall pada Akun Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-31` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Learning Center *(Premium)* — Video Pembelajaran Eksklusif |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §4 Struktur Modul, §5, §7 Premium Access (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di tab **Exercise → Learning Center** dengan koneksi internet stabil. |
| **Test Data** | Subtes: `Pengetahuan Kuantitatif` → topik yang memiliki **Video Pembelajaran Eksklusif** (atau bar **Alat Belajar → Video**). |
| **Test Steps** | 1. Buka salah satu modul/topik pada **Learning Center** dan ketuk tab/kartu **Video Pembelajaran**.<br>2. Pilih video materi berlabel Premium/eksklusif.<br>3. Putar video, uji kontrol pemutaran (*play/pause*, *seek/geser durasi*, *fullscreen*), lalu tonton hingga selesai.<br>4. Cek apakah progres menonton tercatat pada riwayat pembelajaran. |
| **Expected Result** | 1. Video terbuka penuh tanpa ikon gembok atau *paywall* upgrade.<br>2. Video dapat diputar dengan lancar (audio & visual sinkron), kontrol pemutar responsif.<br>3. Progres/riwayat tontonan tersimpan pada topik terkait di Learning Center. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_31.mp4](../evidence/exercise/tc_exc_31.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-32 — Pengerjaan Latihan Tingkat Lanjut (`Medium` & `Hard`) & Tampilan Pembahasan Mendalam

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-32` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Learning Center *(Premium)* — Latihan Tingkat Lanjut & Pembahasan Mendalam |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Path Practice (hlm. 11–12); Learning Center §4 & §7 Premium Access (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di detail topik pada **Exercise → Learning Center**. |
| **Test Data** | Tingkat kesulitan: `Medium` (`Sedang`) dan `Hard` (`Sulit`) pada subtes `Penalaran Umum` / `Pengetahuan Kuantitatif`. |
| **Test Steps** | 1. Pada topik yang dipilih, pilih latihan soal tingkat **`Medium` (`Sedang`)**, kerjakan hingga selesai dan buka pembahasannya.<br>2. Ulangi dengan memilih latihan tingkat **`Hard` (`Sulit`)**, kerjakan hingga selesai.<br>3. Buka layar **Pembahasan Mendalam** pada soal yang dijawab benar maupun salah. |
| **Expected Result** | 1. Level **`Medium`** dan **`Hard`** terbuka penuh tanpa paywall bagi akun Premium.<br>2. Umpan balik benar/salah tampil sesuai jawaban, dan **Pembahasan Mendalam** menyajikan penjelasan langkah demi langkah konsep serta alasan opsi benar/salah secara lengkap.<br>3. Progres dan *mastery* topik terbarui setelah sesi selesai. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_32.mp4](../evidence/exercise/tc_exc_32.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-33 — Penggunaan AI Pembahasan Soal (Oyen AI) pada Layar Pembahasan Tanpa Batas Kuota Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-33` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Learning Center / Tryout *(Premium)* — AI Pembahasan Soal (Oyen AI) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Learning Center §4 & §7 Premium Access — *"Oyen AI, AI pembahasan soal"* (hlm. 23–24) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada pada halaman pembahasan soal setelah mengerjakan latihan di Learning Center / Tryout. |
| **Test Data** | Pertanyaan lanjutan ke Oyen AI: `"Jelaskan langkah cepat untuk menyelesaikan soal ini dengan cara lain"`. |
| **Test Steps** | 1. Dari halaman pembahasan salah satu soal, ketuk tombol **Tanya Oyen / AI Pembahasan Soal**.<br>2. Pastikan konteks soal otomatis terlampir pada sesi chat AI.<br>3. Kirim pertanyaan lanjutan sesuai *Test Data*, lalu kirim minimal 2 pertanyaan *follow-up* berikutnya dalam percakapan yang sama maupun sesi baru. |
| **Expected Result** | 1. **AI Pembahasan Soal** terbuka langsung tanpa paywall maupun peringatan batas percakapan Free.<br>2. Oyen AI merespons relevan sesuai konteks soal yang sedang dibahas dengan penjelasan langkah yang jelas.<br>3. Pengguna Premium dapat melakukan tanya-jawab berulang secara lancar. |
| **Actual Result** | Lobby Clash dan opsi Random Match berhasil dibuka. Pencarian Random Match langsung menemukan lawan dan memasuki pertandingan, sehingga skenario cancel sebelum lawan ditemukan serta timeout Public Challenge belum berhasil diverifikasi pada sesi ini. |
| **Evidence** | [tc_exc_49_clash_lobby_opened.png](../evidence/exercise/tc_exc_49_clash_lobby_opened.png)<br>[tc_exc_49_random_match_queue.png](../evidence/exercise/tc_exc_49_random_match_queue.png)<br>[tc_exc_49_back_from_match.png](../evidence/exercise/tc_exc_49_back_from_match.png) |
| **Status** | `Partial` |

---

### TC-EXC-34 — Filter Kesulitan & Status Penguasaan serta Akses Catatan Materi, Formula Pocket & Flash Cards

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-34` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `Medium (9)` |
| **Modul / Fitur** | Learning Center — Filter Materi & Study Tools (Catatan, Formula Pocket, Flash Cards) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | Learning Center §5 Functional Requirements (hlm. 23) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Learning Center**. |
| **Test Data** | Filter kesulitan: `Mudah`, `Sedang`, `Sulit`; Filter status: `Belum mulai`; Catatan uji: `"Rumus cepat barisan aritmatika Un = a + (n-1)b"`. |
| **Test Steps** | 1. Terapkan filter tingkat kesulitan (`Mudah` → `Sedang` → `Sulit`) dan filter status penguasaan (`Belum mulai`), lalu amati daftar topik yang tampil.<br>2. Buka **Alat Belajar → Catatan Materi**, buat catatan baru berisi teks *Test Data*, simpan, lalu tutup dan buka kembali halaman Catatan.<br>3. Buka **Formula Pocket** dan **Flash Cards** (*Kartu Ilmu*), lalu buka salah satu kartu rumus/materi dan uji flip/navigasi antar kartu. |
| **Expected Result** | 1. Daftar topik tersaring akurat mengikuti kombinasi filter kesulitan dan status penguasaan.<br>2. Catatan baru berhasil tersimpan permanen dan muncul kembali saat dibuka ulang.<br>3. **Formula Pocket** dan **Flash Cards** memuat konten rumus/konsep secara utuh dan dapat dinavigasi tanpa error. |
| **Actual Result** | Tampilan filter Tingkat dan Status telah terbuka pada halaman Latihan; seluruh kombinasi filter, Catatan Materi, Formula Pocket, dan Flash Cards belum dieksekusi end-to-end. |
| **Evidence** | [tc_exc_34_difficulty_filter.png](../evidence/exercise/tc_exc_34_difficulty_filter.png) |
| **Status** | `Partial` |

---

### TC-EXC-35 — Fitur Kerjakan Soal Sejenis (Generate Langsung dari Pembahasan Mini Tryout)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-35` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Mini Tryout *(Premium)* — Generate / Kerjakan Soal Sejenis dari Pembahasan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Mini Tryout §6 Result — *"kerjakan soal sejenis (Premium) >> generate langsung dari pembahasan"* (hlm. 27) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Pengguna baru saja menyelesaikan `1` sesi **Mini Tryout** dan berada pada layar **Pembahasan** salah satu soal (mis. soal yang dijawab salah). |
| **Test Data** | Soal referensi pada subtes `Pengetahuan Kuantitatif` / `Penalaran Umum` kompetensi tertentu. |
| **Test Steps** | 1. Pada layar **Pembahasan** soal di hasil Mini Tryout, ketuk tombol **Kerjakan Soal Sejenis**.<br>2. Tunggu sistem memuat/men-generate soal sejenis.<br>3. Bandingkan kompetensi dan tipe soal baru terhadap soal referensi.<br>4. Jawab soal sejenis tersebut hingga selesai dan lihat pembahasannya. |
| **Expected Result** | 1. Fitur **Kerjakan Soal Sejenis** langsung terbuka tanpa paywall bagi akun Premium.<br>2. Sistem berhasil menampilkan soal latihan baru dengan **kompetensi/topik yang sama** namun bukan sekadar layar kosong atau error.<br>3. Jawaban pengguna dapat disubmit, dinilai benar/salah, dan menampilkan pembahasan. |
| **Actual Result** | Setup PawPlay Chill dengan 5 soal dan subtes PK berhasil dimulai. Setelah menjawab soal 1 dan membuka soal 2, tombol kembali/close tidak menampilkan dialog konfirmasi; aplikasi kembali langsung ke layar setup PawPlay sehingga perilaku keluar tidak sesuai ekspektasi TC. |
| **Evidence** | [tc_exc_50_pawplay_setup_validated.png](../evidence/exercise/tc_exc_50_pawplay_setup_validated.png)<br>[tc_exc_50_pawplay_session_started.png](../evidence/exercise/tc_exc_50_pawplay_session_started.png)<br>[tc_exc_50_answer1_selected.png](../evidence/exercise/tc_exc_50_answer1_selected.png)<br>[tc_exc_50_pawplay_question2.png](../evidence/exercise/tc_exc_50_pawplay_question2.png)<br>[tc_exc_50_no_exit_confirmation.png](../evidence/exercise/tc_exc_50_no_exit_confirmation.png) |
| **Status** | `Fail` |

---

### TC-EXC-36 — Tampilan Lengkap Advance Deep Analysis — Mistake Pattern pada Akun Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-36` |
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `Medium (10)` |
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
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-05` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `Medium (9)` |
| **Modul / Fitur** | Learning Center — Search Input Validation |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §5 Pencarian Materi (hlm. 23) |
| **Preconditions** | 1. Pengguna berada di tab **Exercise** dan kolom pencarian berfungsi menerima input. |
| **Test Data** | Input 1: `"xyz123materitidakada"`; Input 2: `"     "` (hanya spasi); Input 3: `"<script>alert(1)</script> @#$%^&*"`. |
| **Test Steps** | 1. Ketik Input 1 pada kolom pencarian materi.<br>2. Hapus dan ketik Input 2 (hanya spasi).<br>3. Hapus dan ketik Input 3 (karakter spesial/script tag). |
| **Expected Result** | 1. Input 1 menampilkan *empty state* yang informatif (mis. `"Materi tidak ditemukan"`), bukan layar kosong/error *(terkait [BUG-02](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02))*.<br>2. Input 2 di-trim sehingga tidak merusak tampilan daftar atau memicu query error.<br>3. Input 3 disanitasi dengan aman; aplikasi tidak *crash*, tidak mengeksekusi script, dan menampilkan *empty state*. |
| **Actual Result** | Pencarian materi dengan kata kunci tidak ditemukan, spasi kosong, maupun karakter spesial ditangani dengan benar sesuai ekspektasi tanpa error/crash (terdokumentasi pada video evidence yang sama dengan `TC-EXC-01`). |
| **Evidence** | [tc_exc_01.mp4](../evidence/exercise/tc_exc_01.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-12 — Penolakan Pindah ke Soal Berikutnya Setelah Menjawab Tanpa Memilih Confidence Check

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-12` |
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Mini Tryout — Mandatory Confidence Check Enforcement |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Mini Tryout §4 Confidence Check (hlm. 26) |
| **Preconditions** | 1. Pengguna sedang berada di soal nomor `1` pada sesi **Mini Tryout** aktif. |
| **Test Data** | Pilihan jawaban: `A` (dipilih), Confidence Check: *tidak dipilih*. |
| **Test Steps** | 1. Pilih opsi jawaban `A` pada soal nomor `1`.<br>2. Jangan memilih opsi Confidence Check (`Yakin` / `Ragu-ragu` / `Menebak`).<br>3. Ketuk tombol **Soal Berikutnya / Next** dan coba ketuk nomor `2` pada **Question Navigator**. |
| **Expected Result** | 1. Sistem **memblokir** perpindahan ke soal berikutnya selama jawaban terisi namun Confidence Check belum dipilih.<br>2. Muncul pesan/highlight peringatan agar pengguna memilih tingkat keyakinan terlebih dahulu (kecuali jika jawaban dikosongkan dan pengguna memilih tombol **Skip**). |
| **Actual Result** | Sistem menolak perpindahan ke soal berikutnya sebelum pengguna memilih Confidence Check sesuai ekspektasi pengujian (terdokumentasi pada video evidence yang sama dengan `TC-EXC-06`). |
| **Evidence** | [tc_exc_06.mp4](../evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-13 — Penolakan Akses Fitur Premium Exercise oleh Pengguna Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-13` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Exercise — Premium Access Control (Learning Center, Mini TO, Full TO) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Learning Center §7 (hlm. 24); Mini Tryout §6–§8 (hlm. 27, 32); Full Tryout §2, §4 (hlm. 32–36) |
| **Preconditions** | 1. Pengguna login dengan akun **Free** (tanpa langganan/trial Premium aktif) dan telah menyelesaikan `1` Mini Tryout. |
| **Test Data** | Akun Free: `qa.free@oyen.test`. |
| **Test Steps** | 1. Pada **Learning Center**, ketuk **Video Pembelajaran Eksklusif**, **Latihan Tingkat Lanjut**, dan **AI Pembahasan Soal**.<br>2. Pada halaman hasil **Mini Tryout**, ketuk **Advance Deep Analysis** dan tombol **Kerjakan Soal Sejenis** pada pembahasan.<br>3. Pada katalog **Full Tryout**, ketuk paket berlabel **Premium Oyen**. |
| **Expected Result** | 1. Seluruh fitur Premium tersebut berstatus terkunci (ikon gembok/badge Premium) dan **tidak dapat diakses**.<br>2. Setiap ketukan memunculkan *paywall* / prompt ajakan upgrade ke **Oyen Premium** tanpa membocorkan konten Premium di belakang layar. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_exc_13.jpeg](../evidence/exercise/tc_exc_13.jpeg) hanya membuktikan penguncian opsi jumlah soal berbayar pada **PawPlay (Mode Chill)** *(cakupan PawPlay sendiri sudah terverifikasi `Pass` secara khusus di `TC-EXC-17`)*, sedangkan paywall pada 3 sub-modul inti TC ini (**Learning Center**, **Mini Tryout**, dan **Full Tryout**) **belum memiliki bukti pengujian**. Wajib rekam bukti terpisah untuk Learning Center, Mini Tryout, & Full Tryout. |
| **Evidence** | [tc_exc_13.jpeg](../evidence/exercise/tc_exc_13.jpeg) |
| **Status** | `Partial` |

---

### TC-EXC-14 — Penolakan Pendaftaran TO Akbar Tanpa Bukti Syarat atau File Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-14` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Full Tryout — TO Akbar Upload Validation |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout §3 TO Akbar (hlm. 35–36) |
| **Preconditions** | 1. Pengguna berada pada formulir pendaftaran **TO Akbar** (masih dalam periode sebelum H-1). |
| **Test Data** | Kasus A: Tidak mengunggah file bukti apapun.<br>Kasus B: Mengunggah file non-gambar (`dokumen.exe` / `script.txt`) atau file melebihi batas ukuran (mis. `25 MB`). |
| **Test Steps** | 1. Tanpa mengunggah bukti persyaratan, ketuk tombol **Daftar TO Akbar**.<br>2. Unggah sebagian bukti saja (mis. hanya 1 dari persyaratan yang wajib), lalu ketuk **Daftar TO Akbar**.<br>3. Coba unggah file berformat tidak didukung (`.exe`/`.txt`) atau berukuran terlalu besar (`25 MB`). |
| **Expected Result** | 1. Tombol **Daftar TO Akbar** nonaktif atau menolak submit dengan pesan validasi bahwa seluruh bukti persyaratan wajib diunggah terlebih dahulu.<br>2. File berformat tidak valid atau melebihi batas ukuran ditolak dengan pesan error yang jelas dan tidak tersimpan ke server. |
| **Actual Result** | Terverifikasi melalui evidence video QA Manual: status ditetapkan `Pass`. |
| **Evidence** | [tc_exc_14.mp4](../evidence/exercise/tc_exc_14.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-15 — Penolakan Perubahan Jawaban Setelah Sesi Terkunci & Pencegahan Reset Timer

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-15` |
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Full Tryout — Strict Simulation Lock & Timer Integrity |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout (hlm. 41) |
| **Preconditions** | 1. Pengguna mengerjakan paket **Full Tryout** dengan mode simulasi ketat (multi-subtes). |
| **Test Data** | Subtes 1 telah di-submit; saat ini berada pada Subtes 2 dengan sisa waktu `14:30`. |
| **Test Steps** | 1. Saat timer Subtes 2 menunjukkan `14:30`, tutup tampilan atau tekan tombol *Back* lalu buka kembali sesi — amati apakah timer dapat di-reset.<br>2. Coba kembali ke Subtes 1 yang sudah di-submit untuk mengubah pilihan jawaban.<br>3. Setelah seluruh subtes selesai/terkunci, coba akses kembali layar soal (melalui *back navigation* atau *deep link*) untuk mengubah jawaban. |
| **Expected Result** | 1. Timer **tidak pernah ter-reset** kembali ke durasi awal.<br>2. Pengguna **tidak dapat** kembali mengedit jawaban pada Subtes 1 maupun mengubah jawaban setelah sesi berakhir/terkunci; permintaan ubah jawaban ke backend ditolak (`403`/`400`). |
| **Actual Result** | Timer tidak dapat di-reset dan jawaban tidak dapat diubah setelah sesi/subtes terkunci sesuai ekspektasi pengujian (terdokumentasi pada video evidence yang sama dengan `TC-EXC-12` / `TC-EXC-06`). |
| **Evidence** | [tc_exc_06.mp4](../evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Pass` |

---

### TC-EXC-16 — Penanganan Deep Link `Challenge Friend` Kedaluwarsa, Rusak, atau Room Penuh (`BUG-13`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-16` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Clash — Invalid / Expired Challenge Link Handling |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Clash §2–§3 (hlm. 47) |
| **Preconditions** | 1. Pengguna login pada aplikasi **Oyen Tembus PTN**. |
| **Test Data** | Link A: Tautan tantangan dari room yang sudah selesai/kedaluwarsa.<br>Link B: Tautan dengan token dimodifikasi (`.../clash/invalid_id_999`).<br>Link C: Tautan room yang sudah terisi penuh (2 pemain). |
| **Test Steps** | 1. Buka **Link A** melalui browser/chat.<br>2. Buka **Link B** melalui browser/chat.<br>3. Buka **Link C** saat `User A` dan `User B` sudah memulai pertandingan. |
| **Expected Result** | 1. Aplikasi **tidak** *hang*, *blank screen*, atau *infinite loading* *(regresi [BUG-13](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13))*.<br>2. Untuk setiap kasus, sistem menampilkan pesan error spesifik dan ramah (mis. `"Tantangan sudah berakhir"`, `"Tautan tantangan tidak valid"`, `"Room sudah penuh"`) disertai tombol CTA kembali ke lobby **Clash**. |
| **Actual Result** | Masih gagal (*reproducible*, terkait [BUG-13](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13)): tautan tantangan teman yang dibagikan hanya berbentuk **plain text** (bukan *deep link* yang dapat diklik/diproses aplikasi) sehingga gagal membuka atau menangani sesi tantangan (terdokumentasi pada video evidence yang sama dengan `TC-EXC-08`). |
| **Evidence** | [tc_exc_08.mp4](../evidence/exercise/tc_exc_08.mp4) |
| **Status** | `Fail` |

---

### TC-EXC-17 — Penolakan Akses Difficulty `Easy`/`Medium`/`Hard` & Jumlah Soal `> 5` di PawPlay Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-17` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | PawPlay — Entitlement Gate (Difficulty & Chill Question Limit) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | PawPlay §2A Chill (hlm. 53) & §3 Difficulty Selection (hlm. 59) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Free** dan berada di halaman pengaturan sesi **PawPlay**. |
| **Test Data** | Difficulty: `Easy`, `Medium`, `Hard`; Mode `Chill` opsi jumlah soal: `10` / `15` / `20`. |
| **Test Steps** | 1. Pilih mode **Chill** lalu coba pilih jumlah soal `10` (atau opsi lain `> 5`).<br>2. Pada bagian **Difficulty Selection**, ketuk masing-masing opsi **Easy**, **Medium**, dan **Hard**.<br>3. Coba tekan tombol **Mulai Latihan**. |
| **Expected Result** | 1. Opsi jumlah soal `> 5` pada mode `Chill` dan seluruh opsi difficulty **`Easy`**, **`Medium`**, **`Hard`** menampilkan indikator terkunci (**Premium**).<br>2. Mengetuk opsi tersebut memunculkan *upgrade prompt/paywall* ke Premium dan mencegah sesi dimulai dengan konfigurasi Premium. |
| **Actual Result** | Sesuai ekspektasi *(diuji pada perangkat Realme 5 Pro / `RMX1971` melalui Mobile MCP)*:<br>1. Pada halaman **Latihan → PawPlay** mode **Chill** (akun Free), opsi `5` soal dan difficulty **`Campuran`** (*Mix*, tertulis `"3/3 gratis tersisa"`) terbuka, sedangkan opsi jumlah soal **`10`**, **`15`**, **`20`** serta opsi difficulty **`Mudah`** (*Easy*), **`Sedang`** (*Medium*), dan **`Sulit`** (*Hard*) seluruhnya menampilkan ikon gembok terkunci.<br>2. Mengetuk masing-masing opsi **`10`**, **`15`**, **`20`** soal maupun **`Mudah`**, **`Sedang`**, **`Sulit`** langsung memunculkan modal paywall **"Fitur Premium"** (*"Tingkatkan ke Premium untuk menikmati fitur ini dan akses tanpa batas ke semua materi"*) dengan tombol CTA **`Lihat Paket Premium`** dan **`Nanti Saja`**.<br>3. Setelah modal ditutup, pilihan tetap terkunci pada konfigurasi Free (`5` soal & **`Campuran`**) sehingga pengguna tidak dapat memulai sesi dengan konfigurasi Premium. |
| **Evidence** | - [tc_exc_17_1_pawplay_locked.png](../evidence/exercise/tc_exc_17_1_pawplay_locked.png)<br>- [tc_exc_17_2_chill_10_paywall.png](../evidence/exercise/tc_exc_17_2_chill_10_paywall.png)<br>- [tc_exc_17_3_difficulty_paywall.png](../evidence/exercise/tc_exc_17_3_difficulty_paywall.png) |
| **Status** | `Pass` |

---

### TC-EXC-18 — Penolakan Memulai Ujian/Match Saat Status Koneksi Offline

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-18` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Full Tryout (Exam Preparation) & Clash (Matchmaking) — Network Guard |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | Full Tryout Screen 2 Exam Preparation — Status Koneksi (hlm. 39); Clash §1 & §3 (hlm. 47) |
| **Environment & Testability Tools** | `Network Tools`: *Airplane Mode* / `adb shell svc wifi disable; adb shell svc data disable` atau *Charles Proxy* / *mitmproxy* (blokir endpoint matchmaking & exam-prep). |
| **Preconditions** | 1. Pengguna berada di **Screen 2 — Exam Preparation** Full Tryout atau lobby **Clash**.<br>2. Aktifkan *Airplane Mode* / matikan Wi-Fi & data seluler. |
| **Test Data** | Status jaringan: `Offline` (0 kbps). |
| **Test Steps** | 1. Pada layar **Exam Preparation** Full Tryout, amati indikator **Status Koneksi** lalu tekan tombol **Start**.<br>2. Pindah ke **Clash**, pilih kategori & subtes, lalu tekan **Cari Lawan (Random Match)**. |
| **Expected Result** | 1. Indikator **Status Koneksi** di Exam Preparation langsung menampilkan status **Offline / Tidak Terhubung**, tombol **Start** dinonaktifkan atau menampilkan pesan peringatan koneksi sebelum timer/kuota terpotong.<br>2. Pada **Clash**, *matchmaking* tidak berjalan dan menampilkan pesan `"Koneksi internet diperlukan untuk mode Clash"` beserta tombol **Coba Lagi**. |
| **Actual Result** | Penanganan penolakan memulai ujian/match saat perangkat offline tidak sesuai ekspektasi (terdokumentasi pada video evidence). |
| **Evidence** | [tc_exc_18.mp4](../evidence/exercise/tc_exc_18.mp4) |
| **Status** | `Fail` |

---

### TC-EXC-43 — Penolakan / Handling Akses Kategori Ujian Berstatus `Segera` (`Ujian Mandiri`, `Kedinasan`, `TKA`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-43` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Medium (9)` |
| **Modul / Fitur** | Learning Center / Exercise — Coming Soon Exam Category Guard |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §2 (hlm. 22); Menu Exercise Dropdown (hlm. 24–25) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif**.<br>2. Berada di tab **Exercise** (baik pada dropdown **Learning Center** maupun tab kategori **Full Tryout**). |
| **Test Data** | Kategori berstatus `Segera`: `Ujian Mandiri`, `Kedinasan`, `TKA SMA`, `TKA Mata Pelajaran Pilihan`. |
| **Test Steps** | 1. Buka dropdown **Kategori Pembelajaran** pada tab **Exercise**.<br>2. Ketuk masing-masing kategori berlabel `Segera` (`Ujian Mandiri`, `Kedinasan`, `TKA SMA`, `TKA Mata Pelajaran Pilihan`).<br>3. Buka juga katalog **Full Tryout** lalu ketuk tab `Ujian Mandiri`, `Kedinasan`, dan `TKA`. |
| **Expected Result** | 1. Aplikasi **tidak** *crash*, *blank screen*, atau memuat data kosong dengan error mentah.<br>2. Opsi berstatus `Segera` tidak dapat dipilih secara paksa atau menampilkan pesan/halaman *empty state* yang jelas (`"Segera hadir"`) sambil menjaga kategori aktif (`UTBK SNBT`) tetap utuh saat pengguna kembali. |
| **Actual Result** | Aplikasi menampilkan kategori `Ujian Mandiri`, `Kedinasan`, `TKA SMA`, dan `TKA Mata Pelajaran Pilihan` dengan label `Segera` dan tidak memungkinkan kategori tersebut mengubah kategori aktif `UTBK SNBT`. Dropdown kembali aman tanpa crash atau layar kosong. |
| **Evidence** | [tc_exc_43_ujian_mandiri.png](../evidence/exercise/tc_exc_43_ujian_mandiri.png)<br>[tc_exc_43_kedinasan.png](../evidence/exercise/tc_exc_43_kedinasan.png)<br>[tc_exc_43_dropdown.png](../evidence/exercise/tc_exc_43_dropdown.png) |
| **Status** | `Pass` |

---

### TC-EXC-44 — Penolakan Simpan Catatan Materi Kosong & Pencarian Tidak Valid pada Formula Pocket (`BUG-20`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-44` |
| **Risk Mapping** | `RISK-EX-04` \| **Risk Level:** `Medium (9)` |
| **Modul / Fitur** | Learning Center — Study Tools Input Validation (Catatan & Formula Pocket) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Learning Center §5 — Catatan Materi & Formula Pocket (hlm. 23) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Learning Center → Alat Belajar**. |
| **Test Data** | Catatan: `""` (kosong) dan `"     "` (spasi saja).<br>Formula Pocket search: `"rumus_tidak_ada_999"` dan `"!@#$%^&*()"`. |
| **Test Steps** | 1. Buka **Catatan Materi**, ketuk tambah catatan, biarkan judul/isi kosong atau hanya berisi spasi (`"     "`), lalu ketuk **Simpan**.<br>2. Buka **Formula Pocket**, ketuk kolom pencarian rumus, lalu masukkan `"rumus_tidak_ada_999"` dan `"!@#$%^&*()"`.<br>3. Masukkan pula kata kunci rumus yang valid (mis. `"pythagoras"` atau `"logaritma"`) untuk memverifikasi respons filter pencarian. |
| **Expected Result** | 1. Sistem **menolak** menyimpan catatan kosong/spasi saja (tombol Simpan nonaktif atau muncul pesan validasi wajib isi).<br>2. Kolom pencarian **Formula Pocket** aktif memfilter hasil *(regresi [BUG-20](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-20))*, menampilkan *empty state* `"Rumus tidak ditemukan"` untuk input tidak valid, dan tidak *crash* pada karakter spesial. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-45 — Penolakan Input Kosong/Ekstrem & Penanganan Gagal Jaringan pada AI Pembahasan Soal Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-45` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Medium (10)` |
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
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Medium (10)` |
| **Modul / Fitur** | Clash — Matchmaking Cancel & Opponent Search Timeout |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | Clash §3 Match Flow — Matchmaking (hlm. 47) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → Clash**. |
| **Test Data** | Match Type: `Random Match` / `Public Challenge` pada subtes pilihan. |
| **Test Steps** | 1. Mulai pencarian lawan (`Matchmaking`) pada mode **Random Match**.<br>2. Sebelum lawan ditemukan, segera ketuk tombol **Batal / Cancel** (atau tombol *Back*).<br>3. Verifikasi bahwa pengguna benar-benar keluar dari antrean matchmaking (tidak tiba-tiba ditarik masuk ke pertandingan setelah batal).<br>4. Mulai kembali pencarian pada mode **Public Challenge** di kondisi tidak ada lawan bergabung hingga melewati batas waktu tunggu (*timeout*). |
| **Expected Result** | 1. Menekan **Batal** segera menghentikan pencarian, mengembalikan pengguna ke lobby **Clash**, dan tidak mencatat kekalahan (`Defeat`) maupun pengurangan Battle Points.<br>2. Jika batas waktu tunggu habis tanpa lawan, sistem menghentikan matchmaking secara *graceful* dengan pesan informatif (mis. `"Lawan tidak ditemukan, coba lagi"` atau opsi melawan Rival Oyen) tanpa *infinite loading*. |
| **Actual Result** | Navigasi telah mencapai layar Exercise yang memuat tab Clash, tetapi lobby Clash serta kontrol Cancel/timeout belum berhasil dibuka pada sesi eksekusi ini. |
| **Evidence** | [tc_exc_49_clash_lobby.png](../evidence/exercise/tc_exc_49_clash_lobby.png) |
| **Status** | `Partial` |

---

### TC-EXC-50 — Penolakan Mulai Sesi PawPlay Tanpa Pilihan Wajib & Konfirmasi Keluar di Tengah Sesi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-50` |
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Medium (10)` |
| **Modul / Fitur** | PawPlay — Setup Validation & Mid-Session Exit Handling |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | PawPlay §3 Difficulty & Subtes Selection (hlm. 59); §4 Session Summary (hlm. 61) |
| **Preconditions** | 1. Pengguna login menggunakan akun **Premium Aktif** dan berada di **Exercise → PawPlay**. |
| **Test Data** | Kasus A: Subtes/kompetensi dikosongkan (tidak dipilih) saat setup.<br>Kasus B: Mode `Chill` `10 soal`, pengguna keluar paksa lewat tombol `Back/Keluar` pada soal ke-`2` (baru jawab 1 soal). |
| **Test Steps** | 1. Pada halaman setup **PawPlay**, coba tekan tombol **Mulai** tanpa memilih subtes/kompetensi wajib (atau deselect pilihan default jika memungkinkan).<br>2. Mulai sesi `Chill` `10 soal` dengan pilihan valid, jawab soal nomor `1`, lalu pada soal nomor `2` tekan tombol **Keluar / Back**.<br>3. Amati dialog konfirmasi keluar; pilih **Batal** terlebih dahulu lalu tekan **Keluar / Back** lagi dan konfirmasi **Keluar Sesi**. |
| **Expected Result** | 1. Pada Kasus A, tombol **Mulai** nonaktif atau menampilkan pesan validasi untuk memilih subtes/kompetensi terlebih dahulu.<br>2. Pada Kasus B, menekan tombol keluar memunculkan dialog konfirmasi agar pengguna tidak keluar tidak sengaja; memilih **Batal** mempertahankan progres soal yang sedang berjalan.<br>3. Jika pengguna mengonfirmasi **Keluar Sesi**, sesi dihentikan dengan bersih tanpa *crash* dan tidak memberikan achievement penyelesaian penuh (mis. `Focus Mode` / `Personal Best` palsu). |
| **Actual Result** | Halaman Exercise dan tab PawPlay telah terverifikasi, tetapi setup sesi PawPlay serta validasi pilihan wajib dan dialog konfirmasi keluar belum berhasil dibuka pada eksekusi ini. |
| **Evidence** | [batch1_execution_start.png](../evidence/exercise/batch1_execution_start.png) |
| **Status** | `Partial` |

---

## 2.4 Detail Test Case — Boundary Cases

---

### TC-EXC-19 — Batas Kuota Free Difficulty `Mix` di PawPlay: Sesi ke-`3` vs Sesi ke-`4`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-19` |
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-EX-01` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | PawPlay (`Chill`) & Learning Center (`Drill`) — Question Count Boundary |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Learning Center §3 (hlm. 22); PawPlay §2A Chill — *"Jumlah soal 5 (gratis) sisanya premium"* (hlm. 53) |
| **Preconditions** | 1. Akun **Free** aktif di tab **Exercise**. |
| **Test Data** | PawPlay Chill: `5 soal` (batas atas Free) vs `6 soal` (batas bawah Premium).<br>Learning Center Drill: topik `PPU - Antonim` dengan label `50 soal`. |
| **Test Steps** | 1. Pada PawPlay mode **Chill**, pilih `5 soal` dan mulai sesi — verifikasi jumlah soal aktual tepat `5`.<br>2. Coba pilih `6 soal` (atau opsi tepat di atas 5) pada akun Free, lalu ulangi pengujian yang sama pada akun **Premium**.<br>3. Buka Learning Center topik `PPU - Antonim` (label `50 soal`), tekan **Drill topik ini**, dan cek indikator total soal. |
| **Expected Result** | 1. Akun Free dapat mengerjakan tepat **`5 soal`** (`1/5` s.d. `5/5`), sedangkan `6 soal` terkunci untuk Free namun terbuka penuh untuk **Premium**.<br>2. Pada fitur Drill, jumlah soal yang dimuat sesuai dengan label tombol (`50 soal`) **atau** tombol secara transparan menyebutkan batas per sesi (mis. `"Drill 10 dari 50 soal"`), sehingga tidak terjadi *mismatch* diam-diam *(regresi [BUG-08](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08))*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-21 — Batas Waktu Pendaftaran TO Akbar (Tepat H-1 vs Lewat H-1) & Pengumuman Ranking H+1

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-21` |
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Full Tryout — TO Akbar Time Window Boundary |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Full Tryout §3 TO Akbar — *"pendaftaran maksimal H-1"*, *"Hasil dan ranking diumumkan H+1"* (hlm. 35–36) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock / QA Flag` (tidak dapat diuji langsung di Production; membutuhkan konfigurasi jadwal TO Akbar H-1/H+1 di backend staging atau *server clock override*). |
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
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `Medium (10)` |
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
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-03` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Mini Tryout & Full Tryout — Crash / Network Drop Resilience |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Full Tryout — Aturan Tryout *"Jika terjadi gangguan, sistem memiliki mekanisme resume sesuai kebijakan sesi"* (hlm. 41) |
| **Environment & Testability Tools** | `Network & Lifecycle Tools`: *Charles Proxy* / *mitmproxy* (drop koneksi di tengah submit) + `adb shell am force-stop ai.oyentembusptn.app` untuk simulasi *force close*. |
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
| **Risk Mapping** | `RISK-EX-05` \| **Risk Level:** `Critical (20)` |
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
| **Risk Mapping** | `RISK-EX-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-05` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-EX-06` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Exercise — Global Navigation Back Stack & UI Localization |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | §3.1 Arsitektur Navigasi (hlm. 3–4); Menu Exercise (hlm. 22–63) |
| **Preconditions** | 1. Pengguna sudah login dan membuka tab **Exercise**. |
| **Test Data** | Sub-halaman uji: `Learning Center → Detail Topik`, `Bookmark`, `Mini Tryout Catalog`, `Full Tryout Catalog`, `Clash Lobby`, `PawPlay Setup`. |
| **Test Steps** | 1. Dari tab **Exercise**, masuk ke masing-masing sub-halaman uji di atas secara bergantian.<br>2. Dari setiap sub-halaman, tekan tombol **Back** (ikon panah kiri di AppBar maupun *system back* Android).<br>3. Selama menelusuri seluruh layar tersebut, periksa konsistensi label bahasa (Bahasa Indonesia vs Bahasa Inggris), istilah tombol, dan ejaan (*typo*). |
| **Expected Result** | 1. Menekan tombol **Back** dari setiap sub-halaman mengembalikan pengguna tepat ke halaman sebelumnya di dalam tab **Exercise**, **bukan** melompat langsung ke tab **Beranda (Home)** *(regresi [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24))*.<br>2. Label bahasa pada seluruh elemen UI Exercise konsisten sesuai standar bahasa aplikasi (tidak campur aduk janggal ID/EN) dan bebas *typo* *(regresi [BUG-04](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04))*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## 2.6 Observasi Live `mobile-mcp` (Navigation Lock) & Acceptance Criteria Tingkat Fitur Exercise

### Ringkasan Observasi Real Device (`192.168.1.14:41929` — Tab `Exercise` / `Latihan`)

Observasi dilakukan terbatas di dalam tab **Exercise (`Latihan`)** (14/15 aksi MCP, maksimal 1 *screenshot* per layar, tanpa menjalankan ujian penuh atau menunggu *matchmaking*):
1. **Exercise Hub (`Latihan`)**: Menampilkan header `Latihan`, indikator streak api (`0`), dropdown ujian `UTBK SNBT v`, serta 5 kartu fitur: **Learning Center** (`Baru` — *"Video, materi, dan soal semua topik"*), **Mini Tryout** (`Gratis` — *"Latihan harian 10 soal pilihan"*, *"Selesaikan dalam 15 menit"*), **Full Tryout & TO Akbar** (`PRO`, `Tryout Akbar Gratis` — *"Simulasi ujian lengkap sesuai standar asli"*), **Clash** (*"Adu cepat lawan teman atau acak"*, *"Menangkan XP & Battle Points"*), dan **PawPlay** (*"Latihan seru gaya game: Chill, Blitz, Endless"*).
2. **Learning Center**: Menampilkan tombol kembali in-app `<-`, pencarian *"Cari topik atau materi..."*, tab `UTBK SNBT` (aktif) serta tab terkunci `Ujian Mandiri` / `TKA` / `Kedinasan` (`Segera`), alat belajar cepat (`Catatan`, `Rumus`, `Bookmark`), dan daftar `7 Subtes UTBK-SNBT` dengan progress bar mastery (`0%`, mis. `Penalaran Umum 0/12 materi`, `Pengetahuan & Pemahaman Umum 0/10 materi`).
3. **Mini Tryout**: Menampilkan **Mini Tryout Harian** (`10 Soal` | `15 Menit` | `7 Subtes`, banner `Gratis setiap hari`), 3 aturan pengerjaan eksplisit termasuk *"Tandai tingkat keyakinanmu (Confidence Check) di setiap soal"* dan *"Bisa dikerjakan ulang kapan saja untuk latihan"*, serta CTA `Mulai Mini Tryout`.
4. **Full Tryout & TO Akbar**: Menampilkan tab `Semua` | `Tersedia` | `Riwayat`, kartu unggulan `TO AKBAR` / `GRATIS` / `SEGERA` (**Tryout Akbar UTBK-SNBT 2026 #1**, `160 soal`, `195 menit`, `500+ peserta terdaftar`, CTA `Daftar Gratis`), serta katalog **Paket Tryout PRO** (`#1`–`#4`, `160 soal`, `195 menit`, `7 subtes`) yang masing-masing terkunci ikon gembok `PRO`.
5. **Clash**: Menampilkan badge `0 BP` di kanan atas, kartu **Oyen Clash Arena** (`0 Menang` | `0 Kalah` | `0 Win Streak`), 3 mode (`Lawan Teman`, `Lawan Acak / Cepat`, `Ruang Publik / Grup hingga 10 orang`), serta rincian **Hadiah Clash** (`Menang: +50 XP & +25 BP`, `Kalah: +10 XP`, dan *"Menang berturut-turut untuk bonus BP!"*).
6. **Temuan Risiko Navigasi Live**: Menekan tombol hardware `Back` Android dari sub-layar Exercise memicu regresi `BUG-24` (keluar dari tab `Latihan` dan melompat ke `Beranda`), sedangkan tombol in-app `<-` kembali dengan benar ke hub `Latihan`.

### Risk Register Singkat — Tambahan Exercise

| Risk ID | Area Risiko Utama | Likelihood (1–5) | Impact (1–5) | Risk Score | Level | Cakupan TC |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `RISK-EX-01` | Gating & Entitlement Free vs Premium (Bypass, Mid-Session Downgrade, Kuota) | 5 | 5 | **25** | `Critical` | `TC-EXC-53`, `TC-EXC-59`, `TC-EXC-60`, `TC-EXC-61` |
| `RISK-EX-02` | Integritas Confidence Check & Kalibrasi Analisis Pasca-TO | 4 | 5 | **20** | `Critical` | `TC-EXC-52`, `TC-EXC-62`, `TC-EXC-63` |
| `RISK-EX-03` | Timer Server-Authoritative, Pause/Resume & Penalti Skor TO | 5 | 5 | **25** | `Critical` | `TC-EXC-54`, `TC-EXC-64`, `TC-EXC-65`, `TC-EXC-66` |
| `RISK-EX-04` | Sinkronisasi Mastery Multi-Sumber Exercise ke Learning Path & Offline Queue | 4 | 5 | **20** | `Critical` | `TC-EXC-51`, `TC-EXC-57`, `TC-EXC-67`, `TC-EXC-68` |
| `RISK-EX-05` | Isolasi Ledger Learning XP vs Battle Points (BP) & Anti-Farming | 5 | 5 | **25** | `Critical` | `TC-EXC-55`, `TC-EXC-56`, `TC-EXC-69`, `TC-EXC-70`, `TC-EXC-75` |
| `RISK-EX-06` | Ketahanan Koneksi (Drop, Timeout >10 dtk, Handoff), Interupsi OS & Back Stack | 4 | 5 | **20** | `Critical` | `TC-EXC-58`, `TC-EXC-71`, `TC-EXC-72`, `TC-EXC-73`, `TC-EXC-74` |

### Acceptance Criteria Tingkat Fitur Exercise

| AC ID | Dimensi Kualitas | Kriteria Penerimaan Terukur (Feature-Level Acceptance Criteria) |
| :---: | :--- | :--- |
| `AC-EXC-01` | **Entitlement & Gating Free vs Premium** | Seluruh konten berlabel `PRO` (Paket Full Tryout PRO, Video Eksklusif, Oyen AI, Drill Medium/Hard, Soal Sejenis, Advance Deep Analysis, PawPlay `Blitz`/`Endless`/Difficulty/kuota >3x `Mix`) wajib divalidasi *server-side* & *client-side*; akun Free/expired tidak dapat membypass lewat deep link, cache lokal, atau sesi aktif (HTTP `403` → paywall aman), sementara akses `Gratis` (`Mini Tryout`, `TO Akbar Gratis`, 3x `PawPlay Chill Mix`) tetap terbuka. |
| `AC-EXC-02` | **Confidence Check & Kalibrasi** | Setiap soal Mini Tryout yang dijawab wajib memiliki status Confidence Check valid yang otomatis di-reset/divalidasi ulang jika jawaban diubah, tahan terhadap *rapid double-tap*, dan menghasilkan metrik kalibrasi terbaru tanpa *stale cache* pada attempt ulang. |
| `AC-EXC-03` | **Timer, Pause/Resume & Penalti Skor** | Timer ujian (`15 menit` Mini TO, `195 menit` Full TO, `Blitz` PawPlay) bersifat *server-authoritative* (selisih ≤3 dtk pasca reconnect, kebal terhadap manipulasi jam perangkat/Airplane Mode); penalti pause Full TO hanya diterapkan sesuai aturan PRD pada pause volunter (tanpa *double-penalty*), sedangkan interupsi OS involunter memulihkan 100% jawaban *auto-save*. |
| `AC-EXC-04` | **Sinkronisasi ke Learning Path** | Penyelesaian sesi di Learning Center, Mini Tryout, Full Tryout, dan PawPlay wajib memperbarui indikator mastery Exercise (`x/12 materi`, `% mastery`, streak) secara atomik/monotonik (≤5 dtk saat online atau via antrean pasca reconnect) dan menjaga konsistensi data dengan Learning Path tanpa *race condition* atau duplikasi. |
| `AC-EXC-05` | **Isolasi XP vs Battle Points (BP)** | Learning XP (`+50 XP` Clash Win, `+10 XP` Clash Defeat, `+100 XP` Full TO, XP Drill/PawPlay) dan Battle Points (`+25 BP` Clash Win + bonus `Win Streak`) wajib terpisah pada ledger berbeda; BP tidak pernah menambah Learning XP/Learning Path, aktivitas non-Clash tidak pernah mengubah BP, dan kebijakan anti-farming/idempotensi mencegah kredit ganda. |
| `AC-EXC-06` | **Resiliensi Koneksi & Interupsi Real Device** | Koneksi *offline*, *timeout* API (>10 dtk), perpindahan Wi-Fi ↔ seluler, panggilan telepon masuk, atau *app backgrounding* tidak boleh menyebabkan crash, *infinite loading*, hilangnya jawaban, atau duplikasi submit/attempt; sistem wajib menampilkan pesan error & opsi `Coba Lagi`/`Batal` dalam ≤10 dtk. |
| `AC-EXC-07` | **Navigasi & State Filter In-Exercise** | Navigasi keluar-masuk 5 sub-fitur Exercise via tombol `<-` in-app maupun hardware `Back` Android wajib tetap berada di dalam tab `Exercise` (tidak melompat ke `Beranda` / `BUG-24`), dan perubahan filter ujian (`UTBK SNBT` vs `Segera`) tidak merusak state daftar/katalog aktif. |

---

## 2.7 Detail Test Case — Exercise Tambahan (User Critical Journey & Risk-Based Testing)

### A. Detail Test Case — User Critical Journey (`TC-EXC-51` s.d. `TC-EXC-58`)

---

### TC-EXC-51 — *End-to-End Study Loop* Learning Center & Sinkronisasi Indikator Mastery ke Learning Path

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-51` |
| **Modul / Fitur** | Exercise — Learning Center (Multi-Subtes Mastery & Learning Path Sync) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-04` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 22–24, 69; Observasi Live Learning Center (`UTBK SNBT`, `7 Subtes`, `Penalaran Umum 0/12 materi`, `Catatan`, `Bookmark`) |
| **Preconditions** | 1. Pengguna login (akun Free/Premium) berada di tab `Exercise` (`Latihan`) dengan koneksi internet stabil.<br>2. Subtes `Penalaran Umum` memiliki indikator awal `0/12 materi` (`0%`) dan `Catatan`/`Bookmark` tercatat kondisi awalnya. |
| **Test Data** | Subtes: `Penalaran Umum`; Topik: materi pertama yang tersedia; Catatan singkat: `"Ringkasan silogisme uji"`; 1 soal disimpan ke `Bookmark`. |
| **Test Steps** | 1. Dari hub `Latihan`, tap kartu **Learning Center** → pilih subtes `Penalaran Umum` → buka materi pertama.<br>2. Selesaikan 1 paket Drill materi tersebut hingga layar hasil tampil.<br>3. Pada layar materi/pembahasan, buat 1 entri **Catatan** dan tandai 1 soal dengan **Bookmark**.<br>4. Kembali ke daftar subtes Learning Center menggunakan tombol `<-` in-app, lalu *force-close* dan buka kembali aplikasi menuju tab `Exercise → Learning Center`.<br>5. Verifikasi indikator mastery (`x/12 materi` & `%`), ketersediaan entri pada menu cepat `Catatan` & `Bookmark`, serta payload/status sinkronisasi Learning Path sesuai PRD. |
| **Expected Result** | 1. Progres `Penalaran Umum` meningkat dari `0/12 materi (0%)` menjadi `1/12 materi (>0%)` secara konsisten sebelum dan sesudah restart aplikasi.<br>2. Entri `Catatan` dan soal `Bookmark` tampil utuh di quick tools Learning Center (`Catatan`, `Bookmark`).<br>3. Event penyelesaian Drill tercatat tersinkronisasi untuk memperbarui progres kompetensi di Learning Path tanpa perlu mengerjakan ulang. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di `Exercise → Learning Center` dengan `Penalaran Umum = 0/12 materi (0%)`, **When** pengguna menyelesaikan 1 Drill, menyimpan 1 `Catatan` & 1 `Bookmark`, lalu memuat ulang aplikasi, **Then** (1) counter materi bertambah tepat `+1` (`1/12 materi`) dan persentase mastery > `0%` dalam ≤5 detik pasca selesai, (2) `Catatan` & `Bookmark` tetap ada pasca *restart* tanpa duplikasi, (3) event sinkronisasi Learning Path sukses (HTTP `2xx`) tanpa error UI, dan (4) jika terjadi error/timeout jaringan (>10 detik) saat simpan, aplikasi menampilkan pesan gagal + tombol `Coba Lagi` tanpa kehilangan progres lokal. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-52 — *Daily Retention Journey* Mini Tryout Akun Free (Ubah Jawaban, Confidence Check & Refleksi Hub)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-52` |
| **Modul / Fitur** | Exercise — Mini Tryout (`Gratis setiap hari`) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-02` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 25–27, 32; Observasi Live Mini Tryout (`10 Soal`, `15 Menit`, `7 Subtes`, `Gratis setiap hari`, Confidence Check) |
| **Preconditions** | 1. Pengguna akun **Free** berada di hub `Latihan` dengan nilai indikator streak api (`0`) dan saldo XP tercatat.<br>2. Belum menyelesaikan paket `Mini Tryout Harian` hari ini. |
| **Test Data** | Paket harian `10 Soal` (`15 Menit`, `7 Subtes`); pada soal #3 pengguna memilih jawaban lalu mengubah pilihan sebelum lanjut. |
| **Test Steps** | 1. Dari hub `Latihan`, tap kartu **Mini Tryout** (`Gratis`) dan verifikasi informasi `10 Soal`, `15 Menit`, `7 Subtes`, serta aturan Confidence Check.<br>2. Tap **Mulai Mini Tryout**, kerjakan seluruh 10 soal dalam batas waktu `15 menit`; pada soal #3 ubah opsi jawaban setelah memilih Confidence Check lalu pilih ulang tingkat keyakinan.<br>3. Tekan **Submit** dan tunggu layar hasil & rekomendasi selesai dimuat.<br>4. Kembali ke hub `Latihan` via tombol `<-` in-app dan periksa pembaruan streak harian serta status penyelesaian Mini Tryout. |
| **Expected Result** | 1. Akun Free dapat menyelesaikan seluruh 10 soal Mini Tryout hingga layar hasil tanpa terblokir paywall pada alur inti.<br>2. Perubahan jawaban pada soal #3 mewajibkan/mempertahankan konfirmasi Confidence Check yang sesuai dengan jawaban akhir.<br>3. Skor, ringkasan kalibrasi Confidence Check, dan pembaruan streak/XP pada hub `Latihan` tercatat akurat. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Free membuka `Exercise → Mini Tryout` untuk paket harian aktif, **When** pengguna menyelesaikan 10 soal (termasuk mengubah jawaban + memilih Confidence Check pada soal #3) dan menekan `Submit`, **Then** (1) tidak ada paywall yang memblokir penyelesaian atau tampilan skor dasar, (2) seluruh 10 jawaban dan 10 status Confidence Check tercatat sesuai pilihan akhir, (3) indikator streak di header `Latihan` meningkat dari `0` ke `1` dalam ≤5 detik pasca kembali, dan (4) jika terjadi gangguan jaringan/timeout (>10 detik) saat submit, jawaban tetap tersimpan dan tombol `Coba Lagi` ditampilkan tanpa crash. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-53 — Pemisahan Hak Akses & Filter Katalog `TO Akbar GRATIS` vs `Paket Tryout PRO` pada Akun Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-53` |
| **Modul / Fitur** | Exercise — Full Tryout & TO Akbar (Entitlement Separation & Catalog Filter) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 24, 32, 35–36; Observasi Live Full Tryout (`Semua`/`Tersedia`/`Riwayat`, `TO AKBAR GRATIS SEGERA`, `Paket Tryout PRO` dengan ikon gembok) |
| **Preconditions** | 1. Pengguna akun **Free** berada di hub `Latihan` dan belum terdaftar pada `Tryout Akbar UTBK-SNBT 2026 #1`. |
| **Test Data** | Kartu `Tryout Akbar UTBK-SNBT 2026 #1` (`GRATIS`, `160 soal`, `195 menit`) + dokumen syarat pendaftaran valid; kartu `Tryout UTBK-SNBT 2026 #1` (`PRO`, terkunci). |
| **Test Steps** | 1. Dari hub `Latihan`, tap kartu **Full Tryout & TO Akbar** dan verifikasi tab `Semua`, `Tersedia`, dan `Riwayat`.<br>2. Tap CTA **Daftar Gratis** pada kartu `TO Akbar`, lengkapi persyaratan valid hingga status pendaftaran berhasil.<br>3. Berpindah ke tab `Tersedia` dan `Riwayat` untuk memverifikasi status pendaftaran `TO Akbar`.<br>4. Kembali ke tab `Semua` lalu tap kartu **Paket Tryout PRO** (`Tryout UTBK-SNBT 2026 #1` berikon gembok). |
| **Expected Result** | 1. Akun Free berhasil mendaftar `TO Akbar` secara gratis dan status terdaftarnya terlihat konsisten lintas tab `Semua`/`Tersedia`.<br>2. Keberhasilan pendaftaran `TO Akbar Gratis` **tidak** membuka akses/gembok pada `Paket Tryout PRO`; men-tap paket `PRO` tetap menampilkan prompt/paywall upgrade tanpa membuka soal ujian.<br>3. Menutup prompt/paywall mengembalikan pengguna dengan aman ke katalog Full Tryout di dalam tab `Exercise`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Free berada di `Exercise → Full Tryout`, **When** pengguna menyelesaikan pendaftaran `TO Akbar GRATIS` lalu men-tap `Tryout UTBK-SNBT 2026 #1 (PRO)`, **Then** (1) status `TO Akbar` berubah menjadi terdaftar (`Terdaftar`/countdown) secara persisten di tab `Semua` & `Tersedia`, (2) seluruh `Paket Tryout PRO` tetap menampilkan ikon gembok dan menolak mulai ujian bagi akun Free, (3) menutup dialog paywall mengembalikan ke katalog `Full Tryout` (bukan Home), dan (4) jika API katalog gagal/timeout (>10 detik), layar menampilkan error state + tombol `Coba Lagi` tanpa menampilkan paket PRO sebagai terbuka (*fail-closed*). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-54 — Pemulihan Sesi Multi-Subtes Full Tryout Pasca Interupsi OS Real Device (Panggilan / App Switch)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-54` |
| **Modul / Fitur** | Exercise — Full Tryout (Multi-Subtes Interruption Recovery) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 36–42; Observasi Live Full Tryout (`160 soal`, `195 menit`, `7 subtes`, tab `Tersedia`/`Riwayat`) |
| **Preconditions** | 1. Pengguna akun **Premium** telah memulai 1 paket `Paket Tryout PRO` (`160 soal`, `195 menit`, `7 subtes`) pada real device Android.<br>2. Subtes ke-1 sudah diselesaikan dan pengguna sedang berada pada soal ke-5 subtes ke-2 dengan 4 jawaban terisi. |
| **Test Data** | Simulasi interupsi OS real device: panggilan telepon masuk berdurasi `20 detik` atau *switch* ke layar Home Android selama `30 detik`, lalu kembali ke aplikasi. |
| **Test Steps** | 1. Catat nomor soal aktif (subtes ke-2, soal #5), jawaban #1–#4, dan sisa waktu timer.<br>2. Picu interupsi panggilan telepon masuk (atau *background* aplikasi selama 30 detik) tanpa menekan tombol `Pause/Submit`.<br>3. Akhiri panggilan dan buka kembali aplikasi Oyen Tembus PTN.<br>4. Verifikasi layar pemulihan sesi (langsung kembali ke soal aktif atau melalui CTA `Lanjutkan` pada katalog Full Tryout) serta kelanjutan pengerjaan hingga subtes akhir dan submit final. |
| **Expected Result** | 1. Aplikasi tidak crash dan tidak mengulang ujian dari subtes ke-1.<br>2. Seluruh 4 jawaban pada subtes ke-2 dan status selesai subtes ke-1 utuh 100%, serta timer mencerminkan waktu aktual yang terus berjalan sesuai server.<br>3. Pengguna dapat melanjutkan pengerjaan hingga final submit dan menerima hasil akhir + `+100 XP`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Premium sedang mengerjakan soal #5 subtes ke-2 pada Full Tryout aktif, **When** terjadi panggilan masuk/backgrounding 20–30 detik di real device lalu pengguna kembali ke aplikasi, **Then** (1) 100% jawaban subtes ke-1 dan soal #1–#4 subtes ke-2 terpulihkan utuh, (2) sisa waktu timer tersinkron dengan server (toleransi deviasi ≤3 detik, tidak reset ke awal), (3) sesi dapat diselesaikan hingga layar Final Result + kredit `+100 XP`, dan (4) jika jaringan terputus tepat saat resume, muncul dialog reconnect/retry jelas tanpa membuang jawaban lokal. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-55 — *End-to-End* Clash `Ruang Publik` (`Grup` hingga 10 Orang) & Verifikasi Statistik Arena

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-55` |
| **Modul / Fitur** | Exercise — Clash (`Ruang Publik / Grup`) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-05` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 47–50; Observasi Live Clash (`0 BP`, `0 Menang / 0 Kalah / 0 Win Streak`, `Ruang Publik — hingga 10 orang`, `Hadiah Clash`) |
| **Preconditions** | 1. Minimal 3 akun uji (termasuk 1 akun utama di real device) berada pada layar `Exercise → Clash` dengan koneksi stabil.<br>2. Statistik awal Arena (`Menang`, `Kalah`, `Win Streak`, badge `BP`) dan saldo XP tercatat. |
| **Test Data** | Mode: `Ruang Publik (Grup)` dengan 3–10 peserta; 1 peserta sengaja keluar/disconnect di tengah ronde untuk menguji stabilitas grup. |
| **Test Steps** | 1. Dari `Exercise → Clash`, pilih mode **Ruang Publik** (`Grup`), buat atau gabung ke ruang terbuka bersama minimal 2 pemain lain.<br>2. Mulai pertandingan dan jawab seluruh soal adu cepat hingga waktu/ronde berakhir (sementara 1 peserta lain disconnect di pertengahan).<br>3. Periksa layar Match Result / papan peringkat grup serta kredit hadiah (`+50 XP & +25 BP` jika Menang, atau `+10 XP` jika Kalah).<br>4. Kembali ke lobi **Oyen Clash Arena** via tombol `<-` in-app dan periksa pembaruan statistik `Menang`/`Kalah`, `Win Streak`, serta badge `BP` di pojok kanan atas. |
| **Expected Result** | 1. Pertandingan grup tetap berjalan lancar hingga selesai meski 1 peserta keluar di tengah sesi.<br>2. Peringkat akhir, hadiah XP & BP, dan statistik lobi (`Menang`/`Kalah`, `Win Streak`, badge `BP`) terupdate secara akurat dan sinkron.<br>3. Nilai `BP` pada header Clash tidak hilang setelah *pull-to-refresh* atau keluar-masuk tab `Exercise → Clash`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna bergabung di `Exercise → Clash → Ruang Publik` bersama ≥2 pemain lain, **When** pertandingan selesai dijalankan (termasuk skenario 1 pemain lain disconnect) dan pengguna kembali ke lobi `Oyen Clash Arena`, **Then** (1) match tetap selesai tanpa membatalkan sesi pemain aktif lain, (2) hadiah dikreditkan persis sesuai hasil (`+50 XP & +25 BP` untuk Menang atau `+10 XP & +0 BP` untuk Kalah), (3) counter `Menang`/`Kalah`, `Win Streak`, dan badge `BP` di pojok kanan atas terupdate akurat dalam ≤5 detik, dan (4) jika terjadi timeout saat memuat hasil (>10 detik), muncul opsi `Coba Lagi` tanpa mengkreditkan hadiah ganda. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-56 — *Critical Journey* Bonus `Win Streak` BP pada Clash & Reset Streak saat Kalah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-56` |
| **Modul / Fitur** | Exercise — Clash (`Lawan Acak / Cepat` & `Win Streak` Bonus BP) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-05` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 47–50; Observasi Live Clash (`0 Menang / 0 Kalah / 0 Win Streak`, *"Menang berturut-turut untuk bonus BP!"*) |
| **Preconditions** | 1. Pengguna berada di `Exercise → Clash` dengan `Win Streak = 0` dan saldo `BP` awal tercatat (`BP₀`). |
| **Test Data** | Urutan 3 pertandingan pada mode `Lawan Acak (Cepat)`: Match #1 = Menang, Match #2 = Menang (memicu streak ≥2), Match #3 = Kalah. |
| **Test Steps** | 1. Jalankan Match #1 hingga **Menang**; catat `Win Streak` (= `1`) dan saldo `BP₁` (`BP₀ + 25`).<br>2. Jalankan Match #2 hingga **Menang** berturut-turut; periksa `Win Streak` (= `2`), indikator bonus streak, dan saldo `BP₂` (`> BP₁ + 25` sesuai rumus bonus BP).<br>3. Jalankan Match #3 hingga **Kalah**; kembali ke lobi Clash dan periksa `Win Streak`, `Kalah`, serta saldo `BP₃`. |
| **Expected Result** | 1. Kemenangan beruntun pada Match #2 meningkatkan `Win Streak` ke `2` dan mengkreditkan bonus BP tambahan di atas `+25 BP` dasar.<br>2. Kekalahan pada Match #3 mereset `Win Streak` menjadi `0`, menambah counter `Kalah` sebesar `+1`, tetap memberikan `+10 XP`, dan **tidak mengurangi** saldo `BP` kumulatif (`BP₃ = BP₂`). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna memiliki `Win Streak = 0` dan saldo `BP₀` di `Oyen Clash Arena`, **When** pengguna memenangkan Match #1 dan Match #2 berturut-turut lalu kalah pada Match #3, **Then** (1) pasca Match #2 `Win Streak = 2` dan pertambahan BP `= 25 + bonus_streak` (`> 25 BP`), (2) pasca Match #3 `Win Streak` kembali ke `0`, `Kalah` bertambah `+1`, `BP₃ == BP₂` (tidak berkurang), dan XP bertambah `+10`, serta (3) jika terjadi error jaringan saat mengambil ringkasan Match #2, pembaruan streak & BP tetap konsisten *server-side* setelah refresh tanpa ter-reset prematur. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-57 — *Cross-Mode Progression* PawPlay Akun Premium (`Chill → Blitz → Endless`) & Sinkronisasi Mastery

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-57` |
| **Modul / Fitur** | Exercise — PawPlay (Multi-Mode Progression & Learning Path Sync) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-04` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 50–63; Observasi Live Exercise Hub (*"Latihan seru gaya game: Chill, Blitz, Endless"*) |
| **Preconditions** | 1. Pengguna akun **Premium** berada di hub `Latihan` dengan status mastery awal pada subtes target (mis. `Pengetahuan Kuantitatif`) tercatat di Learning Center. |
| **Test Data** | Subtes target: `Pengetahuan Kuantitatif`; Mode berurutan: (1) `Chill` (`10 soal`, `Medium`), (2) `Blitz` (timer penuh), (3) `Endless` (minimal 2 jawaban benar berturut-turut lalu 1 salah). |
| **Test Steps** | 1. Dari hub `Latihan`, buka **PawPlay**, pilih subtes `Pengetahuan Kuantitatif`, lalu selesaikan sesi `Chill` (`10 soal`, `Medium`) hingga Session Summary.<br>2. Tanpa keluar dari tab `Exercise`, lanjutkan memilih mode `Blitz` pada subtes sama hingga waktu habis & Session Summary tampil.<br>3. Lanjutkan memilih mode `Endless` hingga menjawab salah pertama dan Session Summary tampil.<br>4. Kembali ke `Exercise → Learning Center` dan periksa pembaruan progres/indikator subtes `Pengetahuan Kuantitatif` serta konsistensi riwayat/achievement ketiga mode. |
| **Expected Result** | 1. Seluruh 3 mode (`Chill`, `Blitz`, `Endless`) berjalan mulus tanpa paywall atau konflik state dari mode sebelumnya (mis. timer `Blitz` tidak terbawa ke `Endless`).<br>2. Skor, streak, insight, dan achievement masing-masing mode tercatat terpisah secara akurat.<br>3. Performa jawaban dari sesi PawPlay tersinkronisasi ke progres mastery/Learning Path tanpa menimpa data subtes lain. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Premium membuka `Exercise → PawPlay`, **When** pengguna menjalankan sesi `Chill`, `Blitz`, dan `Endless` secara berurutan pada subtes `Pengetahuan Kuantitatif`, **Then** (1) ketiga mode dapat diakses 100% bebas paywall dan tidak ada kebocoran state (timer `Blitz` tidak aktif di `Endless`, jumlah soal `Chill` tidak membatasi `Endless`), (2) setiap mode menghasilkan Session Summary & riwayat terpisah dengan XP akurat, (3) indikator/event sinkronisasi mastery subtes terupdate konsisten, dan (4) jika terjadi gagal jaringan (>10 detik) saat transisi antar-mode, muncul pesan error & opsi `Coba Lagi` tanpa kehilangan hasil mode sebelumnya. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-58 — Kontainmen Navigasi 5 Sub-Fitur Exercise (`<-` vs Hardware `Back`) & Isolasi State Dropdown Ujian

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-58` |
| **Modul / Fitur** | Exercise — Global Navigation Containment & Exam Selector (`UTBK SNBT v`) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-EX-06` — `High (16)` |
| **Referensi PRD / Live** | PRD §3.1 (hlm. 3–4, 22–25); Observasi Live `mobile-mcp` (`UTBK SNBT v`, regresi `BUG-24` saat menekan hardware `Back`) |
| **Preconditions** | 1. Pengguna berada di tab `Exercise` (`Latihan`) pada real device Android dengan dropdown aktif `UTBK SNBT v`. |
| **Test Data** | Daftar sub-layar: `Learning Center`, `Mini Tryout`, `Full Tryout & TO Akbar`, `Clash`, `PawPlay`; opsi dropdown/tab: `UTBK SNBT`, `Ujian Mandiri (Segera)`, `TKA (Segera)`, `Kedinasan (Segera)`. |
| **Test Steps** | 1. Dari hub `Latihan`, masuk ke `Learning Center`, lalu tekan tombol `<-` in-app dan verifikasi kembali ke hub `Latihan`.<br>2. Ulangi masuk ke `Learning Center`, lalu tekan tombol **hardware `Back` Android** 1x — amati apakah tetap kembali ke hub `Latihan` atau melompat ke `Beranda` (`BUG-24`).<br>3. Lakukan pola yang sama (`<-` in-app dan hardware `Back`) pada `Mini Tryout`, `Full Tryout & TO Akbar`, `Clash`, dan `PawPlay`.<br>4. Pada hub `Latihan` (atau tab Learning Center), tap dropdown `UTBK SNBT v` / tab `Segera` (`Ujian Mandiri`, `TKA`, `Kedinasan`), lalu kembalikan ke `UTBK SNBT` dan cek keutuhan seluruh 5 kartu Exercise. |
| **Expected Result** | 1. Baik tombol `<-` in-app maupun tombol hardware `Back` Android dari 5 sub-fitur selalu mengembalikan pengguna tepat ke hub `Latihan` di dalam tab `Exercise` (tidak melompat keluar ke `Beranda`).<br>2. Men-tap kategori berstatus `Segera` menampilkan status *coming soon* yang jelas tanpa merusak/mengosongkan katalog saat kembali ke `UTBK SNBT`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di tab `Exercise` (`Latihan`) dengan filter aktif `UTBK SNBT`, **When** pengguna masuk dan kembali dari seluruh 5 sub-fitur menggunakan `<-` in-app maupun hardware `Back` Android serta menguji perpindahan filter `UTBK SNBT` ↔ `Segera`, **Then** (1) 100% aksi `Back` (5/5 in-app dan 5/5 hardware `Back`) mendarat tepat di hub `Latihan` dengan tab `Exercise` tetap aktif (0 lompatan ke `Home` / `BUG-24`), (2) men-tap opsi `Segera` tidak menyebabkan crash atau layar kosong permanen, dan (3) kembali ke `UTBK SNBT` memulihkan kelima kartu Exercise & progresnya dalam ≤2 detik. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### B. Detail Test Case — Risk-Based Testing (`TC-EXC-59` s.d. `TC-EXC-75`)

---

### TC-EXC-59 — Proteksi Bypass Entitlement & *Mid-Session Downgrade* pada `Paket Tryout PRO`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-59` |
| **Modul / Fitur** | Exercise — Full Tryout (`Paket Tryout PRO` Gating & Server Enforcement) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 32–36; Observasi Live Full Tryout (`Paket Tryout PRO` #1–#4 dengan ikon kunci `[Lock]`) |
| **Preconditions** | 1. Skenario A: Akun **Premium** berada di katalog `Exercise → Full Tryout` (paket `PRO` terbuka di cache UI), lalu langganan di-expire/downgrade menjadi **Free** di server.<br>2. Skenario B: Akun **Free** mencoba membuka langsung paket `Tryout UTBK-SNBT 2026 #1 (PRO)` melalui *deep link* atau request API dengan token sesi Free. |
| **Test Data** | Paket target: `Tryout UTBK-SNBT 2026 #1` (`PRO`, `160 soal`, `195 menit`); status entitlement server berubah `PREMIUM → FREE`. |
| **Test Steps** | 1. Pada Skenario A, setelah status server berubah menjadi `FREE`, langsung tap `Mulai Tryout` pada `Tryout UTBK-SNBT 2026 #1 (PRO)` tanpa me-refresh katalog terlebih dahulu.<br>2. Pada Skenario B, kirim/buka *deep link* langsung ke ID paket `PRO` menggunakan akun Free.<br>3. Amati respons API, perilaku UI, dan status ikon gembok pada katalog pasca penolakan. |
| **Expected Result** | 1. Server menolak inisiasi sesi ujian PRO dengan status otorisasi eksplisit (`403 Forbidden` / error entitlement) dan **tidak** mengirimkan payload soal PRO ke klien.<br>2. Aplikasi langsung menyinkronkan status akun ke `Free`, menampilkan modal/paywall Premium dengan pesan jelas (tanpa crash/blank screen), dan menampilkan kembali ikon `[Lock]` pada seluruh `Paket Tryout PRO`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun baru saja mengalami downgrade `PREMIUM → FREE` di server atau akun Free membuka *deep link* paket `PRO`, **When** pengguna mencoba memulai `Tryout UTBK-SNBT 2026 #1 (PRO)`, **Then** (1) backend mengembalikan `403`/penolakan entitlement dan `0` soal PRO dimuat di perangkat, (2) UI menampilkan modal paywall tanpa crash/ANR dan me-refresh status `[Lock]` di katalog dalam ≤3 detik, serta (3) jika pengecekan entitlement *timeout* (>10 detik) atau offline, sistem menerapkan *fail-closed* (tetap memblokir akses PRO dengan pesan gangguan koneksi + tombol `Coba Lagi`). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-60 — Penegakan *Server-Side* Kuota Free (`3x Mix`) & Lock `Blitz`/`Endless` PawPlay terhadap Manipulasi Klien

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-60` |
| **Modul / Fitur** | Exercise — PawPlay (Server-Side Quota & Mode Gating Integrity) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 53, 59; Observasi Live Exercise Hub (`PawPlay: Chill, Blitz, Endless`) |
| **Preconditions** | 1. Pengguna akun **Free** telah menghabiskan seluruh kuota `3/3` sesi Free mode `Chill (Mix)` pada periode berjalan. |
| **Test Data** | Akun Free yang sama diuji pasca: (a) *force-close* aplikasi, (b) *Clear Cache/Data* Android lalu login ulang, (c) login di real device kedua; percobaan buka `Chill Mix` sesi ke-4 serta mode `Blitz` & `Endless`. |
| **Test Steps** | 1. Pastikan sesi ke-4 `Chill (Mix)` serta mode `Blitz`/`Endless` terkunci paywall pada perangkat pertama.<br>2. Lakukan *force-close* + *Clear Cache/Storage* aplikasi di Android, lalu login kembali dengan akun Free yang sama dan masuk ke `Exercise → PawPlay`.<br>3. Login dengan akun Free yang sama di perangkat kedua dan coba jalankan `Chill (Mix)` sesi ke-4 serta mode `Blitz`/`Endless`.<br>4. Uji pula akses mode `Blitz` saat koneksi sangat lambat/putus (*timeout* >10 detik). |
| **Expected Result** | 1. Counter kuota `3/3` dan lock mode `Blitz`/`Endless` diambil dari server, sehingga tidak dapat di-reset melalui *Clear Cache*, instal ulang, atau ganti perangkat.<br>2. Sesi ke-4 `Chill (Mix)` dan mode `Blitz`/`Endless` tetap terkunci paywall pada semua skenario.<br>3. Saat jaringan gagal/timeout ketika mengecek kuota, aplikasi gagal secara aman (*fail-closed*) tanpa meloloskan pengguna ke sesi ujian. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Free sudah mencapai batas `3/3` sesi PawPlay `Chill (Mix)` di server, **When** pengguna melakukan *clear cache*/re-login atau berpindah ke device kedua lalu men-tap `Mulai` pada `Chill (Mix)`, `Blitz`, atau `Endless`, **Then** (1) seluruh percobaan mulai sesi ke-4 dan mode `Blitz`/`Endless` ditolak *server-side* & menampilkan paywall, (2) sisa kuota tetap terbaca `0` secara konsisten antar-perangkat, dan (3) pada kondisi *offline/timeout* (>10 detik), aplikasi memblokir mulai sesi (*fail-closed*) dan menampilkan pesan gagal koneksi + opsi `Coba Lagi`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-61 — Konsistensi Gating saat Downgrade Premium di Tengah Sesi Learning Center (`Video`, `Oyen AI`, `Drill Hard`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-61` |
| **Modul / Fitur** | Exercise — Learning Center (Mid-Session Entitlement Revocation) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-01` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 22–24; Observasi Live Learning Center (`7 Subtes`, `Catatan`, `Bookmark`, materi/video/soal) |
| **Preconditions** | 1. Akun **Premium** sedang berada di layar detail topik Learning Center (`UTBK SNBT`) dan baru saja menyimpan 1 `Catatan` & 1 `Bookmark`.<br>2. Status langganan akun diubah menjadi **Free (Expired)** di backend saat sesi masih terbuka. |
| **Test Data** | Aksi pasca downgrade: (1) putar **Video Pembelajaran Eksklusif**, (2) kirim prompt ke **Oyen AI**, (3) buka **Drill `Medium`/`Hard`**, (4) cek ulang `Catatan` & `Bookmark` yang sudah disimpan. |
| **Test Steps** | 1. Setelah status backend berubah menjadi `Free`, tanpa logout, tap pemutar **Video Pembelajaran Eksklusif**.<br>2. Tutup paywall, lalu coba akses **Oyen AI** dan **Drill `Hard`** pada topik yang sama.<br>3. Kembali ke layar utama Learning Center dan buka menu `Catatan` serta `Bookmark`. |
| **Expected Result** | 1. Ketiga fitur Premium (`Video`, `Oyen AI`, `Drill Hard`) segera menampilkan paywall/blokir akses secara konsisten tanpa crash atau memuat konten terkunci.<br>2. Data `Catatan`, `Bookmark`, dan progres mastery yang sudah diperoleh sebelumnya tetap aman dan dapat diakses kembali oleh pengguna. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Premium sedang membuka topik di `Exercise → Learning Center` lalu status langganannya berakhir di server, **When** pengguna mencoba membuka `Video Eksklusif`, `Oyen AI`, dan `Drill Hard`, **Then** (1) 3/3 permintaan fitur Premium diblokir (*fail-closed*) dengan modal paywall bersih (tidak ada stream video atau respons AI yang bocor), (2) 0 crash/ANR dan tidak terjadi *forced logout*, (3) seluruh `Catatan`, `Bookmark`, dan `% mastery` sebelumnya tetap utuh 100%, serta (4) jika validasi entitlement mengalami error jaringan (>10 detik), muncul pesan error jelas tanpa membuka konten terkunci. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-62 — Integritas State Confidence Check saat Pengubahan Jawaban (`A → B`) & *Rapid Double-Tap* Navigasi Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-62` |
| **Modul / Fitur** | Exercise — Mini Tryout (Confidence Check State Machine & Debounce) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-02` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 26; Observasi Live Mini Tryout (*"Tandai tingkat keyakinanmu (Confidence Check) di setiap soal"*) |
| **Preconditions** | 1. Pengguna sedang mengerjakan sesi aktif **Mini Tryout** (`10 Soal / 15 Menit`) pada soal #2 di real device Android. |
| **Test Data** | Soal #2: pilih opsi `A` + Confidence Check `Yakin`, lalu ubah ke opsi `B`; selanjutnya lakukan *rapid double-tap* (< 300 ms) pada tombol `Selanjutnya`. |
| **Test Steps** | 1. Pada soal #2, pilih jawaban `A` lalu tandai Confidence Check `Yakin`.<br>2. Sebelum pindah soal, ubah jawaban dari `A` menjadi `B` — amati apakah state Confidence Check tetap melekat secara tidak valid atau di-reset/meminta konfirmasi ulang.<br>3. Coba tekan `Selanjutnya` (atau *rapid double-tap* `Selanjutnya` dalam < 300 ms) setelah memilih Confidence Check untuk `B`.<br>4. Kembali ke soal #2 via navigasi nomor soal dan verifikasi pasangan `(jawaban, confidence)` yang tersimpan. |
| **Expected Result** | 1. Mengubah pilihan jawaban dari `A` ke `B` mereset/meminta validasi ulang Confidence Check sehingga pengguna tidak secara tidak sengaja mengirim keyakinan lama untuk jawaban baru.<br>2. *Rapid double-tap* pada tombol `Selanjutnya` memiliki *debounce*, hanya memajukan tepat 1 soal (`#2 → #3`) dan tidak melompati soal `#3` tanpa Confidence Check.<br>3. Pasangan data `(opsi B, confidence baru)` tersimpan persisten saat dicek ulang dan saat submit. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna pada soal #2 Mini Tryout telah memilih `Opsi A` + Confidence `Yakin`, **When** pengguna mengubah jawaban ke `Opsi B` lalu melakukan *rapid double-tap* (< 300 ms) pada `Selanjutnya`, **Then** (1) perubahan ke `Opsi B` mereset/mewajibkan konfirmasi ulang Confidence Check sebelum lanjut, (2) *rapid double-tap* memindahkan layar tepat ke soal `#3` (tidak pernah melompat ke `#4` atau meninggalkan soal `#3` dengan state korup), (3) payload submit menyimpan tepat pasangan `(Opsi B, confidence_baru)`, dan (4) jika terjadi *app backgrounding* sesaat pada dialog Confidence Check, state pilihan jawaban & prompt tetap utuh saat kembali. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-63 — Akurasi Kalibrasi Confidence Check vs Skor & Bebas *Stale Cache* pada Attempt Retry Beruntun

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-63` |
| **Modul / Fitur** | Exercise — Mini Tryout (Confidence Calibration & Retry Cache Isolation) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-02` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 25–29, 32; Observasi Live Mini Tryout (*"Bisa dikerjakan ulang kapan saja untuk latihan"*) |
| **Preconditions** | 1. Pengguna telah menyelesaikan Attempt #1 pada paket Mini Tryout harian dengan mayoritas jawaban salah berstatus `Yakin` (*overconfident*, akurasi ≤ 30%). |
| **Test Data** | Attempt #1: `2/10 benar` (banyak *overconfident*); Attempt #2 (retry langsung pada paket sama): `9/10 benar` dengan Confidence Check akurat (`Yakin` pada jawaban benar). |
| **Test Steps** | 1. Catat skor, ringkasan Confidence Check, dan rekomendasi pasca Attempt #1.<br>2. Tekan **Kerjakan Ulang (Retry)** untuk memulai Attempt #2 pada paket Mini Tryout yang sama.<br>3. Selesaikan Attempt #2 dengan `9/10` jawaban benar dan Confidence Check yang terkalibrasi baik, lalu tekan `Submit`.<br>4. Periksa layar hasil Attempt #2, lalu *force-close* aplikasi, buka ulang `Exercise → Mini Tryout`, dan cek kembali riwayat Attempt #1 vs Attempt #2. |
| **Expected Result** | 1. Layar hasil Attempt #2 langsung menampilkan metrik baru (`9/10 benar` & kalibrasi keyakinan tinggi), bukan data *stale cache* dari Attempt #1.<br>2. Riwayat Attempt #1 (`2/10`) dan Attempt #2 (`9/10`) tersimpan terpisah secara persisten tanpa saling menimpa setelah restart aplikasi. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna telah menyelesaikan Attempt #1 Mini Tryout (`2/10`, *overconfident*), **When** pengguna langsung melakukan Retry (Attempt #2) dengan hasil `9/10` terkalibrasi akurat lalu melakukan *force-close* & buka ulang, **Then** (1) layar hasil Attempt #2 menampilkan `9/10` dan indikator kalibrasi terbaru 100% sesuai Attempt #2 (0 data *stale* dari Attempt #1), (2) kedua attempt tercatat terpisah di riwayat pasca *restart*, dan (3) jika respons analisis/rekomendasi terlambat atau *timeout* (>10 detik), UI menampilkan state error/retry khusus bagian analisis tanpa menampilkan data Attempt #1 sebagai pengganti. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-64 — Akumulasi Penalti Skor & Anti-*Double Penalty* pada Siklus *Pause/Resume* Berulang di Full Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-64` |
| **Modul / Fitur** | Exercise — Full Tryout (Pause/Resume Score Penalty Integrity) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 41–42 (*Pause/Resume & Pengurangan Skor Full Tryout*); Observasi Live Full Tryout (`160 soal`, `195 menit`) |
| **Preconditions** | 1. Pengguna akun **Premium** (atau peserta `TO Akbar` saat jendela aktif) sedang menjalankan sesi Full Tryout. |
| **Test Data** | Siklus *pause → resume* volunter berulang: Pause #1 (pada subtes 1), Pause #2 (pada subtes 1, termasuk 1x *network hiccup* saat menekan `Lanjutkan`), dan Pause #3 (pada subtes 2). |
| **Test Steps** | 1. Pada subtes 1, tekan tombol **Pause/Jeda**, verifikasi dialog peringatan penalti skor, lalu konfirmasi **Pause** dan lakukan **Resume** (Pause #1).<br>2. Ulangi Pause #2; saat menekan **Resume**, simulasikan jeda jaringan singkat (`3–5 detik`) lalu pastikan retry resume berhasil.<br>3. Lakukan Pause #3 pada subtes 2, lalu selesaikan seluruh subtes hingga layar Final Result.<br>4. Verifikasi rincian skor mentah, jumlah pause tercatat, dan total penalti skor yang dikenakan. |
| **Expected Result** | 1. Setiap pause volunter menampilkan dialog peringatan pengurangan skor yang eksplisit sebelum dikonfirmasi.<br>2. Total penalti di Final Result tepat sesuai rumus PRD untuk `3x` pause volunter — tidak terjadi *double-penalty* pada Pause #2 akibat retry jaringan saat resume.<br>3. Tidak ada cara untuk melakukan pause berulang secara gratis tanpa pencatatan server. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna sedang mengerjakan Full Tryout aktif, **When** pengguna melakukan tepat 3 siklus pause volunter terkonfirmasi (termasuk 1 retry jaringan saat resume Pause #2) lalu men-submit ujian, **Then** (1) dialog konfirmasi penalti selalu muncul sebelum tiap pause aktif, (2) server mencatat tepat `pause_count = 3` (tidak pernah `4` akibat retry jaringan), (3) pengurangan skor akhir persis sesuai rumus PRD untuk 3x pause dan ditampilkan transparan di ringkasan hasil, serta (4) jika jaringan putus total saat menekan `Pause`, aksi pause dibatalkan/di-retry dengan aman tanpa mengurangi skor secara prematur. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-65 — Ketahanan Timer *Server-Authoritative* Full Tryout terhadap Manipulasi Jam Perangkat & *Airplane Mode*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-65` |
| **Modul / Fitur** | Exercise — Full Tryout (Anti-Cheat Timer Integrity) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 36, 41 (*Simulasi ujian lengkap sesuai standar asli — 195 menit*); Observasi Live Full Tryout |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock` + `Network Tools`: *Android Settings Date/Time Override*, *Airplane Mode* (`adb shell cmd connectivity airplane-mode enable`), & *Charles Proxy* / *mitmproxy* untuk memverifikasi *server-authoritative timer*. |
| **Preconditions** | 1. Pengguna akun **Premium** sedang menjalankan Full Tryout pada subtes aktif dengan sisa waktu mis. `10:00`. |
| **Test Data** | Manipulasi lokal real device Android: (a) matikan *Automatic Date & Time* lalu mundurkan jam perangkat `-30 menit`, (b) aktifkan *Airplane Mode* selama `2 menit`, lalu nyalakan kembali internet. |
| **Test Steps** | 1. Catat sisa waktu timer subtes aktif (`T₀ = 10:00`).<br>2. Buka pengaturan tanggal/waktu Android, mundurkan jam perangkat `-30 menit`, lalu kembali ke layar ujian Full Tryout.<br>3. Aktifkan *Airplane Mode* selama `2 menit` sambil tetap di layar ujian, lalu matikan *Airplane Mode* agar aplikasi tersinkron kembali dengan server.<br>4. Verifikasi apakah timer bertambah `+30 menit` atau berhenti selama *offline*, dan uji kondisi ketika sisa waktu server habis (`00:00`) saat *offline* lalu online kembali. |
| **Expected Result** | 1. Memundurkan jam perangkat **tidak** menambah sisa waktu ujian (`10:00` tidak menjadi `40:00`).<br>2. Setelah koneksi pulih dari *Airplane Mode* selama 2 menit, timer otomatis disinkronkan dengan *server timestamp* (`<= 08:00`, toleransi ≤3 detik).<br>3. Jika batas waktu server sudah terlampaui saat offline, aplikasi langsung memicu *auto-submit* / penguncian subtes begitu koneksi pulih dan menolak jawaban baru yang dikirim melewati *deadline* server. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada subtes Full Tryout dengan sisa waktu `T₀ = 10:00`, **When** jam perangkat dimundurkan `-30 menit` dan *Airplane Mode* diaktifkan selama `2 menit` lalu kembali online, **Then** (1) durasi ujian tidak pernah bertambah di atas sisa waktu server (deviasi ≤3 detik pasca sync), (2) tidak ada jawaban yang diterima server melewati *server deadline* (HTTP `400`/`409` → auto-submit aman), (3) jawaban yang sudah diisi sebelum *deadline* tetap tersimpan utuh, dan (4) aplikasi tidak crash atau menampilkan angka timer negatif (`-00:xx`). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-66 — Keadilan Penalti: Interupsi Involunter (OS Kill / Crash / Incoming Call) vs *Pause* Volunter

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-66` |
| **Modul / Fitur** | Exercise — Full Tryout (Involuntary Interruption Fairness & Auto-Save) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-03` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 41–42 (*Auto-save, Resume & Pause Penalty*); Observasi Live Full Tryout |
| **Preconditions** | 1. Pengguna akun **Premium** sedang mengerjakan Full Tryout (`pause_count = 0`) pada real device Android dengan 6 soal telah dijawab. |
| **Test Data** | Interupsi involunter: *low-memory OS kill* (atau *force-stop* sistem/panggilan masuk 15 detik), diikuti pembukaan kembali aplikasi dalam `< 60 detik`. |
| **Test Steps** | 1. Jawab 6 soal pada subtes aktif tanpa menekan tombol `Pause`.<br>2. Simulasikan interupsi involunter (*incoming call* 15 detik / OS menghentikan proses di background) lalu buka kembali aplikasi dalam < 60 detik.<br>3. Lanjutkan ujian dari titik pemulihan hingga subtes selesai dan submit final.<br>4. Periksa catatan `pause_count`, apakah dikenakan penalti pause volunter, dan kelengkapan 6 jawaban sebelum interupsi. |
| **Expected Result** | 1. Seluruh 6 jawaban yang diisi sebelum interupsi pulih 100% melalui *auto-save*.<br>2. Interupsi involunter tidak dikenakan *double-penalty* ataupun penalti yang tidak dikomunikasikan (atau mengikuti kebijakan toleransi PRD secara transparan).<br>3. Jika pemulihan state gagal akibat *timeout* jaringan (>10 detik), aplikasi menyediakan tombol `Coba Lagi` tanpa menandai ujian sebagai selesai kosong. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna mengerjakan Full Tryout dengan `pause_count = 0` dan 6 soal terjawab, **When** terjadi interupsi OS involunter (*incoming call* / *background kill*) dan pengguna membuka ulang aplikasi dalam < 60 detik, **Then** (1) 6/6 jawaban sebelum interupsi terpulihkan utuh, (2) status penalti transparan & tidak terjadi penalti ganda/palsu untuk interupsi involunter dalam jendela toleransi, (3) timer tetap sinkron *server-side*, dan (4) bila gagal memuat ulang sesi karena *offline/timeout* (>10 detik), tampil pesan retry jelas tanpa menutup atau menghapus attempt aktif. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-67 — Anti-*Race Condition* Sinkronisasi Mastery ke Learning Path dari Multi-Sumber Exercise

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-67` |
| **Modul / Fitur** | Exercise — Learning Center / Cross-Exercise Mastery Sync |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-04` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 22–27, 59–63 (*Mastery Sync ke Learning Path*); Observasi Live Learning Center (`7 Subtes`, progress bar `%` & `x/12 materi`) |
| **Preconditions** | 1. Akun uji (login pada 1 atau 2 perangkat) memiliki progres awal `Penalaran Umum = 0/12 materi (0%)` pada `Exercise → Learning Center`. |
| **Test Data** | 3 sumber Exercise pada subtes sama (`Penalaran Umum`) diselesaikan berdekatan (< 2 menit) atau hampir bersamaan dari 2 sesi paralel: (1) Drill Learning Center, (2) Mini Tryout, (3) PawPlay `Chill`. |
| **Test Steps** | 1. Selesaikan Drill topik `Penalaran Umum` di Learning Center dan catat persentase mastery baru (`M₁ > 0%`).<br>2. Segera selesaikan sesi Mini Tryout & sesi PawPlay pada subtes `Penalaran Umum` (atau submit hampir bersamaan dari 2 perangkat untuk simulasi *concurrent write*).<br>3. Buka kembali `Exercise → Learning Center` lalu lakukan *refresh* & restart aplikasi.<br>4. Verifikasi nilai akhir `x/12 materi`, persentase mastery subtes `Penalaran Umum`, serta respons payload sinkronisasi Learning Path di API. |
| **Expected Result** | 1. Pembaruan mastery dari multi-sumber diproses secara atomik di server sehingga tidak saling menimpa (*last-write-wins overwrite* mundur ke `0%`).<br>2. Progres `Penalaran Umum` di Learning Center & data sinkronisasi Learning Path mencerminkan agregasi seluruh sesi selesai secara konsisten. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun uji memiliki progres awal `Penalaran Umum = 0/12 materi (0%)`, **When** pengguna menyelesaikan Drill Learning Center, Mini Tryout, dan PawPlay pada subtes sama secara berdekatan/paralel, **Then** (1) nilai mastery & `x/12 materi` tidak pernah mengalami regresi/tertimpa kembali ke `0%`, (2) nilai akhir pada UI Learning Center cocok 100% dengan respons API sinkronisasi Learning Path pasca *restart*, dan (3) jika salah satu request sync mengalami konflik/timeout (>10 detik), sistem melakukan retry aman hingga konsisten tanpa menduplikasi progres materi. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-68 — Antrean *Offline* & Sinkronisasi Idempoten untuk Progres Drill, `Catatan`, dan `Bookmark`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-68` |
| **Modul / Fitur** | Exercise — Learning Center (Offline Resilience & Sync Queue) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-04` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 22–24, 69; Observasi Live Learning Center (`Catatan`, `Rumus`, `Bookmark`, progress `0/12 materi`) |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* atau *Android Network Link Conditioner* (100% packet loss sementara lalu pulihkan) untuk menguji *offline queue* & idempotensi. |
| **Preconditions** | 1. Pengguna telah membuka 1 materi Drill di `Exercise → Learning Center` saat online (soal sudah dimuat). |
| **Test Data** | Koneksi internet dimatikan tepat sebelum menekan `Selesai` Drill, menyimpan 1 `Catatan` (`"Catatan offline uji"`), dan men-tap `Bookmark` 1 soal; kemudian koneksi dinyalakan kembali. |
| **Test Steps** | 1. Jawab seluruh soal Drill yang telah dimuat, lalu matikan Wi-Fi & data seluler pada real device.<br>2. Tekan `Selesai` Drill, tambahkan 1 `Catatan`, dan tap `Bookmark` pada 1 soal.<br>3. Amati pesan error/indikator *offline* yang tampil (pastikan aplikasi tidak crash atau *stuck loading* >10 detik).<br>4. Nyalakan kembali koneksi internet, lakukan *retry* / sinkronisasi, lalu cek ulang Learning Center (`x/12 materi`, `Catatan`, `Bookmark`) pasca restart aplikasi. |
| **Expected Result** | 1. Saat offline, aplikasi memberikan pesan status jaringan yang jelas (≤10 detik) dan tidak membuang data catatan/jawaban secara diam-diam.<br>2. Pasca online & retry, progres Drill, 1 `Catatan`, dan 1 `Bookmark` tersinkron tepat 1 kali (idempoten, tidak tercipta 2 catatan/bookmark duplikat). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di akhir sesi Drill Learning Center lalu koneksi real device terputus total, **When** pengguna mencoba menyelesaikan Drill, menyimpan `Catatan`, dan `Bookmark` lalu menyambungkan internet kembali untuk *retry*, **Then** (1) tidak terjadi crash atau *infinite spinner* (>10 detik) saat offline, (2) data tidak hilang selama retry, (3) pasca online & sync hanya tersimpan tepat `1` hasil Drill, `1` `Catatan`, dan `1` `Bookmark` (0 duplikasi), serta (4) indikator mastery `x/12 materi` terupdate konsisten setelah restart. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-69 — Isolasi Ketat Ledger **Learning XP** vs **Battle Points (BP)** pada Semua Hasil Clash & Aktivitas Non-Clash

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-69` |
| **Modul / Fitur** | Exercise — Clash & Cross-Exercise (XP vs Battle Points Ledger Isolation) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-05` — `Critical (25)` |
| **Referensi PRD / Live** | PRD hlm. 49–50, 111; Observasi Live Clash (`0 BP`, `Menang: +50 XP & +25 BP`, `Kalah: +10 XP`) & Hub `Latihan` |
| **Preconditions** | 1. Catat saldo awal Learning XP (`XP₀`), progres Learning Path (indikator mastery di Exercise), dan saldo Battle Points (`BP₀` pada badge pojok kanan atas `Exercise → Clash`). |
| **Test Data** | 3 transaksi terpisah: (1) Clash **Menang** (`+50 XP`, `+25 BP`), (2) Clash **Kalah** (`+10 XP`, `+0 BP`), (3) Selesai 1 sesi **Mini Tryout / Learning Center Drill** (non-Clash). |
| **Test Steps** | 1. Selesaikan 1 pertandingan Clash hingga **Menang**; catat perubahan `XP₁` dan `BP₁` serta cek apakah progres materi Learning Center berubah.<br>2. Selesaikan 1 pertandingan Clash hingga **Kalah**; catat perubahan `XP₂` dan `BP₂`.<br>3. Selesaikan 1 sesi **Mini Tryout** atau **Drill Learning Center**; kembali ke `Exercise → Clash` dan catat perubahan `XP₃` dan `BP₃`. |
| **Expected Result** | 1. Kemenangan Clash menambah tepat `+50 XP` ke Learning XP dan `+25 BP` (+bonus streak bila ada) ke saldo `BP`; nilai `BP` **tidak** dikonversi atau ditambahkan ke Learning XP maupun progres Learning Path.<br>2. Kekalahan Clash menambah tepat `+10 XP` ke Learning XP dan `+0 BP` ke saldo `BP` (`BP₂ = BP₁`).<br>3. Aktivitas non-Clash (Mini Tryout / Drill) menambah Learning XP tanpa mengubah saldo `BP` (`BP₃ = BP₂`). |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun memiliki saldo awal `(XP₀, BP₀)` yang tercatat sebelum pengujian, **When** akun menyelesaikan Clash Menang, Clash Kalah, dan 1 sesi Mini Tryout/Drill secara berurutan, **Then** (1) pasca Clash Menang: `ΔXP == +50` dan `ΔBP == +25` (+bonus streak valid, tanpa mencampur ke XP), (2) pasca Clash Kalah: `ΔXP == +10` dan `ΔBP == 0`, (3) pasca Mini Tryout/Drill: `ΔXP > 0` dan `ΔBP == 0`, serta (4) kedua ledger tetap akurat pasca *force-close* dan jika terjadi error jaringan saat kredit reward, sistem menerapkan retry idempoten tanpa pengurangan/penambahan ganda. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-70 — Anti-Farming & Anti-Collusion pada Clash `Lawan Teman` (*Rematch* Berulang & *Instant Forfeit*)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-70` |
| **Modul / Fitur** | Exercise — Clash (`Lawan Teman` Anti-Abuse / Anti-Farming) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-05` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 47–50; Observasi Live Clash (`Lawan Teman`, `Menang: +50 XP & +25 BP`, `Kalah: +10 XP`, `Win Streak`) |
| **Preconditions** | 1. Dua akun uji saling terhubung melalui kode ruang/link **Lawan Teman** pada `Exercise → Clash`.<br>2. Saldo awal `XP`, `BP`, dan `Win Streak` kedua akun tercatat. |
| **Test Data** | Skenario A: Akun B langsung keluar/menyerah (*instant forfeit*) dalam `< 5 detik` tanpa menjawab soal. Skenario B: Akun A & B mengulang *rematch* berturut-turut (`>= 5x`) dalam `< 10 menit` untuk memanen `Win Streak` BP & `+10 XP` kalah. |
| **Test Steps** | 1. Buat room `Lawan Teman` dari Akun A dan gabung dari Akun B.<br>2. Segera setelah soal #1 muncul (< 5 detik), Akun B langsung keluar/forfeit tanpa menjawab; periksa apakah Akun A mendapat penuh `+50 XP / +25 BP / +1 Win Streak` dan apakah Akun B mendapat `+10 XP`.<br>3. Ulangi *rematch* Akun A vs Akun B berturut-turut sebanyak 5 kali dalam rentang waktu singkat dengan pola kekalahan disengaja.<br>4. Verifikasi apakah terdapat batas/cap reward anti-farming, *minimum engagement rule*, atau isolasi *Win Streak* untuk `Lawan Teman`. |
| **Expected Result** | 1. Pemain yang melakukan *instant forfeit* tanpa mengerjakan soal **tidak** menerima `+10 XP` (*completion reward* hanya untuk partisipasi sah).<br>2. Sistem membatasi/menolak farming XP, `BP`, atau `Win Streak` tanpa batas melalui *rematch* berulang antar-akun yang sama (atau membatasi bonus `Win Streak` hanya pada mode kompetitif/ambang batas valid sesuai aturan server).<br>3. Pesan informasi tampil jelas tanpa error UI saat batas/aturan anti-abuse aktif. |
| **Acceptance Criteria (Given/When/Then)** | **Given** Akun A dan Akun B bertanding di mode `Exercise → Clash → Lawan Teman`, **When** Akun B melakukan *instant forfeit* (< 5 detik, `0` soal dijawab) atau kedua akun mengulang *rematch* `>= 5x` berturut-turut secara kolusif, **Then** (1) Akun B yang *forfeit* dengan `0` jawaban menerima `0 XP` dan `0 BP`, (2) server mencegah eksploitatif *infinite BP/Win Streak farming* antar-pasangan akun identik sesuai kebijakan cap/validasi backend, (3) saldo `XP` & `BP` tetap sinkron antar-klien dan server, serta (4) tidak ada crash atau *hang* pada lobi `Oyen Clash Arena`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-71 — Ketahanan *Network Handoff* (Wi-Fi ↔ Seluler) & *Reconnect Timeout* (>10 Detik) di Tengah Clash

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-71` |
| **Modul / Fitur** | Exercise — Clash (Real-Time WebSocket/Network Resilience) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-06` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 47–50; Observasi Live Clash (`Lawan Acak`, `Ruang Publik`) |
| **Environment & Testability Tools** | `Network Tools`: Perpindahan jaringan fisik Wi-Fi ↔ 4G/5G + *Charles Proxy* / *Android Network Link Conditioner* (simulasi *packet drop* / *timeout* >10 detik). |
| **Preconditions** | 1. Real device Android sedang aktif dalam pertandingan Clash (soal ke-3) terhubung via Wi-Fi dengan data seluler 4G/5G siap aktif. |
| **Test Data** | Skenario A: Matikan Wi-Fi di tengah soal #3 agar perangkat berpindah (*handoff*) ke 4G/5G (< 5 detik). Skenario B: Aktifkan *Airplane Mode* selama `> 15 detik` di tengah pertandingan. |
| **Test Steps** | 1. Pada Skenario A, saat berada di soal #3 Clash, matikan Wi-Fi agar koneksi berpindah otomatis ke seluler 4G/5G.<br>2. Amati apakah koneksi real-time tersambung ulang, nomor soal & skor sementara sinkron dengan lawan, dan match dapat dilanjutkan hingga selesai.<br>3. Pada Skenario B (match baru), aktifkan *Airplane Mode* selama `> 15 detik` di tengah pertandingan, lalu nyalakan internet kembali.<br>4. Verifikasi penanganan *timeout* (>10 detik) dan status akhir match pada lobi Clash. |
| **Expected Result** | 1. Pada *handoff* Wi-Fi → 4G/5G (< 5 detik), sesi Clash tersambung ulang otomatis dalam ≤10 detik tanpa *desync* skor, duplikasi soal, atau crash.<br>2. Pada putus jaringan >15 detik, aplikasi keluar dari *loading/reconnecting* secara deterministik (tidak *infinite spinner*) dengan pesan koneksi terputus serta status match/reward yang konsisten dengan server. |
| **Acceptance Criteria (Given/When/Then)** | **Given** real device sedang menjalankan pertandingan Clash aktif di soal #3, **When** terjadi *network handoff* Wi-Fi → seluler (Skenario A) atau kehilangan koneksi >15 detik (Skenario B), **Then** (1) pada Skenario A koneksi pulih otomatis dalam ≤10 detik dengan skor & nomor soal 100% sinkron terhadap lawan, (2) pada Skenario B UI menampilkan status *reconnecting* lalu menghentikan percobaan secara *graceful* setelah batas timeout (>10 detik) dengan tombol kembali ke lobi Clash (0 *infinite loading* & 0 crash), dan (3) statistik `Menang`/`Kalah`/`BP` di lobi Clash sesuai persis dengan status akhir *server-side*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-72 — Idempotensi *Submit* Mini Tryout & Proteksi *Double-Credit* XP saat Koneksi Drop / *Timeout* (>10 Detik)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-72` |
| **Modul / Fitur** | Exercise — Mini Tryout (Submit Idempotency & Timeout Handling) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-06` — `Critical (20)` |
| **Referensi PRD / Live** | PRD hlm. 25–27; Observasi Live Mini Tryout (`10 Soal`, `15 Menit`) |
| **Environment & Testability Tools** | `Network & Concurrency Tools`: *Charles Proxy* / *mitmproxy* (inject *timeout* >10 detik pada endpoint submit Mini TO) untuk memverifikasi *idempotency key* & anti *double-credit*. |
| **Preconditions** | 1. Pengguna telah menyelesaikan seluruh 10 soal + Confidence Check pada Mini Tryout di real device.<br>2. Saldo awal XP (`XP₀`), streak (`S₀`), dan jumlah riwayat attempt Mini Tryout (`A₀`) tercatat. |
| **Test Data** | Simulasi *packet loss* / respons server lambat (`> 10 detik` timeout) tepat saat menekan tombol `Submit`, diikuti penekanan `Coba Lagi` sebanyak `2x` cepat saat koneksi kembali normal. |
| **Test Steps** | 1. Aktifkan *network throttling/drop* sesaat sebelum menekan tombol **Submit** pada soal #10 Mini Tryout.<br>2. Tekan **Submit** dan tunggu hingga batas *timeout* (>10 detik) terlewati.<br>3. Pulihkan koneksi internet, lalu tekan **Coba Lagi** (uji juga *double-tap* cepat pada `Coba Lagi`).<br>4. Setelah layar Result muncul, cek jumlah attempt tersimpan, saldo XP (`XP₁`), dan nilai streak (`S₁`). |
| **Expected Result** | 1. Saat *timeout* (>10 detik), tombol submit berhenti dari status *loading*, menampilkan pesan kegagalan koneksi jelas + tombol `Coba Lagi` tanpa menghapus 10 jawaban.<br>2. Penekanan `Coba Lagi` (meski 2x cepat) mengirim kunci idempotensi sesi yang sama sehingga server hanya menyimpan tepat `1` attempt baru (`A₀ + 1`) dan mengkreditkan tepat `1x` XP & streak (tidak *double-credit*). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna menekan `Submit` di akhir Mini Tryout saat koneksi mengalami *timeout* (>10 detik), **When** koneksi dipulihkan dan pengguna menekan `Coba Lagi` 2x secara cepat, **Then** (1) indikator *loading* timeout selesai dalam ≤12 detik dengan pesan error & opsi `Coba Lagi` yang fungsional, (2) 10/10 jawaban + Confidence Check tetap utuh, (3) backend mencatat tepat `A₀ + 1` attempt (0 duplikasi riwayat), dan (4) XP serta streak hanya bertambah tepat `1x` porsi sesuai aturan Mini Tryout. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-73 — Idempotensi Pendaftaran `TO Akbar` (`Daftar Gratis`) & Penanganan *Timeout*/Retry Upload Bukti

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-73` |
| **Modul / Fitur** | Exercise — TO Akbar (Registration Idempotency & Upload Timeout) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-06` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 35–36; Observasi Live Full Tryout (`TO AKBAR GRATIS SEGERA`, CTA `Daftar Gratis`, `500+ peserta terdaftar`) |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (throttle 3G / *timeout* >10 detik saat upload bukti TO Akbar) untuk menguji idempotensi pendaftaran. |
| **Preconditions** | 1. Akun uji berada di `Exercise → Full Tryout` dan belum terdaftar pada `Tryout Akbar UTBK-SNBT 2026 #1`. |
| **Test Data** | File gambar bukti syarat valid (`.jpg` < 2 MB); simulasi koneksi sangat lambat/putus (*timeout* >10 detik) saat upload bukti pendaftaran. |
| **Test Steps** | 1. Tap **Daftar Gratis** pada kartu `Tryout Akbar UTBK-SNBT 2026 #1` dan pilih file gambar bukti syarat yang valid.<br>2. Putuskan/perlambat jaringan tepat saat menekan tombol konfirmasi/upload bukti hingga melewati `10 detik`.<br>3. Amati apakah aplikasi menampilkan feedback *timeout* dengan opsi `Coba Lagi` dan `Batal` (tidak *stuck* di spinner).<br>4. Pulihkan internet, tekan `Coba Lagi` hingga sukses, lalu cek tab `Semua`, `Tersedia`, dan `Riwayat` (termasuk pasca *restart* aplikasi). |
| **Expected Result** | 1. Upload yang gagal/timeout menampilkan pesan error yang informatif beserta aksi `Coba Lagi`/`Batal` dalam ≤15 detik tanpa crash.<br>2. Retry pasca online menyelesaikan pendaftaran tepat 1 kali secara idempoten (tidak ada entri registrasi ganda) dan status `Terdaftar` konsisten di seluruh tab katalog. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna mengunggah bukti valid pada alur `Daftar Gratis` TO Akbar saat koneksi putus/*timeout* (>10 detik), **When** pengguna memulihkan koneksi dan menekan `Coba Lagi`, **Then** (1) proses upload gagal secara terkontrol (tidak *hang* permanen) dengan tombol `Coba Lagi`/`Batal` tampil jelas, (2) pasca retry hanya tercipta tepat `1` tiket/registrasi TO Akbar di server untuk akun tersebut, (3) tombol `Daftar Gratis` berubah konsisten menjadi status terdaftar lintas tab `Semua`/`Tersedia` setelah *restart*, dan (4) menekan `Batal` saat error mengembalikan pengguna ke katalog Full Tryout tanpa status menggantung (*pending*). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-74 — Ketahanan Timer `Blitz` & `Endless` Streak PawPlay terhadap *Backgrounding*, Panggilan Masuk & *Network Drop*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-74` |
| **Modul / Fitur** | Exercise — PawPlay (`Blitz` Timer & `Endless` Streak Real-Device Interruption) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-06` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 53, 56, 61; Observasi Live Exercise Hub (`PawPlay: Chill, Blitz, Endless`) |
| **Environment & Testability Tools** | `Network & Lifecycle Tools`: Simulasi panggilan masuk (`adb emu gsm call`) / *app backgrounding* + *Android Network Link Conditioner* untuk *network drop* di akhir sesi. |
| **Preconditions** | 1. Pengguna akun **Premium** berada di `Exercise → PawPlay` pada real device Android. |
| **Test Data** | Skenario A (`Blitz`): sedang mengerjakan dengan sisa waktu `> 20 detik`, lalu menerima panggilan masuk `15 detik`. Skenario B (`Endless`): mencapai `streak = 3`, lalu *app background* `15 detik` dan koneksi terputus saat mengakhiri sesi. |
| **Test Steps** | 1. Jalankan mode **Blitz**; saat timer berjalan, picu panggilan telepon masuk selama `15 detik` lalu kembali ke aplikasi.<br>2. Verifikasi apakah timer `Blitz` tetap berjalan akurat hingga tepat `00:00` (*auto-submit* normal, tidak membeku atau minus).<br>3. Jalankan mode **Endless** hingga mencapai `streak = 3`, lalu *background* aplikasi selama `15 detik` dan kembali ke aplikasi.<br>4. Verifikasi `streak = 3` tetap terjaga, lalu jawab 1 soal salah untuk mengakhiri sesi tepat saat Wi-Fi/seluler dimatikan; nyalakan kembali koneksi dan lakukan retry penyimpanan skor. |
| **Expected Result** | 1. Timer `Blitz` tidak membeku, tidak meloncat negatif (`-00:05`), dan tetap memicu *auto-submit* dengan benar saat mencapai `00:00`.<br>2. *Backgrounding* singkat pada mode `Endless` tidak mereset `streak = 3` secara tidak sah.<br>3. Jika perangkat *offline* saat akhir sesi, skor/streak terakhir tidak hilang dan tersimpan akurat begitu koneksi pulih & di-retry. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun Premium menjalankan sesi PawPlay `Blitz` atau `Endless` (`streak = 3`) di real device, **When** terjadi panggilan masuk/`15 detik` *backgrounding* dan *network drop* saat mengakhiri sesi, **Then** (1) timer `Blitz` selalu berada pada rentang `>= 00:00` dan berakhir otomatis di `00:00` tanpa *freeze*/crash, (2) *streak* `Endless` tetap `3` saat kembali dari background, (3) saat akhir sesi offline tampil pesan koneksi + tombol `Coba Lagi` dalam ≤10 detik, dan (4) pasca reconnect, Session Summary & skor tersimpan persis sesuai capaian sesi (`streak = 3`). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-EXC-75 — Idempotensi Kredit XP & *Comeback Reward* PawPlay serta Isolasi Total dari Saldo `Battle Points (BP)`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-EXC-75` |
| **Modul / Fitur** | Exercise — PawPlay (Reward Idempotency & XP vs BP Ledger Isolation) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-EX-05` — `High (16)` |
| **Referensi PRD / Live** | PRD hlm. 59–62, 111; Observasi Live Clash (`0 BP`) & Exercise Hub (`PawPlay`) |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (ulang/delay respons submit PawPlay >10 detik) untuk memverifikasi idempotensi XP & isolasi BP. |
| **Preconditions** | 1. Pengguna memiliki 1 kompetensi lemah pada Mistake Review PawPlay yang memenuhi syarat memicu **Comeback Reward** jika akurasi meningkat.<br>2. Catat saldo awal Learning XP (`XP₀`) dan saldo Battle Points (`BP₀` pada `Exercise → Clash`). |
| **Test Data** | Sesi perbaikan kompetensi PawPlay dengan peningkatan akurasi signifikan (mis. `40% → 100%`) disertai simulasi *timeout* (>10 detik) tepat saat menyimpan hasil & 2x tap `Coba Lagi` setelah online. |
| **Test Steps** | 1. Mulai sesi perbaikan kompetensi dari Mistake Review PawPlay dan jawab seluruh soal benar (`100%`).<br>2. Putuskan koneksi sesaat sebelum submit akhir hingga muncul pesan gagal/timeout.<br>3. Pulihkan koneksi dan tekan `Coba Lagi` 2x cepat hingga Session Summary + notifikasi **Comeback Reward** tampil.<br>4. Cek pertambahan saldo Learning XP (`XP₁ - XP₀`), jumlah entri achievement/Comeback Reward, lalu buka `Exercise → Clash` untuk memeriksa saldo `BP₁`. |
| **Expected Result** | 1. Retry submit pasca *timeout* bersifat idempoten: hanya mengkreditkan tepat `1x` XP latihan dan tepat `1x` **Comeback Reward** (tidak dikreditkan ganda).<br>2. Aktivitas & bonus PawPlay **tidak pernah** mengubah saldo `Battle Points (BP)` Clash (`BP₁ == BP₀`). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna memenuhi syarat **Comeback Reward** pada sesi PawPlay dengan saldo awal `(XP₀, BP₀)`, **When** submit akhir mengalami *timeout* (>10 detik) lalu pengguna menekan `Coba Lagi` 2x cepat setelah koneksi pulih, **Then** (1) pesan error jaringan tampil dalam ≤10 detik tanpa crash, (2) backend mengkreditkan tepat `1x` XP PawPlay dan `1x` Comeback Reward (0 duplikasi reward/achievement), (3) saldo `BP` pada `Exercise → Clash` tetap `BP₁ == BP₀` (`ΔBP == 0`), dan (4) seluruh data konsisten setelah aplikasi di-restart. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |
