# Test Case — Oyen Tembus PTN (All Features — Single Source of Truth)

| Atribut | Detail |
| :--- | :--- |
| **Produk & Build** | Oyen Tembus PTN (`ai.oyentembusptn.app`, `v1.0.0` / `versionCode=7` \| Repo Commit `287bbc8` \| Updated `2026-12-29`) |
| **Perangkat & OS Uji** | Redmi Note 12 Pro (`Android 14` — QA Manual) & Realme 5 Pro / `RMX1971` (`mobile-mcp` Live Execution) |
| **Cakupan Modul** | 1. **Onboarding, Login & Sign Up — RBT & UCJ** (`TC-LOG`, `TC-SGN`, `TC-ONB` — 44 TC)<br>2. **Exercise — Functional, RBT & UCJ** (`TC-EXC` — 75 TC)<br>3. **Premium — Functional, RBT & UCJ** (`TC-PRM` — 50 TC)<br>4. **Homepage & Learning Path — Manual Black Box** (`TC-001` – `TC-052` — 52 TC)<br>5. **Insight & PTN Insight — Manual Black Box** (`TC-053` – `TC-122` — 70 TC)<br>6. **Lainnya — Manual Black Box** (`TC-123` – `TC-139` — 17 TC) |
| **Fokus Pengujian** | Risk-Based Testing (RBT), User Critical Journey (UCJ), Manual Black Box Testing (Functional, UI, Navigation, Exploratory), Access Control, Monetization, Entitlement Gating, Scoring & Resilience — Positive, Negative, Boundary & Edge Case |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0, Dokumentasi Manual QA (Redmi Note 12 Pro / Android 14), & Observasi/Eksekusi Live `mobile-mcp` |
| **Total Test Case** | **324 Test Case** (`169 TC` Onboarding/Exercise/Premium + `139 TC` Homepage/Insight/Lainnya — seluruhnya terkonsolidasi dalam 1 file tunggal) |
| **Progres Eksekusi Keseluruhan** | **154 Pass** \| **12 Fail** \| **6 Partial** \| **21 Evidence Attached** *(Pending Video Triage)* \| **3 In Progress** \| **112 Not Executed / Not Run** |
| **Relasi Dokumen Bug** | [BUG_REPORT_OYEN_TEMBUS_PTN.md](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md) (`BUG-01` s.d. `BUG-32`) & [Bagian 7 — Defect Traceability & Release Governance](#bagian-7--defect-traceability-release-governance--non-functional-checklist) |
| **Status Dokumen** | Consolidated Single-File Master (Standardized RBT, AC Given/When/Then, & Testability Ready) |

---

## Ringkasan Eksekutif per Modul

| No | Modul | Kode TC | Total | Pass | Fail | Partial | Evidence Attached *(Pending Video Triage)* | In Progress | Not Executed / Not Run |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | [Onboarding, Login & Sign Up (RBT & UCJ)](#bagian-1--modul-onboarding-login--sign-up) | `TC-LOG`, `TC-SGN`, `TC-ONB` | **44** | 11 | 7 | 0 | 1 | 0 | 25 |
| 2 | [Exercise (Functional, RBT & UCJ)](#bagian-2--modul-exercise) | `TC-EXC` | **75** | 4 | 2 | 2 | 12 | 0 | 55 |
| 3 | [Premium (Functional, RBT & UCJ)](#bagian-3--modul-premium) | `TC-PRM` | **50** | 5 | 2 | 4 | 8 | 0 | 31 |
| 4 | [Homepage & Learning Path (Black Box)](#bagian-4--modul-homepage--learning-path) | `TC-001` – `TC-052` | **52** | 48 | 1 | 0 | 0 | 3 | 0 |
| 5 | [Insight & PTN Insight (Black Box)](#bagian-5--modul-insight--ptn-insight) | `TC-053` – `TC-122` | **70** | 69 | 0 | 0 | 0 | 0 | 1 |
| 6 | [Lainnya (Black Box)](#bagian-6--modul-lainnya) | `TC-123` – `TC-139` | **17** | 17 | 0 | 0 | 0 | 0 | 0 |
| | **Total Keseluruhan** | | **308** | **154** | **12** | **6** | **21** | **3** | **112** |

---

## Panduan Prioritas Eksekusi Smoke / Critical Backlog (P0 — Risk Score 20–25)

Apabila *timeline* rilis ketat, eksekusi dan penutupan status diprioritaskan pada kelompok **P0 (`Critical 20–25`)** berikut terlebih dahulu:

| Gelombang | Fokus Utama | Daftar TC Prioritas | Prasyarat Environment / Tools |
| :---: | :--- | :--- | :--- |
| **P0-1** | **Video Triage (Tutup 21 `Evidence Attached` tersisa)** | `TC-SGN-16`; `TC-EXC-01`–`04`, `06`–`10`, `14`, `31`–`32`; `TC-PRM-04`–`06`, `11`–`12`, `20`, `23`, `26` | Pemutaran ulang 21 file `.mp4` pada folder `./evidence/` untuk menetapkan status final `Pass`/`Fail`/`Partial` |
| **P0-2** | **Onboarding Critical (Skill Scan Timer, Regresi `BUG-01`, Auth-Last)** | `TC-SGN-24` (`BUG-01`), `TC-ONB-01`–`03`, `TC-ONB-07`, `TC-ONB-09`–`11` (timer Skill Scan), `TC-ONB-12`–`14`, `TC-ONB-19`–`20` | Real device Android + akun Gmail fresh; *Network Link Conditioner* / *Charles Proxy* |
| **P0-3** | **Exercise Critical (Gating PRO, Timer Server-Authoritative, Ledger XP/BP)** | `TC-EXC-59`, `TC-EXC-60`, `TC-EXC-64`, `TC-EXC-65`, `TC-EXC-69`, `TC-EXC-53`–`54`, `TC-EXC-61`–`62`, `TC-EXC-66`–`67`, `TC-EXC-70`–`72`, `TC-EXC-13` *(lengkapi Learning Center/Mini TO/Full TO)* | `Staging / Mock Clock` + *Charles Proxy* / *mitmproxy* (`timeout >10 dtk`) + 2 perangkat uji |
| **P0-4** | **Premium Critical (Anti Double-Claim, Atomic Spin, Play Billing)** | `TC-PRM-09` *(rekam bukti negatif terpisah)*, `TC-PRM-30`–`32`, `TC-PRM-36`–`45`, `TC-PRM-50` | `Staging / Mock Clock` + Google Play Billing *License Tester* + *Charles Proxy* / *Burp Repeater* (`<500 ms`) |

---

## Bagian 1 — Modul Onboarding, Login & Sign Up

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN (`ai.oyentembusptn.app`) |
| **Modul Pengujian** | Login (`TC-LOG`), Sign Up / Onboarding (`TC-SGN`) & Onboarding UCJ + RBT (`TC-ONB`) |
| **Pendekatan Pengujian** | **Risk-Based Testing (RBT) & User Critical Journey (UCJ)** — `Likelihood (1–5) × Impact (1–5) = Risk Score (1–25)` mencakup Positive, Negative, **Boundary**, **Edge Case**, **UCJ**, dan **RBT** |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§4.2–§4.4, §5.1–§5.9, HOME §2 & §4.1–§4.5), Daftar TC Manual QA, & Observasi/Eksekusi Live `mobile-mcp` (`slsabilatami10@gmail.com`) |
| **Total Test Case** | **44 Test Case** (`3 TC Login` + `21 TC Sign Up / Onboarding` + `20 TC Onboarding UCJ & RBT` — `6 Positive` \| `9 Negative` \| `4 Boundary` \| `5 Edge Case` \| `8 User Critical Journey` \| `12 Risk-Based Testing`) |
| **Progres Eksekusi** | **11 Pass** \| **7 Fail** \| **1 Evidence Attached** *(Pending Video Triage: `TC-SGN-16`)* \| **25 Not Executed** (`TC-SGN-20`, `TC-SGN-22`, `TC-SGN-23`, `TC-SGN-24`, `TC-SGN-27`, `TC-ONB-01` s.d. `TC-ONB-20`) |
| **Relasi Bug Eksisting** | [BUG-01](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-01) (Blocker setelah Skill Scan), [BUG-05](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-05) / `BUG-30` (Tahun kelulusan terbatas), `BUG-32` (Onboarding defect), & temuan live `mobile-mcp` (duplikasi PTN, unselect ujian utama, inkonsistensi hari belajar, timer Skill Scan *leak* di balik modal & `00:00` *stall*) |
| **Status Dokumen** | In Progress (Consolidated Single-Source RBT & UCJ) |

---

## 1.0 Risk Assessment & Risk Register (Risk-Based Testing)

### Skala Penilaian Risiko & Kedalaman Pengujian (*Test Depth*)

| Risk Score (`L × I`) | Risk Level | Urutan Eksekusi | Kedalaman Pengujian (*Test Depth*) |
| :---: | :---: | :---: | :--- |
| **20 – 25** | `Critical` | **P0 (Wajib Pertama)** | *Exhaustive*: Positive + Negative + Boundary + Edge Case + Recovery/Resilience |
| **12 – 19** | `High` | **P1 (Prioritas Tinggi)** | *Thorough*: Positive + Negative + Boundary / Edge Case |
| **6 – 11** | `Medium` | **P2 (Standar)** | *Standard*: Positive + Negative / Boundary terpilih |
| **1 – 5** | `Low` | **P3 (Smoke)** | *Lightweight*: Verifikasi *happy path* / *smoke check* |

### Risk Register — Modul Onboarding, Login & Sign Up

| Risk ID | Area / Fitur | Deskripsi Risiko Produk & Teknis | Likelihood (1–5) | Impact (1–5) | Risk Score | Risk Level | Pemetaan TC |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `RISK-OB-01` | Skill Scan & Aktivasi Akun | Pengguna baru terblokir (*stuck*) setelah menyelesaikan Skill Scan, gagal masuk Beranda pasca-registrasi (`BUG-01`), atau mengalami error pada alur hybrid/pembatalan tengah Skill Scan. | 5 | 5 | **25** | `Critical` | `TC-SGN-02`, `TC-SGN-24`, `TC-ONB-01`, `TC-ONB-03`, `TC-ONB-07` |
| `RISK-OB-02` | Autentikasi *Auth-Last* & Persistensi Rencana | Kegagalan Google-only SSO, kehilangan data Step 2–8 saat batal/error OAuth di Step 9, tabrakan akun Google eksisting, perangkat tanpa akun Google/offline, atau *re-entry loop* pasca registrasi. | 4 | 5 | **20** | `Critical` | `TC-LOG-01`, `TC-LOG-02`, `TC-LOG-03`, `TC-SGN-17`, `TC-ONB-02`, `TC-ONB-06`, `TC-ONB-08`, `TC-ONB-12`, `TC-ONB-13`, `TC-ONB-14`, `TC-ONB-20` |
| `RISK-OB-03` | Integritas Data Nama, PTN, Jurusan & Sekolah | Input fiktif/simbol/karakter ekstrem lolos melalui field *free-text* atau fallback `Pakai "..."`, *mismatch* jurusan–kampus (`ITB — Kedokteran`), jurusan tidak ter-reset saat ganti kampus, atau duplikasi PTN 1 = PTN 2. | 5 | 4 | **20** | `Critical` | `TC-SGN-04`, `TC-SGN-09`, `TC-SGN-10`, `TC-SGN-23`, `TC-SGN-25` |
| `RISK-OB-11` | Integritas Timer & Data Diagnostik Skill Scan | Timer Skill Scan terus berjalan di latar belakang saat modal keluar terbuka (`00:54` → `00:26`), berhenti di `00:00` tanpa *auto-advance*/lock, ketidaksesuaian klaim *"Hanya 5 menit"* vs `7 × 01:00`, dan risiko pencemaran jawaban parsial. | 5 | 4 | **20** | `Critical` | `TC-ONB-09`, `TC-ONB-10`, `TC-ONB-11`, `TC-ONB-19` |
| `RISK-OB-04` | Personalisasi Kurikulum, Gap Year & Stale State | Rencana belajar gagal membedakan jenis ujian (`UTBK SNBT`, `Ujian Mandiri`, `Kedinasan`, `TKA`), tingkat kemampuan (`Expert` vs `Non-Expert`), status Gap Year, atau membawa *stale state* saat ganti ujian di Step 3 setelah Step 6. | 4 | 4 | **16** | `High` | `TC-SGN-15`, `TC-SGN-16`, `TC-ONB-04`, `TC-ONB-16` |
| `RISK-OB-05` | Resilience, Lifecycle & Navigation Guard | Koneksi *offline/timeout*, *OS force-close*, kunci layar saat Skill Scan, navigasi mundur lintas tahap, *hardware Back* Android di tengah kuis, atau *rapid-tap* tombol **Lanjut** menyebabkan hilang data, lompatan soal, atau duplikasi. | 4 | 4 | **16** | `High` | `TC-SGN-27`, `TC-ONB-05`, `TC-ONB-15`, `TC-ONB-17`, `TC-ONB-18` |
| `RISK-OB-06` | Sinkronisasi Jadwal Belajar | Jumlah hari belajar yang dipilih saat onboarding (`4 hari`) tidak sinkron di layar Perkiraan Skor (*"Senin–Jumat"*), Beranda awal (*"1 dari 3"*), dan pasca-login ulang (*"1 dari 5"*). | 5 | 3 | **15** | `High` | `TC-SGN-26` |
| `RISK-OB-07` | Mandatory Personal Info & Tahun Lulus | Field wajib Asal Sekolah/Tahun Lulus dapat dilewati (*Lewati dulu*) dan opsi Tahun Lulus usang/terbatas (`BUG-05`/`BUG-30`), merusak segmentasi angkatan peserta UTBK. | 5 | 3 | **15** | `High` | `TC-SGN-05`, `TC-SGN-20` |
| `RISK-OB-08` | Validasi Wajib & Batas Jadwal | Form wajib (tujuan ujian, preferensi belajar, rencana pembelajaran) dapat di-skip, ujian utama dapat di-unselect, atau pengguna bisa memilih `0 hari` belajar. | 3 | 4 | **12** | `High` | `TC-SGN-07`, `TC-SGN-13`, `TC-SGN-14`, `TC-SGN-21` |
| `RISK-OB-09` | Boundary Target Skor UTBK | Nilai batas ekstrem slider target skor UTBK (`200` / `1000`) gagal melakukan *clamping*, merender kategori, atau memicu error kalkulasi rencana. | 3 | 3 | **9** | `Medium` | `TC-SGN-22` |
| `RISK-OB-10` | Alur Opsional (Skip Skill Scan & 7 Soal) | Pengguna yang memilih melewati Skill Scan atau menolak 7 soal lanjutan mengalami *dead-end*, error diagnostik kosong, atau tidak mendapat Learning Path standar. | 2 | 4 | **8** | `Medium` | `TC-SGN-18`, `TC-SGN-19` |

### Catatan Pemangkasan TC *(RBT & Critical Journey Pruning)*

Sebanyak **6 TC lama dihapus** agar suite Onboarding fokus pada risiko tinggi tanpa duplikasi:
- `TC-SGN-01` *(Register email valid)* → Redundan dengan E2E `TC-SGN-02` & `TC-SGN-17` (build produksi menggunakan Google Sign-In di akhir rencana, bukan form email+password terpisah).
- `TC-SGN-03` *(Asal sekolah valid)* & `TC-SGN-08` *(PTN & jurusan valid)* → Terlalu granular untuk *happy path* 1 field yang sudah otomatis diuji dalam E2E `TC-SGN-02` & `TC-SGN-17`.
- `TC-SGN-06` *(Field kosong tahun kelulusan)* → Duplikat risiko & layar dengan `TC-SGN-05`; dikonsolidasikan langsung ke `TC-SGN-05`.
- `TC-SGN-11` *(Field kosong PTN/Jurusan/Sekolah)* → Kontradiktif dengan `TC-SGN-05` dan tumpang tindih dengan validasi wajib `TC-SGN-05`, `TC-SGN-13`, `TC-SGN-14`.
- `TC-SGN-12` *(Ubah PTN pasca-registrasi)* → Di luar *Onboarding Critical Journey* (cakupan modul Homepage/Lainnya).

---

## 1.1 Ringkasan Daftar Test Case (Risk-Based Test Suite Matrix)

### A. Login & Autentikasi (3 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Judul Test Case | Tipe | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-LOG-01` | `RISK-OB-02` | `Critical (20)` | Berhasil login dengan akun Gmail yang pernah terdaftar *(terverifikasi live `slsabilatami10@gmail.com`)* | Positive | §4.2, §4.4 (hlm. 4–5) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-LOG-02` | `RISK-OB-02` | `Critical (20)` | Akun tidak berhasil login / tidak masuk Beranda dengan akun yang belum terdaftar atau belum punya rencana | Negative | §4.4 (hlm. 5) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-LOG-03` | `RISK-OB-02` | `Critical (20)` | Pembatalan dialog Google Account Picker (*Cancel/Back*) & navigasi mundur dari modal *"Akun ini belum punya rencana"* | **Edge Case** | §4.2, §4.4 (hlm. 4–5) | `Pass` | `2026-12-29` | QA Live (MCP) | - |

### B. Sign Up & Onboarding — Core Positive & Negative (13 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-SGN-02` | `RISK-OB-01` | `Critical (25)` | E2E Onboarding | User menyelesaikan seluruh alur onboarding & registrasi Google hingga masuk Beranda | Positive | §4.3, §5, §3.1 (hlm. 3–9) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-04` | `RISK-OB-03` | `Critical (20)` | Personal Info | User tidak dapat memasukkan asal sekolah yang tidak valid / simbol | Negative | §5.1 (hlm. 5) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-01` |
| `TC-SGN-05` | `RISK-OB-07` | `High (15)` | Personal Info | Pengisian wajib pada field Asal Sekolah & Tahun Kelulusan *(konsolidasi eks `TC-SGN-06`)* | Negative | §5.1 (hlm. 5) | `Fail` | `2026-12-29` | QA Live (MCP) | `BUG-05`/`BUG-30` |
| `TC-SGN-07` | `RISK-OB-08` | `High (12)` | Exam Goal | Dapat memilih lebih dari 1 tujuan seleksi (*multi-select*) | Positive | §5.2 (hlm. 5) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-09` | `RISK-OB-03` | `Critical (20)` | Target University | User tidak dapat memasukkan nama universitas & jurusan yang tidak valid / fiktif | Negative | §5.3 (hlm. 5–6) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-02` |
| `TC-SGN-10` | `RISK-OB-03` | `Critical (20)` | Target University | Tidak terdapat *mismatch* jurusan–universitas (`ITB — Kedokteran`) & reset jurusan otomatis saat mengganti universitas (`ITB → UI`) | Negative | §5.3 (hlm. 5–6) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-03` |
| `TC-SGN-13` | `RISK-OB-08` | `High (12)` | Study Preferences | Penolakan kelanjutan pada Study Preferences yang belum lengkap (metode, durasi, kekhawatiran) | Negative | §5.4 (hlm. 6) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-14` | `RISK-OB-08` | `High (12)` | Rencana Belajar | User tidak dapat men-skip penyusunan rencana pembelajaran wajib | Negative | §5.1–§5.4 (hlm. 5–6) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-15` | `RISK-OB-04` | `High (16)` | Rencana Belajar | Akun membedakan rencana pembelajaran antara ujian TKA, SNBT, Ujian Mandiri, dan Kedinasan | Positive | §5.2, HOME §2 (hlm. 5, 10) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-04` |
| `TC-SGN-16` | `RISK-OB-04` | `High (16)` | Rencana Belajar | Verifikasi perbedaan rencana pembelajaran antara level Expert dan Non-Expert *(tidak sama saja)* | Negative | HOME §2, §4.2 (hlm. 11, 13) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-SGN-17` | `RISK-OB-02` | `Critical (20)` | Rencana Belajar | Rencana belajar tersimpan persisten setelah registrasi & tetap utuh pasca logout–login ulang | Positive | §4.3, §5.4, HOME §4 (hlm. 4–6, 13) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-18` | `RISK-OB-10` | `Medium (8)` | Skill Scan | Dapat melewati (*skip*) Oyen Skill Scan dan memperoleh Learning Path standar | Positive | §5.5, HOME §4.1 (hlm. 6, 13) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-19` | `RISK-OB-10` | `Medium (8)` | Diagnostic | Penolakan untuk mengerjakan 7 soal lanjutan ketika onboarding (*Lewati dulu*) | Negative | §5.5–§5.6, HOME §4.1 (hlm. 6, 13) | `Pass` | `2026-12-29` | QA Live (MCP) | - |

### C. Sign Up & Onboarding — Boundary Cases (4 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-SGN-20` | `RISK-OB-07` | `High (15)` | Personal Info | Batas rentang Tahun Kelulusan (`2024–2028`) & sinkronisasi dinamis per status pendidikan (`Kelas 10/11/12/Gap Year`, regresi `BUG-05`/`BUG-30`) | **Boundary** | §5.1 (hlm. 5) | `Not Executed` | `-` | `-` | `BUG-05`/`BUG-30` |
| `TC-SGN-21` | `RISK-OB-08` | `High (12)` | Study Preferences | Batas minimum (`0 → 1 hari` terkunci) & maksimum (`7 hari`) pada pemilihan Hari Belajar | **Boundary** | §5.4 (hlm. 6) | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-SGN-22` | `RISK-OB-09` | `Medium (9)` | Study Preferences | Batas minimum (`200`), titik tengah (`500`), default (`580`), dan maksimum (`1000`) slider Target Skor UTBK | **Boundary** | §5.4, HOME §2 (hlm. 6, 10) | `Not Executed` | `-` | `-` | - |
| `TC-SGN-23` | `RISK-OB-03` | `Critical (20)` | Input Validation | Batas panjang karakter (`0`, `1`, spasi saja, `255+` char), emoji, & payload karakter khusus/injection pada custom input `Pakai "..."` | **Boundary** | §5.1, §5.3 (hlm. 5–6) | `Not Executed` | `-` | `-` | - |

### D. Sign Up & Onboarding — Edge Cases (4 Test Case Tambahan; Total 5 Edge Case termasuk `TC-LOG-03`)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-SGN-24` | `RISK-OB-01` | `Critical (25)` | Skill Scan | Penyelesaian penuh Oyen Skill Scan saat registrasi hingga masuk Beranda *(regresi blocker `BUG-01`)* | **Edge Case** | §5.5–§5.6 (hlm. 6) | `Not Executed` | `-` | `-` | `BUG-01` |
| `TC-SGN-25` | `RISK-OB-03` | `Critical (20)` | Target & Exam Integrity | Duplikasi PTN Pilihan 1 = Pilihan 2 via bypass `Pakai "..."` & pembatalan paksa ujian utama (`UTBK-SNBT`) di layar ujian tambahan | **Edge Case** | §5.2–§5.3 (hlm. 5–6) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-05` |
| `TC-SGN-26` | `RISK-OB-06` | `High (15)` | Data Sync | Konsistensi jumlah hari belajar (`4 hari`) pada layar Perkiraan Skor, Beranda awal, dan pasca logout–login ulang | **Edge Case** | §5.4, HOME §4 (hlm. 6, 13) | `Fail` | `2026-12-29` | QA Live (MCP) | `DEF-OB-06` |
| `TC-SGN-27` | `RISK-OB-05` | `High (16)` | Network & Submit Resilience | Ketahanan *offline/timeout* (>10 detik) saat simpan rencana & idempotensi submit akhir *(lifecycle/force-close di `TC-ONB-15`, rapid-tap kuis di `TC-ONB-18`)* | **Edge Case** | §4.3, §5.1–§5.7 (hlm. 4–7) | `Not Executed` | `-` | `-` | - |

### E. Onboarding — User Critical Journey Tambahan (8 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Pendekatan | Ref. PRD / Observasi Live | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-ONB-01` | `RISK-OB-01` | `Critical (25)` | End-to-End Golden Path | Penyelesaian penuh Onboarding dengan Skill Scan (7 soal) & Asesmen Matematika Dasar (7 soal) hingga masuk Beranda | **UCJ** | §4.3, §5.1–§5.6, Step 1–9 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-02` | `RISK-OB-02` | `Critical (20)` | End-to-End Fast-Track | Penyelesaian Onboarding jalur cepat (melewati Skill Scan & Matematika Dasar) hingga pendaftaran Google SSO & masuk Beranda | **UCJ** | §4.3, §5.1–§5.6, HOME §4.1 | `Not Executed` | `-` | `-` | - |
| `TC-ONB-03` | `RISK-OB-01` | `Critical (25)` | Hybrid Diagnostic Path | Penyelesaian Onboarding dengan mengerjakan salah satu asesmen (Skill Scan saja atau Matematika Dasar saja) hingga Beranda | **UCJ** | §5.5–§5.6, Step 7–9 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-04` | `RISK-OB-04` | `High (16)` | Gap Year & Multi-Ujian | Alur pengguna `Sudah Lulus (Gap Year)` dengan multi-tujuan ujian & penyesuaian label dinamis pada Step 6 | **UCJ** | §5.1–§5.2, Step 2, 3 & 6 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-05` | `RISK-OB-05` | `High (16)` | Back Traversal & Edit | Navigasi mundur lintas tahap Onboarding (Step 9/7 → Step 2) dan persistensi serta propagasi perubahan data input | **UCJ** | §5.1–§5.5, Step 2–9 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-06` | `RISK-OB-02` | `Critical (20)` | Returning User Shortcut | Alur pengguna eksisting melalui CTA **"Saya sudah punya akun"** di Welcome Screen langsung ke Beranda tanpa Onboarding ulang | **UCJ** | §4.2, §4.4, Welcome & Modal Login Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-07` | `RISK-OB-01` | `Critical (25)` | Mid-Skill Scan Exit | Pengguna keluar di tengah Skill Scan melalui modal **"Keluar & Lewati"** lalu melanjutkan Step 8–9 hingga Beranda | **UCJ** | §5.5, HOME §4.1, Modal Exit Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-08` | `RISK-OB-02` | `Critical (20)` | Legal Consent Flow | Akses dokumen **Syarat & Ketentuan** dan **Kebijakan Privasi** dari Step 9 / Modal Login lalu kembali tanpa kehilangan progres Onboarding | **UCJ** | §4.2–§4.3, Modal Login & Step 9 Live | `Not Executed` | `-` | `-` | - |

### F. Onboarding — Risk-Based Testing Tambahan (12 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Area Risiko | Judul Test Case | Pendekatan | Ref. PRD / Observasi Live | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-ONB-09` | `RISK-OB-11` | `Critical (20)` | Timer / Assessment Validity | Timer Skill Scan terus berjalan di latar belakang (*background leak*) saat modal **"Keluar dari Skill Scan?"** terbuka | **RBT** | §5.5, Temuan Live Q2 (`00:54` → `00:26`) | `Not Executed` | `-` | `-` | `DEF-OB-07` |
| `TC-ONB-10` | `RISK-OB-11` | `Critical (20)` | Timer / Logic Enforcement | Kegagalan penegakan batas waktu (`00:00` stall tanpa *auto-advance* atau penguncian input) pada soal Skill Scan | **RBT** | §5.5, Temuan Live Q2 (`00:00` stall) | `Not Executed` | `-` | `-` | `DEF-OB-08` |
| `TC-ONB-11` | `RISK-OB-11` | `Critical (20)` | Requirement Mismatch | Ketidaksesuaian klaim durasi **"Hanya 5 menit"** pada interstitial Step 7 vs akumulasi timer aktual `01:00` × 7 soal (= 7 menit) | **RBT** | §5.5, Temuan Live Step 7 & Q1–Q2 | `Not Executed` | `-` | `-` | `DEF-OB-09` |
| `TC-ONB-12` | `RISK-OB-02` | `Critical (20)` | Auth-Last State Loss | Kehilangan data Onboarding (Step 2–8) ketika pengguna membatalkan Google Account Picker atau OAuth gagal di Step 9 | **RBT** | §4.3, Step 9 Live (*Auth-Last Gate*) | `Not Executed` | `-` | `-` | - |
| `TC-ONB-13` | `RISK-OB-02` | `Critical (20)` | Account Collision | Tabrakan & risiko penimpaan data saat pengguna baru mengisi Step 2–8 lalu memilih akun Google yang sudah terdaftar di Step 9 | **RBT** | §4.2–§4.4, Step 9 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-14` | `RISK-OB-02` | `Critical (20)` | Auth SPOF / Lockout | Ketahanan layar Login & Step 9 (Google-only SSO) saat perangkat tanpa akun Google, Play Services bermasalah, atau offline | **RBT** | §4.2–§4.4, Modal Login & Step 9 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-15` | `RISK-OB-05` | `High (16)` | Process Kill & Timer Sync | Ketahanan state Onboarding saat *OS force-close / process kill* dan sinkronisasi timer Skill Scan saat kunci layar / *background* | **RBT** | §5.1–§5.6, Mobile Lifecycle Risk | `Not Executed` | `-` | `-` | - |
| `TC-ONB-16` | `RISK-OB-04` | `High (16)` | Cross-Step State Integrity | Ketidaksinkronan data (*stale state*) saat pengguna mengubah pilihan ujian di Step 3 setelah memilih tingkat familiaritas di Step 6 | **RBT** | §5.2, HOME §2, Temuan Live Step 3 & 6 | `Not Executed` | `-` | `-` | - |
| `TC-ONB-17` | `RISK-OB-05` | `High (16)` | Hardware Back Bypass | Risiko penekanan tombol *hardware/gesture Back* Android saat Skill Scan & Matematika Dasar melewati modal konfirmasi keluar | **RBT** | §5.5–§5.6, Temuan Live Skill Scan (tanpa Back UI) | `Not Executed` | `-` | `-` | - |
| `TC-ONB-18` | `RISK-OB-05` | `High (16)` | Rapid-Tap Race Condition | Risiko *double-tap* / *rapid-tap* tombol **"Lanjut"** pada soal Skill Scan & Matematika Dasar menyebabkan lompatan soal atau duplikasi jawaban | **RBT** | §5.5–§5.6, Skill Scan Q1–Q7 Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-19` | `RISK-OB-11` | `Critical (20)` | Partial Diagnostic Pollution | Risiko pencemaran profil kemampuan diagnostik setelah menjawab sebagian soal Skill Scan lalu memilih **"Keluar & Lewati"** | **RBT** | §5.5, HOME §4.1, Modal Exit Live | `Not Executed` | `-` | `-` | - |
| `TC-ONB-20` | `RISK-OB-02` | `Critical (20)` | Post-Onboarding Re-Entry | Risiko pengulangan paksa Onboarding (*re-entry loop*) saat menekan tombol Back dari Beranda atau restart aplikasi pasca registrasi | **RBT** | §4.3, HOME §4, Step 9 → Home | `Not Executed` | `-` | `-` | - |

---

## 1.2 Detail Test Case — Login & Autentikasi

---

### TC-LOG-01 — Berhasil Login dengan Akun Gmail yang Pernah Terdaftar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-LOG-01` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Login (Google Sign-In / Gmail) |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | §4.2 Welcome Screen, §4.4 Login — Google Sign-In (hlm. 4–5) |
| **Preconditions** | 1. Pengguna berada pada halaman Welcome Screen / Login dalam kondisi *logged out*.<br>2. Akun Gmail uji sudah pernah terdaftar dan menyelesaikan onboarding di aplikasi Oyen Tembus PTN. |
| **Test Data** | Akun Gmail terdaftar: `slsabilatami10@gmail.com` (`salsabila utami`) *(sebelumnya juga direkam dengan akun uji manual)* |
| **Test Steps** | 1. Pada halaman Welcome Screen, ketuk **Aku sudah punya akun**.<br>2. Pada bottom sheet *"Masuk ke akunmu"*, ketuk **Lanjut dengan Google**.<br>3. Pada dialog Google Account Picker, pilih akun `slsabilatami10@gmail.com`.<br>4. Tunggu proses autentikasi selesai, verifikasi sapaan *"Selamat datang lagi, salsabila! Rencanamu sudah dimuat."*, lalu ketuk **Masuk ke Beranda**. |
| **Expected Result** | 1. Sistem berhasil memverifikasi akun Gmail terdaftar tanpa meminta onboarding ulang.<br>2. Pengguna masuk ke halaman **Beranda (Home)** dengan target PTN dan rencana belajar yang tersimpan di server. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna dalam kondisi *logged out* pada Welcome Screen dengan akun Gmail terdaftar (`slsabilatami10@gmail.com`), **When** pengguna mengetuk `Aku sudah punya akun` → `Lanjut dengan Google` dan memilih akun terdaftar, **Then** autentikasi selesai dalam ≤5 detik tanpa mengulang Onboarding dan Beranda memuat profil serta target PTN tersimpan secara akurat. |
| **Actual Result** | Terverifikasi live via `mobile-mcp`: login Google `slsabilatami10@gmail.com` berhasil memuat profil `salsabila utami`, menampilkan *"Selamat datang lagi, salsabila! Rencanamu sudah dimuat."*, dan membuka Beranda dengan target `Ilmu Komputer • UI`. |
| **Evidence** | [tc_log_01.mp4](./evidence/onboarding/tc_log_01.mp4), [37b_google_accounts.png](./evidence/onboarding_mcp/37b_google_accounts.png), [38_after_google_login_home.png](./evidence/onboarding_mcp/38_after_google_login_home.png) |
| **Status** | `Pass` |

---

### TC-LOG-02 — Akun Tidak Berhasil Login dengan Akun yang Belum Terdaftar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-LOG-02` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Login (Access Control / Unregistered Account) |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | §4.4 Login — Google Sign-In / Email & Password (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada halaman Welcome Screen dalam kondisi *logged out*.<br>2. Akun Google uji dipastikan **belum pernah terdaftar / belum menyelesaikan rencana belajar** di sistem Oyen Tembus PTN. |
| **Test Data** | Akun Google belum terdaftar: `qa.belum.daftar@gmail.com` *(Catatan evaluasi QA: build produksi v1.0.0 hanya menyediakan Google Sign-In tanpa form email+password manual; jika akun Google baru dipilih lewat alur Login, aplikasi menampilkan modal "Akun ini belum punya rencana")* |
| **Test Steps** | 1. Pada halaman Welcome Screen, ketuk **Aku sudah punya akun**.<br>2. Ketuk **Lanjut dengan Google** dan pilih akun Google yang belum pernah terdaftar (`qa.belum.daftar@gmail.com`).<br>3. Amati respons sistem dan halaman tujuan.<br>4. Pastikan pengguna tidak langsung masuk ke halaman Beranda dengan data kosong/error. |
| **Expected Result** | 1. Sistem **menolak** masuk langsung ke Beranda bagi akun yang belum terdaftar/belum memiliki rencana.<br>2. Muncul pesan kesalahan atau modal arahan yang jelas (*"Akun ini belum punya rencana"* / akun tidak ditemukan) sehingga pengguna tetap aman di alur autentikasi/onboarding. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna dalam kondisi *logged out* memilih akun Google yang belum terdaftar / belum memiliki rencana belajar pada alur Login, **When** proses Google Sign-In selesai, **Then** sistem memblokir akses langsung ke Beranda dan menampilkan modal `Akun ini belum punya rencana` dengan CTA `Isi rencana` dalam ≤5 detik tanpa crash atau data kosong. |
| **Actual Result** | Sesuai ekspektasi *(terverifikasi live via `mobile-mcp` pada [02_existing_account_modal.png](./evidence/onboarding_mcp/02_existing_account_modal.png))*: akun Google yang belum memiliki rencana belajar ditolak masuk ke Beranda dan diarahkan bersih ke modal **`"Akun ini belum punya rencana"`** dengan CTA **`Isi rencana`** *(disertai bukti video manual [tc_log_02.mp4](./evidence/onboarding/tc_log_02.mp4))*. Status ditutup **`Pass`**. |
| **Evidence** | [tc_log_02.mp4](./evidence/onboarding/tc_log_02.mp4), [02_existing_account_modal.png](./evidence/onboarding_mcp/02_existing_account_modal.png) |
| **Status** | `Pass` |

---

### TC-LOG-03 — Pembatalan Dialog Google Account Picker & Navigasi Mundur dari Modal *Half-Onboarded*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-LOG-03` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Login — Auth Cancellation & Half-Onboarded State Recovery |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | §4.2 Welcome Screen, §4.4 Login — Google Sign-In (hlm. 4–5) |
| **Preconditions** | 1. Pengguna berada pada layar Welcome Screen.<br>2. Perangkat memiliki minimal 1 akun Google aktif untuk memunculkan Google Account Picker. |
| **Test Data** | Aksi interupsi: menekan tombol hardware **BACK** saat Google Account Picker terbuka (`Menunggu login...`) dan saat modal *"Akun ini belum punya rencana"* tampil. |
| **Test Steps** | 1. Pada kondisi akun belum memiliki rencana, ketuk **Aku sudah punya akun** hingga modal *"Akun ini belum punya rencana"* tampil.<br>2. Tekan tombol **BACK** dan verifikasi pengguna kembali bersih ke layar Welcome.<br>3. Pada kondisi *logged out*, ketuk **Aku sudah punya akun** → **Lanjut dengan Google**.<br>4. Saat dialog Google Account Picker terbuka (terlihat status *"Menunggu login..."* di latar), tekan tombol **BACK** tanpa memilih akun.<br>5. Tunggu 2–3 detik dan verifikasi apakah status loading berhenti dengan aman.<br>6. Ketuk kembali **Lanjut dengan Google** untuk memastikan tombol tetap responsif dan tidak *stuck*. |
| **Expected Result** | 1. Pembatalan Google Account Picker ditangani secara *graceful* tanpa *crash*, *ANR*, atau *infinite spinner* pada *"Menunggu login..."*.<br>2. Tombol **Back** pada modal *"Akun ini belum punya rencana"* mengembalikan pengguna ke layar Welcome dengan aman dan sesi dapat dicoba ulang. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna membuka Google Account Picker atau modal `Akun ini belum punya rencana`, **When** pengguna menekan tombol hardware `BACK` / membatalkan pemilihan akun, **Then** indikator `Menunggu login...` berhenti dalam ≤3 detik, pengguna kembali bersih ke layar sebelumnya tanpa *infinite spinner*/ANR, dan percobaan login ulang tetap berhasil. |
| **Actual Result** | Terverifikasi live via `mobile-mcp`: kedua skenario pembatalan ditangani aman tanpa *crash* maupun *stuck*; pembatalan Google Account Picker kembali ke sheet *"Masuk ke akunmu"* dan percobaan login berikutnya dengan `slsabilatami10@gmail.com` berhasil penuh. |
| **Evidence** | [02_existing_account_modal.png](./evidence/onboarding_mcp/02_existing_account_modal.png), [02b_after_back.png](./evidence/onboarding_mcp/02b_after_back.png), [37b_google_accounts.png](./evidence/onboarding_mcp/37b_google_accounts.png), [37c_google_signin_cancelled.png](./evidence/onboarding_mcp/37c_google_signin_cancelled.png) |
| **Status** | `Pass` |

---

## 1.3 Detail Test Case — Sign Up & Onboarding (Core Positive & Negative)

---

### TC-SGN-02 — User Dapat Registrasi dan Memunculkan Halaman Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-02` |
| **Risk Mapping** | `RISK-OB-01` \| **Risk Level:** `Critical` (`L:5 × I:5 = 25`) |
| **Modul / Fitur** | Sign Up / Onboarding End-to-End → Beranda |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | §4.2–§4.3 Register, §5 Onboarding, §3.1 Home (hlm. 3–9) |
| **Preconditions** | 1. Pengguna memulai alur pendaftaran sebagai pengguna baru dengan akun Google yang belum memiliki rencana belajar. |
| **Test Data** | Akun Google (`slsabilatami10@gmail.com` / `qa.oyen.e2e01@gmail.com`), Ujian `UTBK-SNBT`, Status `Kelas 12 SMA/MA`, Target `UI — Ilmu Komputer`, Sekolah resmi `SMAN 1 JAKARTA` (`NPSN 20100216`), Tahun Lulus `2027`, Durasi `1 jam`, Hari `4 hari`. |
| **Test Steps** | 1. Jalankan alur onboarding dari Welcome → Bagian 1 (Tujuan Ujian, Status, PTN `UI`, Jurusan `Ilmu Komputer`, Asal Sekolah NPSN `SMAN 1 JAKARTA`, Tahun Lulus `2027`).<br>2. Selesaikan Bagian 2 (Cek kemampuan & 2 soal pemanasan) dan Bagian 3 (Target skor, metode, durasi, hari, kekhawatiran).<br>3. Susun rencana belajar, atur pengingat & kartu Beranda, lalu lewati Skill Scan.<br>4. Selesaikan autentikasi akun Google hingga modal konfirmasi *"Akunmu sudah jadi"* muncul, lalu ketuk **Masuk ke Beranda**. |
| **Expected Result** | 1. Seluruh input valid (PTN, Jurusan, Asal Sekolah NPSN, & autentikasi Google) diterima tanpa kendala.<br>2. Aplikasi otomatis menampilkan halaman **Beranda (Home)** lengkap dengan Target `Ilmu Komputer • UI`, Learning Journey Map, dan tab navigasi bawah. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru memulai Onboarding dari Welcome Screen (`Mulai sekarang`), **When** pengguna melengkapi seluruh tahap wajib Bagian 1–3 hingga autentikasi Google SSO di Step 9, **Then** rencana belajar tersimpan di server dan pengguna berhasil mendarat di Beranda dalam ≤10 detik tanpa *stuck* maupun *crash*. |
| **Actual Result** | User berhasil menyelesaikan onboarding end-to-end dan autentikasi Google (jalur skip Skill Scan) serta masuk ke halaman Beranda lengkap dengan target `Ilmu Komputer • UI` dan Learning Path standar. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4), [09e_school_selected.png](./evidence/onboarding_mcp/09e_school_selected.png), [32_after_skill_scan.png](./evidence/onboarding_mcp/32_after_skill_scan.png), [33_home_beranda.png](./evidence/onboarding_mcp/33_home_beranda.png) |
| **Status** | `Pass` |

---

### TC-SGN-04 — User Tidak Dapat Memasukkan Asal Sekolah yang Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-04` |
| **Risk Mapping** | `RISK-OB-03` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Personal Information (Validasi Asal Sekolah) |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | §5.1 Personal Information — Sekolah (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Asal Sekolah** dalam alur Onboarding. |
| **Test Data** | Asal Sekolah tidak valid: `1234567890`, `@@@###!!!`, atau nama fiktif `asdfghjkl999` |
| **Test Steps** | 1. Ketuk kolom **Pilih sekolah** → kolom pencarian sekolah/NPSN.<br>2. Masukkan input tidak valid (`@@@###!!!` atau `1234567890`).<br>3. Amati hasil pencarian dan opsi tombol yang tersedia.<br>4. Coba gunakan input tersebut lalu tekan **Lanjut**. |
| **Expected Result** | 1. Sistem menolak input asal sekolah yang tidak valid / hanya simbol.<br>2. Tidak menyediakan tombol fallback yang meloloskan simbol/teks acak sebagai nama sekolah resmi. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada layar pengisian Asal Sekolah (Step Personal Info), **When** pengguna memasukkan nama sekolah tidak valid/fiktif/simbol (`@@@123###`, `SMA Asal-asalan`), **Then** sistem menolak input atau memblokir fallback `Pakai "..."` bebas dengan pesan validasi eksplisit sehingga data sekolah tidak valid tidak dapat tersimpan. |
| **Actual Result** | Sistem menampilkan *"Sekolah tidak ada di daftar."* namun tetap menyediakan opsi **`Pakai "@@@###!!!"`** yang menerima input tidak valid tanpa penolakan validasi. |
| **Evidence** | [tc_sgn_04_asal_sekolah_tidak_valid_gagal.mp4](./evidence/onboarding/tc_sgn_04_asal_sekolah_tidak_valid_gagal.mp4), [09c_school_invalid_input.png](./evidence/onboarding_mcp/09c_school_invalid_input.png) |
| **Status** | `Fail` |

---

### TC-SGN-05 — Pengisian Wajib pada Field Asal Sekolah & Tahun Kelulusan *(Konsolidasi eks `TC-SGN-06`)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-05` |
| **Risk Mapping** | `RISK-OB-07` \| **Risk Level:** `High` (`L:5 × I:3 = 15`) |
| **Modul / Fitur** | Onboarding — Personal Information (Mandatory Asal Sekolah & Tahun Lulus) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Sekolah & Tahun kelulusan (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada layar *"Kamu sekolah di mana, dan lulus tahun berapa?"* dalam alur Onboarding. |
| **Test Data** | Field Asal Sekolah: kosong (`""`) atau spasi (`"   "`); Field Tahun Kelulusan: kosong / belum dipilih (`null`). |
| **Test Steps** | 1. Biarkan kolom **Asal Sekolah** dan **Tahun Lulus** dalam keadaan kosong.<br>2. Coba tekan tombol utama di bagian bawah layar.<br>3. Ulangi dengan mengisi spasi saja (`"   "`) pada Asal Sekolah, lalu periksa apakah proses tetap dapat dilewati. |
| **Expected Result** | 1. Field **Asal Sekolah** dan **Tahun Kelulusan** bersifat wajib diisi sesuai PRD §5.1; tombol **Lanjut** tetap nonaktif atau muncul pesan error validasi.<br>2. Pengguna tidak dapat melewati layar tersebut dalam keadaan kosong. |
| **Actual Result** | Kedua field tidak bersifat wajib; saat kosong muncul keterangan *"Boleh dilewati. Ini hanya membantu Oyen mengenalmu."* dan tombol **Lewati dulu →** aktif sehingga pengguna dapat melanjutkan tanpa mengisi asal sekolah maupun tahun kelulusan. |
| **Evidence** | [tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg](./evidence/onboarding/tc_sgn_05_06_asal_sekolah_tahun_lulus_gagal.jpeg), [09_step_personal_school.png](./evidence/onboarding_mcp/09_step_personal_school.png) |
| **Status** | `Fail` |

---

### TC-SGN-07 — Dapat Memilih Lebih dari 1 Tujuan Seleksi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-07` |
| **Risk Mapping** | `RISK-OB-08` \| **Risk Level:** `High` (`L:3 × I:4 = 12`) |
| **Modul / Fitur** | Onboarding — Exam Goal (Tujuan Seleksi Multi-Select) |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.2 Exam Goal — *"Pengguna dapat memilih lebih dari satu tujuan"* (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada layar pemilihan **Tujuan Ujian Tambahan** (*"Selain itu, kamu juga siapin ujian apa lagi? Boleh lebih dari satu."*). *(Catatan evaluasi QA: layar Exam Goal pertama Bagian 1 bersifat single-select, sedangkan multi-select ditempatkan di layar ujian tambahan)* |
| **Test Data** | Pilihan tujuan seleksi: `UTBK-SNBT` + `Ujian Mandiri` + `Kedinasan` |
| **Test Steps** | 1. Pada layar pemilihan ujian tambahan, ketuk pilihan **Ujian Mandiri**.<br>2. Ketuk pilihan **Kedinasan** tanpa membatalkan pilihan sebelumnya.<br>3. Verifikasi kedua opsi aktif terpilih secara bersamaan.<br>4. Ketuk tombol **Lanjut**. |
| **Expected Result** | 1. Sistem mendukung pemilihan lebih dari 1 tujuan seleksi (*multi-select*).<br>2. Seluruh pilihan tetap aktif bersamaan dan tersimpan saat lanjut ke tahap berikutnya. |
| **Actual Result** | User berhasil memilih lebih dari 1 tujuan seleksi secara bersamaan pada layar ujian tambahan (`Ujian Mandiri` & `Kedinasan` aktif bersamaan) dan melanjutkannya sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4), [10b_extra_exams_multiselect.png](./evidence/onboarding_mcp/10b_extra_exams_multiselect.png) |
| **Status** | `Pass` |

---

### TC-SGN-09 — User Tidak Dapat Memasukkan Nama Universitas dan Jurusan yang Tidak Valid

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-09` |
| **Risk Mapping** | `RISK-OB-03` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Target University (Validasi Universitas & Jurusan) |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada layar **Target Universitas** dan layar **Target Jurusan**. |
| **Test Data** | Universitas tidak valid: `Kampus Fiktif 99999!!!`<br>Jurusan tidak valid: `Jurusan Fiktif 12345!!!` |
| **Test Steps** | 1. Pada layar PTN, ketik `Kampus Fiktif 99999!!!` lalu periksa opsi fallback yang muncul.<br>2. Pilih `Pakai "Kampus Fiktif 99999!!!"` dan amati status tombol **Lanjut**.<br>3. Pada layar Jurusan, ketik `Jurusan Fiktif 12345!!!` lalu periksa apakah opsi `Pakai "Jurusan Fiktif 12345!!!"` muncul dan dapat digunakan. |
| **Expected Result** | 1. Sistem menolak nama universitas maupun jurusan yang tidak valid/fiktif.<br>2. Pengguna tidak dapat melanjutkan ke tahap berikutnya hingga memilih universitas dan jurusan resmi dari daftar valid. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada layar pemilihan PTN dan Jurusan target (Step Target University), **When** pengguna memasukkan nama kampus atau jurusan fiktif/simbol via kolom pencarian, **Then** sistem tidak meloloskan nilai fiktif melalui `Pakai "..."` dan mewajibkan pemilihan dari katalog referensi PTN/jurusan resmi. |
| **Actual Result** | Sistem tetap menerima nama universitas (`Kampus Fiktif 99999!!!`) dan jurusan (`Jurusan Fiktif 12345!!!`) yang tidak valid melalui opsi `Pakai "..."` serta mengaktifkan tombol **Lanjut**. |
| **Evidence** | [tc_sgn_09_universitas_dan_jurusan_aneh.mp4](./evidence/onboarding/tc_sgn_09_universitas_dan_jurusan_aneh.mp4), [06c_ptn_invalid_accepted.png](./evidence/onboarding_mcp/06c_ptn_invalid_accepted.png), [07c_major_invalid_input.png](./evidence/onboarding_mcp/07c_major_invalid_input.png) |
| **Status** | `Fail` |

---

### TC-SGN-10 — Tidak Terdapat Mismatch Antara Jurusan dan Universitas Saat Pengguna Mengganti Universitas

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-10` |
| **Risk Mapping** | `RISK-OB-03` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Target University (Relasi & Reset Universitas–Jurusan) |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada tahap pengisian **Target University & Jurusan**. |
| **Test Data** | Skenario A (Mismatch daftar): PTN `ITB` + Jurusan `Kedokteran` *(ITB tidak memiliki prodi Kedokteran)*<br>Skenario B (Reset saat ganti PTN): Pilih `ITB` → pilih `Kedokteran` → tekan Back → ganti PTN ke `UI` → ketuk **Lanjut** |
| **Test Steps** | 1. Pilih Universitas `ITB`, ketuk **Lanjut**, lalu periksa apakah daftar jurusan hanya menampilkan prodi resmi ITB.<br>2. Pilih jurusan `Kedokteran` untuk `ITB` dan periksa apakah tombol **Lanjut** aktif.<br>3. Tekan **Back** ke layar PTN, ubah pilihan universitas menjadi `UI`, lalu ketuk **Lanjut**.<br>4. Amati apakah chip jurusan sebelumnya otomatis di-reset menjadi kosong. |
| **Expected Result** | 1. Daftar jurusan terfilter sesuai kampus terpilih (`ITB` tidak menampilkan `Kedokteran`).<br>2. Saat universitas diganti, pilihan jurusan sebelumnya **otomatis ter-reset** sehingga tidak terjadi *mismatch* lintas universitas. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna memilih universitas target (mis. `ITB`) lalu mencari jurusan atau mengganti universitas ke `UI`, **When** daftar jurusan dimuat atau universitas diubah, **Then** daftar jurusan hanya menampilkan program studi valid milik universitas terpilih (mencegah *mismatch* `ITB — Kedokteran`) dan field jurusan otomatis ter-reset saat universitas diganti. |
| **Actual Result** | **Dual defect terkonfirmasi:** (1) Daftar jurusan bersifat generik sehingga `ITB` menampilkan & menerima `Kedokteran`; (2) Saat universitas diganti dari `ITB` ke `UI`, chip `Kedokteran` tidak otomatis di-reset dan tetap terpilih. |
| **Evidence** | [tc_sgn_10_missmatch_jurusan.mp4](./evidence/onboarding/tc_sgn_10_missmatch_jurusan.mp4), [07b_major_mismatch_itb_kedokteran.png](./evidence/onboarding_mcp/07b_major_mismatch_itb_kedokteran.png), [07e_after_change_ptn_to_ui.png](./evidence/onboarding_mcp/07e_after_change_ptn_to_ui.png) |
| **Status** | `Fail` |

---

### TC-SGN-13 — Penolakan pada Study Preferences yang Tidak Lengkap

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-13` |
| **Risk Mapping** | `RISK-OB-08` \| **Risk Level:** `High` (`L:3 × I:4 = 12`) |
| **Modul / Fitur** | Onboarding — Bagian 3 (Study Preferences) |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.4 Study Preferences — Metode belajar, Waktu belajar/hari, Hari belajar, Kekhawatiran (hlm. 6) |
| **Preconditions** | 1. Pengguna berada pada rangkaian layar **Bagian 3 dari 3 — Gaya belajar**. |
| **Test Data** | Kondisi kosong: Metode belajar = `null`, Durasi per hari = `null`, Kekhawatiran = `null`. |
| **Test Steps** | 1. Pada layar **Metode Belajar**, tekan **Lanjut** tanpa memilih opsi.<br>2. Pada layar **Waktu Belajar per Hari**, tekan **Lanjut** tanpa memilih durasi.<br>3. Pada layar **Kekhawatiran Utama**, tekan **Lanjut** tanpa memilih opsi.<br>4. Verifikasi status visual & fungsional tombol **Lanjut** di tiap layar. |
| **Expected Result** | 1. Sistem **menolak** perpindahan ke tahap berikutnya selama preferensi belajar belum dipilih.<br>2. Tombol **Lanjut** tetap nonaktif `(31, 31, 31)`. |
| **Actual Result** | Sistem menolak lanjut pada seluruh layar Study Preferences yang belum dipilih sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4), [22_part3_step2.png](./evidence/onboarding_mcp/22_part3_step2.png), [23_part3_step3.png](./evidence/onboarding_mcp/23_part3_step3.png), [25_part3_step5.png](./evidence/onboarding_mcp/25_part3_step5.png) |
| **Status** | `Pass` |

---

### TC-SGN-14 — User Tidak Dapat Men-Skip Rencana Pembelajaran

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-14` |
| **Risk Mapping** | `RISK-OB-08` \| **Risk Level:** `High` (`L:3 × I:4 = 12`) |
| **Modul / Fitur** | Onboarding — Pembuatan Rencana Pembelajaran Wajib |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | §5.1–§5.4 Onboarding Wajib (hlm. 5–6) |
| **Preconditions** | 1. Pengguna baru sedang menjalani Bagian 1–3 penyusunan **Rencana Pembelajaran** dan belum menyelesaikannya. |
| **Test Data** | Aksi: Mencari tombol *skip* keseluruhan rencana belajar & menekan tombol **Back** berulang. |
| **Test Steps** | 1. Pada setiap layar wajib Bagian 1, 2, dan 3, periksa apakah tersedia opsi melewati seluruh penyusunan rencana belajar.<br>2. Coba tekan tombol **Back** dari tahap awal onboarding atau akses Login dengan akun tanpa rencana.<br>3. Verifikasi apakah pengguna bisa langsung masuk ke Beranda tanpa rencana belajar. |
| **Expected Result** | 1. Tidak tersedia tombol untuk men-skip penyusunan rencana pembelajaran wajib.<br>2. Akun tanpa rencana belajar tetap diarahkan mengisi rencana (*"Akun ini belum punya rencana — Isi rencana"*) sebelum masuk ke Beranda. |
| **Actual Result** | User tidak dapat men-skip penyusunan rencana pembelajaran dan wajib menyelesaikannya sesuai ekspektasi. |
| **Evidence** | [tc_sgn_01_02_03_07_08_13_14.mp4](./evidence/onboarding/tc_sgn_01_02_03_07_08_13_14.mp4), [02_existing_account_modal.png](./evidence/onboarding_mcp/02_existing_account_modal.png) |
| **Status** | `Pass` |

---

### TC-SGN-15 — Akun Membedakan Rencana Pembelajaran Antara Ujian TKA, SNBT, Ujian Mandiri, dan Kedinasan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-15` |
| **Risk Mapping** | `RISK-OB-04` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Diferensiasi Rencana Belajar Berdasarkan Jenis Ujian |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | §5.2 Exam Goal (hlm. 5), HOME §2 Dasar Pembentukan Learning Path (hlm. 10–11) |
| **Preconditions** | 1. Tersedia minimal 2 akun uji baru untuk membandingkan rencana belajar antar jenis ujian. |
| **Test Data** | - **Akun 1:** Tujuan Seleksi = `UTBK SNBT`<br>- **Akun 2:** Tujuan Seleksi = `TKA` / `Kedinasan` / `Ujian Mandiri` |
| **Test Steps** | 1. Selesaikan onboarding pada **Akun 1** dengan tujuan `UTBK SNBT` dan catat struktur kurikulum/subtes yang dihasilkan.<br>2. Selesaikan onboarding pada **Akun 2** dengan tujuan `TKA` atau `Kedinasan` dan catat struktur kurikulumnya.<br>3. Bandingkan susunan rencana belajar dan catatan kurikulum antar kedua akun. |
| **Expected Result** | 1. Rencana pembelajaran dan kurikulum yang dihasilkan **berbeda dan relevan** sesuai jenis ujian yang dipilih (`SNBT` vs `TKA`/`Kedinasan`/`Ujian Mandiri`). |
| **Actual Result** | Rencana pembelajaran tidak membedakan kurikulum antar jenis ujian; pada layar ujian tambahan aplikasi bahkan menampilkan catatan *"Soal dan jalur belajarnya sama, yaitu materi UTBK."* |
| **Evidence** | [tc_sgn_15_rencana_ujian_gagal.mp4](./evidence/onboarding/tc_sgn_15_rencana_ujian_gagal.mp4), [10_part2_screen.png](./evidence/onboarding_mcp/10_part2_screen.png) |
| **Status** | `Fail` |

---

### TC-SGN-16 — Verifikasi Perbedaan Rencana Pembelajaran Antara Level Expert dan Non-Expert

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-16` |
| **Risk Mapping** | `RISK-OB-04` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Personalisasi Rencana Belajar Berdasarkan Tingkat Kemampuan |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | HOME §2 Pilihan Tingkat Kesulitan: *Beginner, Intermediate, Advanced* (hlm. 11), HOME §4.2 Personalisasi Learning Path (hlm. 13) |
| **Preconditions** | 1. Tersedia 2 akun uji baru dengan tujuan ujian, target PTN, dan waktu belajar sama, namun memilih jawaban Cek Kemampuan Bagian 2 berbeda. |
| **Test Data** | - **Akun 1 (Non-Expert):** Matematika *"Blank sama sekali"*, Membaca *"Cepat capek"*, B. Inggris *"Sering ketemu kata..."*, Logika *"Masih bingung"*<br>- **Akun 2 (Expert):** Matematika *"Lancar, mau kejar soal sulit"*, Membaca *"Lancar dan langsung paham"*, B. Inggris *"Nyaman, kosakataku luas"*, Logika *"Suka, biasanya benar"* |
| **Test Steps** | 1. Selesaikan onboarding pada **Akun 1 (Non-Expert)** lalu catat porsi pilar, fase belajar, dan node pertama Learning Path.<br>2. Selesaikan onboarding pada **Akun 2 (Expert)** lalu catat porsi pilar, fase belajar, dan node pertama Learning Path.<br>3. Bandingkan keduanya secara berdampingan. |
| **Expected Result** | 1. Rencana pembelajaran dan titik mulai Learning Path **berbeda secara signifikan** antara `Non-Expert` dan `Expert`.<br>2. *Kriteria Fail:* Apabila rencana pembelajaran dan titik mulai node identik antara keduanya, TC berstatus `Fail`. |
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status akhir `Pass`/`Fail`)*. |
| **Evidence** | [tc_sgn_16_expert_vs_non_expert.mp4](./evidence/onboarding/tc_sgn_16_expert_vs_non_expert.mp4) |
| **Status** | `Evidence Attached` |

---

### TC-SGN-17 — Rencana Belajar Tersimpan Persisten Ketika User Berhasil Register & Re-Login

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-17` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Sign Up / Onboarding — Persistensi Rencana Belajar di Server |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | §4.3 Register (hlm. 4–5), §5.4 Study Preferences (hlm. 6), HOME §4 (hlm. 13) |
| **Preconditions** | 1. Pengguna menyusun rencana belajar baru dan menyimpannya ke akun Google `slsabilatami10@gmail.com`. |
| **Test Data** | Target: `Universitas Indonesia — Ilmu Komputer`, Target Skor `860`, Durasi `60 menit/hari`, Akun Google: `slsabilatami10@gmail.com`. |
| **Test Steps** | 1. Susun rencana belajar selama onboarding sesuai Test Data dan simpan dengan akun `slsabilatami10@gmail.com`.<br>2. Masuk ke **Beranda** dan verifikasi target `Ilmu Komputer • UI` serta Learning Path tampil.<br>3. Buka menu **Lainnya → Keluar** dan konfirmasi logout (*"Data di HP ini dihapus. Rencana yang sudah tersimpan di server tetap aman."*).<br>4. Login kembali menggunakan `slsabilatami10@gmail.com` dan verifikasi data rencana belajar tetap tersimpan di Beranda. |
| **Expected Result** | 1. Seluruh rencana belajar tersimpan ke server dan terikat pada akun `slsabilatami10@gmail.com`.<br>2. Pasca logout–login ulang, target PTN dan Learning Path kembali dimuat utuh. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru menyelesaikan Onboarding dan menyimpan rencana belajar melalui Google Sign-In, **When** pengguna melakukan *logout* lalu *login* kembali dengan akun yang sama, **Then** 100% parameter rencana belajar (target PTN, jurusan, jadwal hari belajar, dan progres) dimuat persisten dari server tanpa meminta Onboarding ulang. |
| **Actual Result** | Terverifikasi live via `mobile-mcp`: setelah logout dan login ulang menggunakan `slsabilatami10@gmail.com`, muncul *"Selamat datang lagi, salsabila! Rencanamu sudah dimuat."* dan target `Ilmu Komputer • UI` beserta Learning Path tampil persisten. *(Catatan anomali jumlah hari belajar dilacak terpisah di `TC-SGN-26`.)* |
| **Evidence** | [tc_sgn_17_rencana_tersimpan.mp4](./evidence/onboarding/tc_sgn_17_rencana_tersimpan.mp4), [33_home_beranda.png](./evidence/onboarding_mcp/33_home_beranda.png), [39_home_persisted.png](./evidence/onboarding_mcp/39_home_persisted.png) |
| **Status** | `Pass` |

---

### TC-SGN-18 — Dapat Melewati (*Skip*) Oyen Skill Scan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-18` |
| **Risk Mapping** | `RISK-OB-10` \| **Risk Level:** `Medium` (`L:2 × I:4 = 8`) |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan (Optional Skip) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Referensi PRD** | §5.5 Oyen Skill Scan — *"Bagian ini bisa dilewati"* (hlm. 6), HOME §4.1 (hlm. 13) |
| **Preconditions** | 1. Pengguna berada pada layar penawaran **Oyen Skill Scan** setelah pengaturan pengingat & kartu Beranda. |
| **Test Data** | Aksi: Ketuk tombol **Lewati dulu**. |
| **Test Steps** | 1. Pada layar **Oyen Skill Scan**, ketuk tombol **Lewati dulu**.<br>2. Ketuk **Masuk ke Beranda** pada modal konfirmasi akun.<br>3. Verifikasi Learning Path standar dan status prediksi skor di Beranda. |
| **Expected Result** | 1. Pengguna berhasil melewati Skill Scan tanpa terblokir.<br>2. Beranda memuat Learning Path standar dengan materi pertama `Available` dan status `Prediksi skor terkunci (0/7 siap)`. |
| **Actual Result** | Layar Skill Scan menyediakan tombol **Lewati dulu**; pengguna berhasil masuk ke Beranda dengan jalur belajar standar dan prediksi skor terkunci `0/7 siap`. |
| **Evidence** | [tc_sgn_18_skip_skill_scan.jpeg](./evidence/onboarding/tc_sgn_18_skip_skill_scan.jpeg), [31_google_auth_screen.png](./evidence/onboarding_mcp/31_google_auth_screen.png), [33_home_beranda.png](./evidence/onboarding_mcp/33_home_beranda.png) |
| **Status** | `Pass` |

---

### TC-SGN-19 — Penolakan untuk Mengerjakan 7 Soal Lanjutan Ketika Onboarding

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-19` |
| **Risk Mapping** | `RISK-OB-10` \| **Risk Level:** `Medium` (`L:2 × I:4 = 8`) |
| **Modul / Fitur** | Onboarding — Soal Lanjutan / Diagnostic Test (7 Soal) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | §5.5–§5.6 Oyen Skill Scan & Diagnostic Test (hlm. 6), HOME §4.1 (hlm. 13) |
| **Preconditions** | 1. Pengguna telah menyelesaikan 2 soal pemanasan Bagian 2 dan berada pada layar penawaran **7 soal pendek, tanpa waktu**. |
| **Test Data** | Aksi: Ketuk tombol **Lewati dulu** (menolak pengerjaan 7 soal lanjutan). |
| **Test Steps** | 1. Pada layar *"Mari nilai kemampuan dasar matematika kamu! — 7 soal pendek, tanpa waktu"*, ketuk **Lewati dulu**.<br>2. Amati layar tujuan berikutnya (**Hasil bagian 2**).<br>3. Verifikasi peta kemampuan tetap terisi valid tanpa nilai `NaN`/error dan pengguna bisa lanjut ke Bagian 3. |
| **Expected Result** | 1. Sistem menghormati penolakan tanpa memaksa atau membuat alur macet.<br>2. Layar **Hasil bagian 2** tetap tampil rapi dan tombol **Lanjut: Gaya belajar** berfungsi normal. |
| **Actual Result** | Tombol **Lewati dulu** berfungsi mulus menuju **Hasil bagian 2** dengan profil kemampuan lengkap tanpa error. |
| **Evidence** | [tc_sgn_19_skip_7_soal_lanjutan.jpeg](./evidence/onboarding/tc_sgn_19_skip_7_soal_lanjutan.jpeg), [19_part2_result.png](./evidence/onboarding_mcp/19_part2_result.png), [20_after_skip_7soal.png](./evidence/onboarding_mcp/20_after_skip_7soal.png) |
| **Status** | `Pass` |

---

## 1.4 Detail Test Case — Boundary Cases (TC-SGN-20 s.d. TC-SGN-23)

---

### TC-SGN-20 — Batas Rentang Tahun Kelulusan & Sinkronisasi Dinamis per Status Pendidikan *(Regresi `BUG-05` / `BUG-30`)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-20` |
| **Risk Mapping** | `RISK-OB-07` \| **Risk Level:** `High` (`L:5 × I:3 = 15`) |
| **Modul / Fitur** | Onboarding — Personal Information (Boundary Tahun Kelulusan) |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | §5.1 Personal Information — Tahun kelulusan 3 angkatan peserta UTBK-SNBT (hlm. 5) |
| **Preconditions** | 1. Pengguna berada pada Bagian 1 Onboarding dan dapat berpindah antara layar **Status Pendidikan** dan layar **Asal Sekolah & Tahun Lulus**. |
| **Test Data** | Batas status pendidikan & ekspektasi tahun lulus:<br>- `Kelas 10` → `2029`<br>- `Kelas 11` → `2028`<br>- `Kelas 12 SMA/MA` → `2027`<br>- `Gap year` → `2026`, `2025`, `2024` (batas 3 angkatan valid UTBK-SNBT; tidak boleh menampilkan tahun < `2024` atau > `2030`) |
| **Test Steps** | 1. Pilih status **Kelas 12 SMA/MA**, lanjut hingga layar **Tahun lulus**, catat seluruh chip tahun yang tampil.<br>2. Kembali ke layar Status Pendidikan, ganti ke **Kelas 11**, lanjut ke layar **Tahun lulus**, catat chip tahun yang tampil.<br>3. Ulangi untuk **Kelas 10** dan **Gap year**.<br>4. Verifikasi apakah setiap status menampilkan batas tahun kelulusan yang akurat dan mencakup minimal 3 angkatan sah UTBK-SNBT untuk *Gap year*. |
| **Expected Result** | 1. Tahun kelulusan menyesuaikan secara dinamis dan logis dengan status pendidikan yang dipilih.<br>2. Peserta **Kelas 12** memiliki opsi tahun lulus berjalan (`2027`), dan peserta **Gap year** mendapatkan rentang penuh 3 angkatan valid (`2024–2026`) tanpa terpotong seperti pada `BUG-05`/`BUG-30`. |
| **Actual Result** | Belum dieksekusi penuh untuk seluruh kombinasi status pendidikan *(catatan parsial: pada eksekusi `mobile-mcp` status `Kelas 12 SMA/MA` hanya menampilkan 1 chip `2027`, sedangkan `BUG-30` mencatat opsi tahun lulus terbatas)*. |
| **Evidence** | [bug30_tahun_kelulusan_hanya_2_pilihan.jpeg](./evidence/bug30_tahun_kelulusan_hanya_2_pilihan.jpeg), [09e_school_selected.png](./evidence/onboarding_mcp/09e_school_selected.png) |
| **Status** | `Not Executed` |

---

### TC-SGN-21 — Batas Minimum (`0 → 1 Hari`) & Maksimum (`7 Hari`) Pemilihan Hari Belajar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-21` |
| **Risk Mapping** | `RISK-OB-08` \| **Risk Level:** `High` (`L:3 × I:4 = 12`) |
| **Modul / Fitur** | Onboarding — Bagian 3 (Boundary Hari Belajar) |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | §5.4 Study Preferences — Hari belajar (hlm. 6) |
| **Preconditions** | 1. Pengguna berada pada layar *"Hari apa saja kamu biasanya belajar?"* (default terpilih `6 hari`: Senin–Sabtu). |
| **Test Data** | - **Batas bawah ilegal:** `0 hari` (mencoba *unselect* seluruh 6 hari)<br>- **Batas bawah valid:** `1 hari` (`Sabtu`)<br>- **Batas atas valid:** `7 hari` (`Senin–Minggu`) |
| **Test Steps** | 1. Pada kondisi default `6 hari seminggu`, ketuk `Senin`, `Selasa`, `Rabu`, `Kamis`, dan `Jumat` hingga tersisa `1 hari seminggu` (`Sabtu`).<br>2. Ketuk chip terakhir yang aktif (`Sabtu`) untuk mencoba menurunkan jumlah hari menjadi `0 hari`.<br>3. Verifikasi apakah sistem mengunci batas minimum pada `1 hari seminggu` dan tombol **Lanjut** tetap valid.<br>4. Aktifkan seluruh 7 chip (`Senin` s.d. `Minggu`) untuk memverifikasi batas atas `7 hari seminggu` terhitung akurat. |
| **Expected Result** | 1. Sistem mencegah jumlah hari belajar bernilai `0` dengan mengunci pembatalan hari terakhir pada batas minimum **`1 hari seminggu`**.<br>2. Saat seluruh hari dipilih, teks memperbarui ke **`7 hari seminggu`** tanpa *overflow* atau error. |
| **Actual Result** | Terverifikasi live via `mobile-mcp` pada batas bawah: mengetuk hari terakhir (`Sabtu`) tidak membatalkannya sehingga tetap terkunci pada **`1 hari seminggu`** (`Sabtu` tetap highlight `(42, 23, 16)`) dan tombol **Lanjut** valid. |
| **Evidence** | [24_part3_step4.png](./evidence/onboarding_mcp/24_part3_step4.png), [24b_study_days_empty.png](./evidence/onboarding_mcp/24b_study_days_empty.png), [24c_study_days_min1.png](./evidence/onboarding_mcp/24c_study_days_min1.png) |
| **Status** | `Pass` |

---

### TC-SGN-22 — Batas Minimum (`200`), Titik Tengah (`500`), Default (`580`), & Maksimum (`1000`) Slider Target Skor UTBK

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-22` |
| **Risk Mapping** | `RISK-OB-09` \| **Risk Level:** `Medium` (`L:3 × I:3 = 9`) |
| **Modul / Fitur** | Onboarding — Bagian 3 (Boundary Target Skor UTBK) |
| **Tipe / Prioritas** | `Boundary` \| `Medium` |
| **Referensi PRD** | §5.4 Study Preferences & Skala Target Skor UTBK `200–1000` |
| **Preconditions** | 1. Pengguna berada pada layar *"Target skor UTBK kamu berapa?"*. |
| **Test Data** | Nilai batas slider:<br>- Batas bawah: `200` (uji juga gestur *drag* melewati ujung kiri `< 200`)<br>- Titik rata-rata: `500`<br>- Default: `580` (*Target realistis*)<br>- Nilai tinggi: `860` (*Kejar skor puncak*)<br>- Batas atas: `1000` (uji juga gestur *drag* melewati ujung kanan `> 1000`) |
| **Test Steps** | 1. Verifikasi nilai default saat layar pertama kali dibuka adalah `580` (*Target realistis*).<br>2. Geser slider ke ujung paling kiri melewati batas minimum; verifikasi angka terkunci tepat di **`200`** (tidak negatif / `< 200`) dan cek label kategorinya.<br>3. Geser slider ke `500` lalu ke `860`; verifikasi perubahan label kategori dan pesan motivasi Oyen.<br>4. Geser slider ke ujung paling kanan melewati batas maksimum; verifikasi angka terkunci tepat di **`1000`** (tidak `> 1000`).<br>5. Ketuk **Lanjut** pada nilai batas ekstrem (`200` atau `1000`) dan pastikan **Hasil bagian 3** serta **Rencanamu siap!** merender target skor tanpa *crash* atau perhitungan error. |
| **Expected Result** | 1. Slider mematuhi *clamping* ketat pada `[200, 1000]` tanpa nilai di luar rentang.<br>2. Label kategori, rekomendasi porsi belajar, dan ringkasan rencana beradaptasi akurat pada seluruh titik batas. |
| **Actual Result** | Belum dieksekusi untuk titik ujung ekstrem `200` dan `1000` *(verifikasi parsial live `mobile-mcp` telah membuktikan default `580` → `860` "Kejar skor puncak" bekerja akurat)*. |
| **Evidence** | [21_part3_study_time.png](./evidence/onboarding_mcp/21_part3_study_time.png), [21b_score_adjusted.png](./evidence/onboarding_mcp/21b_score_adjusted.png) |
| **Status** | `Not Executed` |

---

### TC-SGN-23 — Batas Panjang Karakter, *Whitespace-Only*, Emoji, & Karakter Injection pada Custom Input `Pakai "..."`

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-23` |
| **Risk Mapping** | `RISK-OB-03` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Input Boundary & Sanitization (Nama Lengkap, PTN, Jurusan, Asal Sekolah) |
| **Tipe / Prioritas** | `Boundary` \| `Critical` |
| **Referensi PRD** | §5.1 Personal Information (hlm. 5), §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna berada pada kolom input **Nama Lengkap**, **Asal Sekolah**, **PTN**, atau **Jurusan Impian**. |
| **Test Data** | - **0 char / Whitespace-only:** `"     "` (5 spasi)<br>- **1 char:** `"A"`<br>- **Batas panjang ekstrem:** String 255–300 karakter (`"Universitas " + "A" * 243`)<br>- **Emoji & Unicode:** `"🎓🔥 Kampus テスト"`<br>- **Special / Injection string:** `"' OR '1'='1; <script>alert(1)</script>"` |
| **Test Steps** | 1. Masukkan `"     "` (spasi saja) pada **Nama Lengkap**, **Asal Sekolah**, **PTN**, atau **Jurusan** → pastikan tombol **Lanjut** tetap nonaktif dan tidak memunculkan opsi `Pakai "     "`.<br>2. Masukkan 1 karakter (`"A"`) → periksa batas minimal panjang pencarian/custom input.<br>3. Masukkan string 255–300 karakter → periksa apakah ada batas `maxLength`, apakah UI sapaan/chip/header Beranda terpotong/*overflow*, dan apakah API simpan rencana menerima/menolak secara aman.<br>4. Masukkan emoji (`"🎓🔥"`) dan payload karakter khusus (`"' OR '1'='1; <script>alert(1)</script>"`) → pastikan tersanitasi tanpa *crash*, error JSON/SQL, atau eksekusi markup. |
| **Expected Result** | 1. Input *whitespace-only* di-trim dan ditolak (tidak memunculkan `Pakai "..."`).<br>2. Terdapat batas `maxLength` yang jelas sehingga teks tidak merusak tata letak chip/Beranda.<br>3. Karakter khusus, emoji, dan payload injection tidak menyebabkan *crash*, kegagalan penyimpanan rencana, atau kerentanan rendering. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada field teks/custom input `Pakai "..."` (Nama, Sekolah, PTN, Jurusan), **When** pengguna memasukkan string batas (`0` char, `1` char, spasi saja, `255+` char, emoji, atau payload karakter khusus `<script>` / `' OR 1=1`), **Then** sistem melakukan sanitasi & *trimming*, menolak input kosong/spasi/berbahaya, membatasi panjang maksimum rapi tanpa overflow UI atau HTTP 500. |
| **Actual Result** | Belum dieksekusi *(diperlukan pengujian khusus mengingat `TC-SGN-04` dan `TC-SGN-09` telah membuktikan opsi `Pakai "..."` meloloskan simbol tanpa sanitasi ketat)*. |
| **Evidence** | *Belum tersedia* |
| **Status** | `Not Executed` |

---

## 1.5 Detail Test Case — Edge Cases (TC-SGN-24 s.d. TC-SGN-27)

---

### TC-SGN-24 — Penyelesaian Penuh Oyen Skill Scan Saat Registrasi hingga Masuk Beranda *(Regresi Blocker `BUG-01`)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-24` |
| **Risk Mapping** | `RISK-OB-01` \| **Risk Level:** `Critical` (`L:5 × I:5 = 25`) |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan Completion Flow (`BUG-01` Regression) |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | §5.5–§5.6 Oyen Skill Scan & Diagnostic Test (hlm. 6), HOME §4.2 (hlm. 13) |
| **Preconditions** | 1. Pengguna baru telah menyelesaikan Bagian 1–3 onboarding dan berada pada layar penawaran **Oyen Skill Scan** (tidak memilih *Lewati dulu*). |
| **Test Data** | Akun Google baru (belum pernah menyelesaikan Skill Scan); seluruh soal Skill Scan dijawab hingga selesai (termasuk variasi jawaban benar, salah, dan *"Belum tahu"*). |
| **Test Steps** | 1. Pada layar **Oyen Skill Scan**, ketuk **Mulai Skill Scan**.<br>2. Kerjakan seluruh rangkaian soal Skill Scan per subtes hingga soal terakhir selesai.<br>3. Amati layar hasil evaluasi Skill Scan.<br>4. Ketuk tombol **Lanjut / Masuk ke Beranda** pada halaman akhir hasil Skill Scan.<br>5. Verifikasi respons tombol, perpindahan ke Beranda, dan apakah Learning Path terpersonalisasi + prediksi skor awal langsung terbuka. |
| **Expected Result** | 1. Tombol lanjut setelah menyelesaikan Skill Scan **merespons normal** (tidak macet seperti pada `BUG-01`).<br>2. Pengguna berhasil masuk ke **Beranda** dengan Learning Path yang disesuaikan hasil Skill Scan (bukan jalur default kosong) dan prediksi skor tidak terkunci `0/7`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru memilih mengerjakan penuh 7 soal Oyen Skill Scan pada saat registrasi, **When** pengguna menyelesaikan soal ke-7 dan melanjutkan hingga Google Sign-In, **Then** tidak terjadi *blocker/stuck* pasca Skill Scan (regresi `BUG-01`), hasil diagnostik tersimpan, dan pengguna masuk Beranda dalam ≤10 detik. |
| **Actual Result** | Belum dieksekusi ulang pada sesi ini *(tercatat sebagai Critical Blocker `BUG-01` pada PRD Compliance Audit di mana tombol lanjut setelah Skill Scan tidak merespons)*. |
| **Evidence** | *Lihat `BUG-01` pada `PRD_COMPLIANCE_REPORT_OYEN_TEMBUS_PTN.md`* |
| **Status** | `Not Executed` |

---

### TC-SGN-25 — Duplikasi PTN Pilihan 1 = Pilihan 2 via Bypass `Pakai "..."` & Pembatalan Ujian Utama (`UTBK-SNBT`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-25` |
| **Risk Mapping** | `RISK-OB-03` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Target PTN & Exam Goal Cross-Screen Integrity |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | §5.2 Exam Goal (hlm. 5), §5.3 Target University (hlm. 5–6) |
| **Preconditions** | 1. Pengguna telah memilih `UTBK-SNBT` sebagai ujian utama dan `Universitas Indonesia` sebagai PTN pilihan pertama. |
| **Test Data** | - Layar PTN Pilihan 2: ketik `Universitas Indonesia`<br>- Layar Ujian Tambahan: tap kartu `UTBK-SNBT` (*"Tes masuk PTN jalur tes. Ujian utamamu."*) |
| **Test Steps** | 1. Pada layar *"Kalau tidak di UI, pilihan keduamu di mana?"*, ketik `Universitas Indonesia`.<br>2. Periksa daftar rekomendasi resmi dan opsi `Pakai "..."` di bawahnya.<br>3. Lanjut hingga layar *"Selain itu, kamu juga siapin ujian apa lagi?"*.<br>4. Verifikasi kartu `UTBK-SNBT` aktif default `(42, 23, 16)` dengan keterangan *"Ujian utamamu."*.<br>5. Ketuk kartu `UTBK-SNBT` untuk mencoba membatalkannya.<br>6. Periksa apakah kartu ujian utama berhasil dibatalkan atau terkunci. |
| **Expected Result** | 1. Sistem mencegah duplikasi PTN 1 dan PTN 2 baik dari daftar resmi maupun input manual (`Pakai "Universitas Indonesia"` tidak boleh muncul).<br>2. Kartu ujian utama `UTBK-SNBT` terkunci (*disabled/read-only*) pada layar ujian tambahan sehingga tidak dapat dibatalkan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna memilih PTN Pilihan 1 (`UI`) dan ujian utama (`UTBK-SNBT`), **When** pengguna mencoba memilih `UI` kembali pada Pilihan 2 (termasuk via `Pakai "..."`) atau meng-unselect `UTBK-SNBT` pada layar ujian tambahan, **Then** sistem menolak duplikasi PTN 1 = PTN 2 dengan pesan jelas dan mengunci ujian utama agar tidak bisa di-unselect paksa. |
| **Actual Result** | **Dual Edge-Case Defect terkonfirmasi live via `mobile-mcp`:** (1) Meski `UI` disaring dari daftar resmi, tombol **`Pakai "Universitas Indonesia"`** tetap muncul sehingga PTN 1 & PTN 2 bisa diduplikasi; (2) Kartu `UTBK-SNBT` (*"Ujian utamamu"*) dapat di-unselect (`(42, 23, 16)` → `(23, 23, 23)`). |
| **Evidence** | [08b_ptn2_duplicate_ui.png](./evidence/onboarding_mcp/08b_ptn2_duplicate_ui.png), [10_part2_screen.png](./evidence/onboarding_mcp/10_part2_screen.png), [10b_extra_exams_multiselect.png](./evidence/onboarding_mcp/10b_extra_exams_multiselect.png) |
| **Status** | `Fail` |

---

### TC-SGN-26 — Konsistensi Jumlah Hari Belajar (`4 Hari`) pada Perkiraan Skor, Beranda Awal, & Pasca Re-Login

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-26` |
| **Risk Mapping** | `RISK-OB-06` \| **Risk Level:** `High` (`L:5 × I:3 = 15`) |
| **Modul / Fitur** | Onboarding → Beranda (Data Consistency & Re-Login Sync) |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | §5.4 Study Preferences — Hari belajar (hlm. 6), HOME §4 (hlm. 13) |
| **Preconditions** | 1. Pengguna menjalani onboarding lengkap dengan akun `slsabilatami10@gmail.com`. |
| **Test Data** | Hari belajar non-default: **`4 hari`** (`Senin, Rabu, Jumat, Sabtu` — mengubah default `6 hari`). |
| **Test Steps** | 1. Pada layar Hari Belajar Bagian 3, ubah pilihan dari default `6 hari` menjadi tepat **`4 hari`** (`Senin, Rabu, Jumat, Sabtu`) lalu lanjutkan.<br>2. Pada layar **Perkiraan Skor**, periksa label keterangan hari misi di bawah grafik.<br>3. Selesaikan onboarding dan masuk ke **Beranda**; catat teks *"Minggu ini: X dari Y hari belajar"* (sebelum mengerjakan misi apa pun).<br>4. Lakukan **Logout** melalui menu **Lainnya → Keluar**.<br>5. Login kembali menggunakan `slsabilatami10@gmail.com` dan periksa kembali teks *"Minggu ini: X dari Y hari belajar"* di Beranda. |
| **Expected Result** | 1. Seluruh layar (Perkiraan Skor, Beranda awal, dan Beranda pasca-login ulang) menampilkan jumlah hari belajar yang konsisten sesuai input pengguna (`4 hari`, yakni `0 dari 4 hari belajar` sebelum misi dikerjakan). |
| **Actual Result** | **Bug inkonsistensi terkonfirmasi live via `mobile-mcp`:** (1) Layar Perkiraan Skor menampilkan teks hardcoded **`"misi Senin-Jumat"`**; (2) Beranda awal menampilkan **`"Minggu ini: 1 dari 3 hari belajar"`** (padahal belum mengerjakan misi & memilih 4 hari); (3) Pasca logout–login ulang berubah lagi menjadi **`"Minggu ini: 1 dari 5 hari belajar"`**. |
| **Evidence** | [27_score_estimation.png](./evidence/onboarding_mcp/27_score_estimation.png), [33_home_beranda.png](./evidence/onboarding_mcp/33_home_beranda.png), [39_home_persisted.png](./evidence/onboarding_mcp/39_home_persisted.png) |
| **Status** | `Fail` |

---

### TC-SGN-27 — Ketahanan Koneksi *Offline/Timeout* (>10 Detik) & Idempotensi Submit Akhir Simpan Rencana

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-SGN-27` |
| **Risk Mapping** | `RISK-OB-05` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Network Resilience (*Offline/Timeout*) & Final Submit Idempotency *(Cakupan terpisah: *OS force-close / lock screen* diuji pada `TC-ONB-15`; *rapid-tap* di Skill Scan & Matematika Dasar diuji pada `TC-ONB-18`)* |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | §4.3 Register (hlm. 4–5), §5.1–§5.7 Onboarding (hlm. 5–7) |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (delay response >10 detik / drop HTTP) atau *Android Network Link Conditioner* / `adb shell svc wifi disable; adb shell svc data disable` untuk simulasi *offline* & *timeout* deterministik. |
| **Preconditions** | 1. Pengguna telah melengkapi Onboarding Bagian 1–3 dan berada pada layar **Perkiraan Skor / Rencanamu siap!** sebelum menekan **Simpan rencanamu**.<br>2. Perangkat terhubung ke *Charles Proxy* / *mitmproxy* (atau siap mengaktifkan *Airplane Mode*). |
| **Test Data** | - Skenario A: Aktifkan *Airplane Mode* (*offline*) tepat sebelum menekan **Simpan rencanamu**.<br>- Skenario B: Inject *network timeout* `>10 detik` melalui *Charles Proxy* / *mitmproxy* pada endpoint simpan rencana.<br>- Skenario C: Tekan tombol **Simpan rencanamu** `2–3 kali` berturut-turut (`<500 ms`) saat jaringan lambat (3G throttling). |
| **Test Steps** | 1. *(Skenario A — Offline)* Matikan Wi-Fi & data seluler, lalu ketuk **Simpan rencanamu**.<br>2. Verifikasi muncul pesan kesalahan jaringan yang ramah (*"Tidak ada koneksi internet / Coba lagi"*) dan seluruh jawaban Bagian 1–3 tidak hilang.<br>3. *(Skenario B — Timeout >10 detik)* Aktifkan kembali internet dengan *delay* >10 detik di proxy, lalu ketuk **Simpan rencanamu**; pastikan *loader* berhenti dalam ≤10 detik dengan opsi `Coba Lagi`.<br>4. *(Skenario C — Idempotensi Submit Akhir)* Pulihkan jaringan lambat (3G), lakukan *double-tap* pada **Simpan rencanamu**, lalu verifikasi rencana tersimpan tepat 1x di server tanpa duplikasi profil/jadwal dan pengguna masuk Beranda. |
| **Expected Result** | 1. Saat *offline* atau *timeout* >10 detik, aplikasi **tidak** *crash* / *infinite loading* dan 100% input onboarding tetap aman di state lokal.<br>2. Saat koneksi pulih, pengguna dapat langsung retry **Simpan rencanamu** tanpa mengisi ulang Bagian 1–3.<br>3. *Double-tap* pada submit akhir hanya menghasilkan tepat 1 transaksi penyimpanan (idempoten). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada tahap akhir Onboarding (`Simpan rencanamu`) dengan data Bagian 1–3 lengkap, **When** terjadi kondisi *offline*, *timeout* >10 detik (via *Charles Proxy/mitmproxy*), atau *double-tap* submit akhir, **Then** (1) pesan error + tombol `Coba Lagi` tampil dalam ≤10 detik tanpa *crash*/*infinite spinner*, (2) 100% data onboarding tetap utuh untuk di-retry saat online, dan (3) penyimpanan akhir bersifat idempoten (tepat `1` rencana tersimpan di server). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |
---

## 1.6 Detail Test Case — Onboarding Tambahan (UCJ & RBT: TC-ONB-01 s.d. TC-ONB-20)

> **Catatan Konsolidasi & Observasi Real Device (`mobile-mcp`):** Bagian ini menggabungkan 20 Test Case unik tambahan (`8 UCJ` + `12 RBT`) dari observasi langsung alur *live* Onboarding 9 tahap pada perangkat nyata (`RMX1971`, `ai.oyentembusptn.app` v1.0.0) tanpa duplikasi dengan `TC-LOG-01` s.d. `TC-SGN-27` (kasus *offline/double-tap* final submit sudah tercakup pada `TC-SGN-27`, sedangkan validasi input *free-text* sudah dikonsolidasikan pada `TC-SGN-23`).
> - **Anomali Risiko Kritis Baru Teramati:** (1) Timer Skill Scan terus berjalan di latar belakang saat modal konfirmasi keluar terbuka (`00:54` → `00:26`), (2) Timer berhenti di `00:00` berwarna merah/oranye tanpa *auto-advance* maupun penguncian opsi, (3) Klaim *"Hanya 5 menit"* bertentangan dengan timer aktual `01:00` × 7 soal (= 7 menit), (4) Pola *auth-last* Google-only SSO tanpa fallback login lain berisiko tinggi menimbulkan kehilangan state atau tabrakan akun di Step 9.

### 1.6.1 User Critical Journey Tambahan (TC-ONB-01 s.d. TC-ONB-08)

---

### TC-ONB-01 — End-to-End Golden Path: Penyelesaian Penuh Onboarding dengan Skill Scan & Asesmen Matematika Dasar hingga Masuk Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-01` |
| **Risk Mapping** | `RISK-OB-01` \| **Risk Level:** `Critical` (`L:5 × I:5 = 25`) |
| **Modul / Fitur** | Onboarding — End-to-End Golden Path (Step 1 s.d. Step 9 → Beranda) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `Critical` |
| **Referensi PRD / Observasi** | PRD §4.3, §5.1–§5.6, HOME §4.2; Observasi Live Welcome → Step 9 |
| **Preconditions** | 1. Aplikasi terpasang bersih (*fresh install* / *clear data*) tanpa sesi login aktif.<br>2. Tersedia akun Google baru yang belum pernah terdaftar di Oyen Tembus PTN.<br>3. Koneksi internet stabil. |
| **Test Data** | - Nama Lengkap: `"Raka Pratama"`, Asal Sekolah: `"SMAN 8 Jakarta"`, Tahun Kelulusan: `"2026"`<br>- Target Ujian: `SNBT / UTBK`, Universitas Impian: `"Universitas Indonesia"`, Jurusan Impian: `"Ilmu Komputer"`<br>- Jadwal Belajar: Hari `Sen, Rab, Jum`, Waktu `Malam`, Durasi `1 jam`, Familiaritas: `Menengah`<br>- Skill Scan: Menjawab seluruh `7/7` soal; Matematika Dasar: Menjawab seluruh `7/7` soal. |
| **Test Steps** | 1. Buka aplikasi dan tekan **"Mulai sekarang"** pada Welcome Screen, lalu tekan **"Lanjut"** pada layar Intro Maskot Oyen.<br>2. Isi Step 2 (**Kenalan dulu yuk!**) dengan data valid lalu tekan **"Lanjut"**.<br>3. Pilih `SNBT / UTBK` pada Step 3, pilih Universitas & isi Jurusan pada Step 4, lengkapi jadwal belajar pada Step 5, dan pilih tingkat familiaritas pada Step 6.<br>4. Pada Step 7, tekan **"Mulai Skill Scan"** dan selesaikan seluruh `7/7` soal dengan menekan **"Lanjut"** hingga selesai.<br>5. Pada Step 8 (**Mari nilai kemampuan dasar matematika kamu!**), tekan **"Mulai sekarang"** dan selesaikan seluruh `7/7` soal hingga selesai.<br>6. Pada Step 9 (**Rencana belajarmu siap! 🎉**), tekan **"Lanjutkan dengan Google"** dan pilih akun Google baru.<br>7. Setelah masuk ke Beranda, periksa profil pengguna, target PTN/jurusan, jadwal belajar, dan *Learning Path* yang dihasilkan. |
| **Expected Result** | 1. Pengguna melewati seluruh 9 tahap Onboarding secara mulus dengan *progress bar* naik progresif hingga `100%`.<br>2. Kedua asesmen diagnostik (`7/7` Skill Scan dan `7/7` Matematika Dasar) tersimpan dan memengaruhi pemetaan kemampuan / *Learning Path* personal di Beranda.<br>3. Seluruh data profil, target ujian, PTN/jurusan impian, dan jadwal belajar dari Step 2–6 tersinkronisasi akurat pada halaman Profil & Beranda.<br>4. Pengguna dapat langsung memulai materi pertama pada *Learning Path* tanpa hambatan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru menyelesaikan Step 1–6 lalu mengerjakan penuh 7 soal Skill Scan dan 7 soal Matematika Dasar, **When** pengguna menyentuh selesai dan masuk via Google SSO di Step 9, **Then** kedua hasil diagnostik tersimpan terpisah, rekomendasi skor/Learning Path terpersonalisasi muncul, dan Beranda terbuka utuh dalam ≤10 detik. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-02 — End-to-End Fast-Track Path: Melewati Skill Scan & Asesmen Matematika Dasar hingga Pendaftaran Google SSO & Masuk Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-02` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding — End-to-End Fast-Track Journey (Double Skip) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `Critical` |
| **Referensi PRD / Observasi** | PRD §4.3, §5.1–§5.6, HOME §4.1; Observasi Live Step 7 & Step 8 (*"Lewati dulu"*) → Step 9 |
| **Preconditions** | 1. Aplikasi dalam kondisi *fresh install* / *clear data*.<br>2. Tersedia akun Google baru yang belum terdaftar. |
| **Test Data** | - Step 2–6: Data valid lengkap (`SNBT / UTBK`, `Institut Teknologi Bandung`, `Teknik Informatika`, jadwal `Sel, Kam` / `Sore` / `30 menit`, familiaritas `Pemula`).<br>- Step 7: Tekan **"Lewati dulu"**; Step 8: Tekan **"Lewati dulu"**. |
| **Test Steps** | 1. Jalankan alur Onboarding dari Welcome Screen → Intro → isi lengkap Step 2 s.d. Step 6.<br>2. Pada Step 7 (Skill Scan), tekan **"Lewati dulu"**.<br>3. Pada Step 8 (Asesmen Matematika Dasar), tekan **"Lewati dulu"**.<br>4. Verifikasi kemunculan Step 9 (**Rencana belajarmu siap! 🎉**) dengan *progress bar* `100%`.<br>5. Tekan **"Lanjutkan dengan Google"** dan autentikasi dengan akun Google baru.<br>6. Periksa Beranda dan Profil pengguna. |
| **Expected Result** | 1. Pengguna dapat menyelesaikan konversi akun melalui jalur cepat tanpa terjebak pada layar kosong atau error diagnostik.<br>2. Seluruh data Step 2–6 tersimpan lengkap di akun pengguna.<br>3. Beranda menampilkan *Learning Path* standar (*default*) dengan materi pertama siap dikerjakan serta opsi untuk mengambil Skill Scan di kemudian hari dari Beranda. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru melewati (*skip*) Skill Scan dan Asesmen Matematika Dasar pada Step 7–8, **When** pengguna menyelesaikan pendaftaran Google SSO di Step 9, **Then** pengguna langsung masuk Beranda tanpa error diagnostik kosong dan memperoleh Learning Path standar sesuai target ujian. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-03 — Alur Hybrid Onboarding: Mengerjakan Salah Satu Asesmen Diagnostik & Melewati Asesmen Lainnya hingga Tersimpan ke Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-03` |
| **Risk Mapping** | `RISK-OB-01` \| **Risk Level:** `Critical` (`L:5 × I:5 = 25`) |
| **Modul / Fitur** | Onboarding — Hybrid Diagnostic Branching (Step 7 & Step 8) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `High` |
| **Referensi PRD / Observasi** | PRD §5.5–§5.6, HOME §4.1–§4.2; Observasi Live Step 7 (Skill Scan) & Step 8 (Matematika Dasar) |
| **Preconditions** | 1. Aplikasi dalam kondisi *fresh install* / *clear data* untuk 2 skenario (A & B).<br>2. Tersedia 2 akun Google baru yang belum terdaftar. |
| **Test Data** | - **Skenario A:** Selesaikan `7/7` Skill Scan (Step 7) + tekan **"Lewati dulu"** pada Matematika Dasar (Step 8).<br>- **Skenario B:** Tekan **"Lewati dulu"** pada Skill Scan (Step 7) + selesaikan `7/7` Matematika Dasar (Step 8). |
| **Test Steps** | 1. Selesaikan Step 1 s.d. Step 6 dengan data profil valid.<br>2. Jalankan **Skenario A**, lanjutkan hingga registrasi Google SSO di Step 9, lalu cek Beranda & hasil personalisasi.<br>3. Ulangi dengan *clear data* untuk **Skenario B**, lanjutkan hingga registrasi Google SSO di Step 9, lalu cek Beranda & hasil personalisasi. |
| **Expected Result** | 1. Pada Skenario A dan Skenario B, transisi menuju Step 9 berjalan normal tanpa error atau ketergantungan wajib antar kedua asesmen.<br>2. Hasil asesmen yang dikerjakan tersimpan akurat dan tecermin pada rekomendasi awal *Learning Path*, sedangkan asesmen yang dilewati tidak menghasilkan nilai `NaN`/`0` palsu maupun memblokir akses Beranda. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru memilih jalur hybrid (hanya mengerjakan Skill Scan dan melewati Matematika Dasar, atau sebaliknya), **When** pengguna menyelesaikan Step 9 Google SSO, **Then** skor asesmen yang dikerjakan tersimpan valid sementara asesmen yang dilewati ditandai *skipped* tanpa error *null* atau *crash* di Beranda. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-04 — Alur Pengguna Gap Year ("Sudah Lulus (Gap Year)") dengan Multi-Ujian & Penyesuaian Label Dinamis Step 6

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-04` |
| **Risk Mapping** | `RISK-OB-04` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Segmen Gap Year & Multi-Exam Selection (Step 2, 3, 6) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `High` |
| **Referensi PRD / Observasi** | PRD §5.1–§5.2; Observasi Live Step 2 (`Sudah Lulus (Gap Year)`), Step 3 (multi-select), Step 6 (judul dinamis ujian) |
| **Preconditions** | 1. Pengguna berada pada layar Step 2 (**Kenalan dulu yuk!**).<br>2. Tersedia akun Google baru untuk menyelesaikan registrasi. |
| **Test Data** | - Tahun Kelulusan: `Sudah Lulus (Gap Year)`<br>- Target Ujian Step 3: Pilih 2 ujian sekaligus (`SNBT / UTBK` + `Ujian Mandiri`)<br>- Familiaritas Step 6: `Dasar` |
| **Test Steps** | 1. Pada Step 2, isi Nama & Asal Sekolah lalu pilih **`Sudah Lulus (Gap Year)`** pada *bottom sheet* Tahun Kelulusan SMA/SMK dan tekan **"Lanjut"**.<br>2. Pada Step 3, pilih lebih dari satu ujian (`SNBT / UTBK` dan `Ujian Mandiri`), lalu tekan **"Lanjut"**.<br>3. Lengkapi Step 4 dan Step 5.<br>4. Amati teks judul pertanyaan pada Step 6 (**Seberapa familiar kamu dengan materi ...?**) dan pilih tingkat familiaritas.<br>5. Selesaikan Onboarding hingga Step 9 dan periksa profil pengguna di Beranda. |
| **Expected Result** | 1. Opsi `Sudah Lulus (Gap Year)` tersimpan valid tanpa ditolak sebagai format tahun numerik tidak valid.<br>2. Judul dinamis pada Step 6 menampilkan nama ujian yang relevan dan terbaca rapi (tidak terpotong, tidak kosong, dan tidak menampilkan placeholder mentah).<br>3. Setelah registrasi di Step 9, status Gap Year dan seluruh target ujian terpilih tersimpan konsisten di profil & *Learning Path*. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-05 — Navigasi Mundur (Back Traversal) Lintas Tahap Onboarding (Step 9 → Step 2) dan Persistensi Perubahan Data Input

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-05` |
| **Risk Mapping** | `RISK-OB-05` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Navigasi Mundur & Revisi Data Pengguna (Step 2 s.d. Step 9) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `High` |
| **Referensi PRD / Observasi** | PRD §5.1–§5.5; Observasi Live tombol Back `<-` tersedia di setiap tahap Step 2–9 |
| **Preconditions** | 1. Pengguna telah mengisi seluruh Step 2 s.d. Step 6, melewati Step 7 & Step 8, dan kini berada di Step 9 (**Rencana belajarmu siap! 🎉**). |
| **Test Data** | - Awal: PTN `Universitas Indonesia`, Jurusan `Ilmu Komputer`, Durasi `30 menit`, Familiaritas `Pemula`.<br>- Revisi: PTN `Universitas Gadjah Mada`, Jurusan `Kedokteran`, Durasi `2 jam`, Familiaritas `Mahir`. |
| **Test Steps** | 1. Dari Step 9, tekan tombol Back `<-` berulang kali mundur melalui Step 8 → Step 7 → Step 6 → Step 5 → Step 4 → Step 3 → Step 2.<br>2. Pada setiap tahap yang dilewati mundur, verifikasi apakah seluruh nilai yang sebelumnya diisi masih tetap terpilih/terisi.<br>3. Ubah data pada Step 4 (PTN & Jurusan), Step 5 (Durasi belajar), dan Step 6 (Familiaritas) sesuai *Test Data Revisi*.<br>4. Maju kembali ke Step 9, selesaikan pendaftaran Google SSO, lalu verifikasi data yang tersimpan di Profil & *Learning Path*. |
| **Expected Result** | 1. Navigasi mundur berjalan berurutan sesuai *stack* halaman Onboarding tanpa melompat atau reset ke Welcome Screen.<br>2. Seluruh input pengguna tetap tersimpan selama navigasi mundur.<br>3. Perubahan terbaru (data revisi) berhasil menimpa data lama dan menjadi acuan final rencana belajar yang tersimpan pasca registrasi di Step 9. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-06 — Jalur Pengguna Eksisting via "Saya sudah punya akun" dari Welcome Screen Melewati Seluruh Kuesioner Onboarding Langsung ke Beranda

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-06` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding / Login — Returning User Fast Entry |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `High` |
| **Referensi PRD / Observasi** | PRD §4.2, §4.4; Observasi Live Welcome Screen (*"Saya sudah punya akun"*) → Modal *"Selamat datang kembali"* |
| **Preconditions** | 1. Tersedia akun Google yang sudah pernah menyelesaikan Onboarding dan memiliki progres belajar/profil tersimpan.<br>2. Aplikasi baru dipasang ulang (*reinstall*) atau *clear data* pada perangkat. |
| **Test Data** | Akun Google eksisting yang sudah terdaftar (sudah pernah menyelesaikan Onboarding). |
| **Test Steps** | 1. Buka aplikasi hingga tampil Welcome Screen (**Wujudkan impian PTN kamu bersama Oyen!**).<br>2. Tekan tombol **"Saya sudah punya akun"**.<br>3. Pada *bottom sheet* **"Selamat datang kembali"**, tekan **"Lanjutkan dengan Google"**.<br>4. Pilih akun Google eksisting yang sudah terdaftar.<br>5. Amati halaman tujuan serta data profil & progres belajar pengguna. |
| **Expected Result** | 1. Pengguna langsung diarahkan ke halaman **Beranda** tanpa dipaksa mengisi ulang Step 2–9 Onboarding.<br>2. Seluruh data profil, target PTN/jurusan, *Learning Path*, dan progres belajar sebelumnya dimuat utuh dari server. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna eksisting yang sudah memiliki rencana belajar membuka Welcome Screen, **When** pengguna mengetuk CTA `Saya sudah punya akun` dan memilih akun Google terdaftar, **Then** aplikasi langsung memuat profil & Beranda dalam ≤5 detik tanpa menampilkan satupun langkah Onboarding. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-07 — Keluar di Tengah Skill Scan via Modal "Keluar & Lewati" Lalu Melanjutkan Onboarding hingga Selesai

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-07` |
| **Risk Mapping** | `RISK-OB-01` \| **Risk Level:** `Critical` (`L:5 × I:5 = 25`) |
| **Modul / Fitur** | Onboarding — Mid-Quiz Abort Recovery (Skill Scan → Step 8 → Step 9) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `Medium` |
| **Referensi PRD / Observasi** | PRD §5.5, HOME §4.1; Observasi Live tombol `X` Q2 → Modal *"Keluar dari Skill Scan?"* (*"Keluar & Lewati"*) → Step 8 |
| **Preconditions** | 1. Pengguna baru berada pada soal ke-2 (`2/7`) Oyen Skill Scan setelah menjawab soal ke-1 (`1/7`). |
| **Test Data** | Jawab Q1 (pilihan A–E), tekan **"Lanjut"** ke Q2 → pada Q2, tekan `X` → pilih **"Keluar & Lewati"**. |
| **Test Steps** | 1. Pada Q2 Skill Scan, ketuk ikon tutup `X` di pojok kiri atas.<br>2. Verifikasi munculnya modal **"Keluar dari Skill Scan?"** beserta pesan *"Progressmu akan hilang dan kamu bisa lanjut tanpa Skill Scan"*.<br>3. Tekan tombol **"Keluar & Lewati"**.<br>4. Lanjutkan Step 8 (lewati atau kerjakan) hingga menyelesaikan registrasi Google SSO di Step 9.<br>5. Cek halaman Beranda dan status ketersediaan Skill Scan. |
| **Expected Result** | 1. Setelah memilih **"Keluar & Lewati"**, pengguna langsung diarahkan secara mulus ke Step 8 (**Mari nilai kemampuan dasar matematika kamu!**).<br>2. Pengguna dapat menyelesaikan pendaftaran hingga Beranda dengan *Learning Path* standar.<br>3. Di Beranda, Skill Scan tetap berstatus belum selesai (*available*) dan dapat dikerjakan ulang dari awal kapan pun pengguna siap. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru sedang mengerjakan soal ke-2/3 Skill Scan, **When** pengguna mengetuk tombol keluar dan memilih `Keluar & Lewati` pada modal konfirmasi, **Then** sesi Skill Scan dihentikan bersih, pengguna diarahkan ke Step 8–9 tanpa error, dan registrasi Google berhasil masuk Beranda dengan Learning Path standar. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-08 — Akses Dokumen Legal ("Syarat & Ketentuan" & "Kebijakan Privasi") dari Step 9 & Modal Login Tanpa Kehilangan State Onboarding

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-08` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding & Login — Legal Compliance Links (Terms & Privacy Policy) |
| **Pendekatan / Prioritas** | `User Critical Journey` \| `Medium` |
| **Referensi PRD / Observasi** | PRD §4.2–§4.3; Observasi Live tautan **Syarat & Ketentuan** & **Kebijakan Privasi** pada Modal Login & Step 9 |
| **Preconditions** | 1. Pengguna telah menyelesaikan Step 2 s.d. Step 8 dan berada di Step 9 (**Rencana belajarmu siap! 🎉**).<br>2. Koneksi internet aktif. |
| **Test Data** | Tautan: **Syarat & Ketentuan** dan **Kebijakan Privasi** di bawah tombol **"Lanjutkan dengan Google"**. |
| **Test Steps** | 1. Pada Step 9, ketuk tautan **"Syarat & Ketentuan"**.<br>2. Verifikasi konten terbuka (in-app WebView/browser) dan dapat dibaca, lalu kembali ke aplikasi.<br>3. Ketuk tautan **"Kebijakan Privasi"**, verifikasi konten terbuka, lalu kembali ke aplikasi.<br>4. Lanjutkan tekan **"Lanjutkan dengan Google"** untuk menyelesaikan registrasi.<br>5. *(Ulangi juga akses kedua tautan dari Modal **"Selamat datang kembali"** di Welcome Screen).* |
| **Expected Result** | 1. Kedua tautan membuka halaman Syarat & Ketentuan serta Kebijakan Privasi Oyen Tembus PTN yang valid (tidak 404, tidak *blank*, tidak *crash*).<br>2. Saat kembali dari kedua tautan tersebut, pengguna tetap berada di Step 9 dengan seluruh data Onboarding (Step 2–8) tetap utuh dan dapat menyelesaikan pendaftaran dengan sukses. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di Step 9 Onboarding atau Modal Login setelah mengisi data Step 2–8, **When** pengguna membuka tautan `Syarat & Ketentuan` dan `Kebijakan Privasi` lalu menekan kembali, **Then** dokumen legal terbuka tanpa error dan 100% progres/input Onboarding Step 2–8 tetap utuh tidak ter-reset. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### 1.6.2 Risk-Based Testing Tambahan (TC-ONB-09 s.d. TC-ONB-20)

---

### TC-ONB-09 — Risiko Timer Skill Scan Tidak Berhenti (Background Leak) Saat Modal Konfirmasi "Keluar dari Skill Scan?" Terbuka

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-09` |
| **Risk Mapping** | `RISK-OB-11` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan (Timer State Management) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Critical` *(Likelihood: High \| Impact: High)* |
| **Risk Rationale & Observasi Live** | **Temuan Live MCP:** Saat ikon `X` ditekan pada Q2 Skill Scan (`00:54`), modal **"Keluar dari Skill Scan?"** muncul, namun saat tombol **"Lanjutkan Tes"** ditekan setelah ±28 detik, sisa waktu merosot ke `00:26`. Jika pengguna tak sengaja menekan `X` atau membaca modal, waktu tes berkurang secara tidak adil dan merusak validitas asesmen diagnostik. |
| **Preconditions** | 1. Pengguna berada pada salah satu soal Skill Scan (`1/7` s.d. `7/7`) dengan timer `01:00` sedang berjalan aktif. |
| **Test Data** | Durasi jeda saat modal terbuka: `15–20 detik`. |
| **Test Steps** | 1. Catat sisa waktu *countdown* pada soal Skill Scan saat ini (mis. `00:52`).<br>2. Ketuk ikon `X` di pojok kiri atas sehingga modal **"Keluar dari Skill Scan?"** terbuka.<br>3. Tunggu selama `15–20 detik` tanpa menekan tombol apa pun pada modal.<br>4. Tekan tombol **"Lanjutkan Tes"**.<br>5. Bandingkan sisa waktu *countdown* sebelum modal dibuka dengan setelah kembali ke soal. |
| **Expected Result** | 1. Timer *countdown* **dijeda (*paused*)** selama modal **"Keluar dari Skill Scan?"** terbuka sehingga sisa waktu saat kembali tidak berkurang.<br>2. Tidak terjadi lonjakan waktu negatif atau *crash* saat modal ditutup kembali. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada soal Skill Scan dengan timer aktif (mis. `00:54`), **When** pengguna membuka modal konfirmasi `Keluar dari Skill Scan?` selama 20–30 detik lalu memilih batal keluar, **Then** timer berhenti (*paused*) selama modal terbuka (selisih ≤1 detik dari waktu sebelum modal dibuka, bukan *background leak* seperti `00:54 → 00:26`). |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-10 — Risiko Kegagalan Penegakan Batas Waktu (00:00 Stall) pada Soal Skill Scan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-10` |
| **Risk Mapping** | `RISK-OB-11` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan (Timeout Enforcement) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Critical` *(Likelihood: High \| Impact: High)* |
| **Risk Rationale & Observasi Live** | **Temuan Live MCP:** Ketika *countdown* `01:00` pada Q2 Skill Scan habis mencapai `00:00`, indikator berubah merah/oranye tetapi layar **tidak melakukan *auto-advance*, tidak mengunci opsi jawaban, dan tidak menampilkan notifikasi waktu habis**. Pengguna dapat berpikir tanpa batas setelah `00:00` sehingga validitas waktu tes rusak. |
| **Preconditions** | 1. Pengguna berada pada soal Skill Scan (`1/7` s.d. `7/7`) dengan *countdown* `01:00` berjalan. |
| **Test Data** | Kondisi A: Tidak memilih opsi apa pun hingga `00:00`.<br>Kondisi B: Sudah memilih satu opsi (mis. `A`) tetapi tidak menekan **"Lanjut"** hingga `00:00`. |
| **Test Steps** | 1. Pada Q1 (Kondisi A), biarkan timer berjalan dari `01:00` hingga mencapai `00:00` tanpa memilih opsi jawaban apa pun.<br>2. Amati respons sistem selama `10 detik` setelah `00:00`, lalu coba pilih salah satu opsi (`A–E`) dan tekan **"Lanjut"**.<br>3. Pada Q2 (Kondisi B), pilih satu opsi tanpa menekan **"Lanjut"** hingga timer menyentuh `00:00`, lalu amati respons sistem. |
| **Expected Result** | 1. Tepat saat waktu mencapai `00:00`, sistem **menegakkan batas waktu secara konsisten**: otomatis mengunci input soal tersebut dan berpindah (*auto-advance*) ke soal berikutnya (mencatat *unanswered* pada Kondisi A atau menyimpan pilihan aktif pada Kondisi B) disertai umpan balik visual waktu habis.<br>2. Soal tidak dibiarkan menggantung (*stall*) tanpa batas pada `00:00` dengan opsi jawaban yang masih bebas diubah. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada soal Skill Scan berwaktu `01:00`, **When** hitung mundur timer mencapai tepat `00:00`, **Then** input opsi jawaban langsung terkunci dalam ≤1 detik dan sistem otomatis berpindah (*auto-advance*) ke soal berikutnya atau menampilkan dialog waktu habis tanpa *stall* di `00:00`. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-11 — Risiko Ketidaksesuaian Klaim Durasi "Hanya 5 menit" vs Akumulasi Timer Aktual Skill Scan (7 × 01:00 = 7 Menit)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-11` |
| **Risk Mapping** | `RISK-OB-11` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Oyen Skill Scan (Duration Copy vs Actual Timer Logic) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `High` *(Likelihood: High \| Impact: Medium)* |
| **Risk Rationale & Observasi Live** | **Temuan Live MCP:** Layar interstitial Step 7 menyatakan *"Hanya 5 menit, bisa dilewati kapan saja"*, namun pada layar kuis aktual Q1 dan Q2 masing-masing mereset timer ke `01:00` (`7 soal × 1 menit = 7 menit`). Ketidakkonsistenan antara batas total 5 menit dan timer per soal berisiko membuat tes berakhir prematur di menit ke-5 atau menyesatkan ekspektasi pengguna. |
| **Preconditions** | 1. Pengguna berada pada layar Step 7 penawaran Skill Scan dan siap memulai seluruh `7/7` soal. |
| **Test Data** | Waktu pengerjaan per soal ±50 detik sehingga melewati total 5 menit sebelum soal ke-7 selesai. |
| **Test Steps** | 1. Catat klaim durasi pada layar Step 7 (*"Hanya 5 menit"*).<br>2. Tekan **"Mulai Skill Scan"** dan catat nilai awal timer pada setiap soal mulai `1/7` hingga `7/7`.<br>3. Kerjakan Q1 s.d. Q6 masing-masing sekitar `50–55 detik` (total kumulatif > 5 menit), lalu amati perilaku timer saat memasuki Q6 dan Q7. |
| **Expected Result** | 1. Durasi timer aktual konsisten dengan informasi yang dijanjikan kepada pengguna (baik melalui global countdown `05:00` maupun penyelarasan copy durasi ke `7 menit`).<br>2. Tidak terjadi pemutusan paksa (*force-submit*) tak terduga di menit ke-5 apabila timer ditampilkan sebagai `01:00` independen per soal. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna melihat layar interstitial Step 7 Skill Scan, **When** pengguna membandingkan klaim durasi pada UI dengan total akumulasi waktu 7 soal aktual, **Then** klaim durasi interstitial konsisten 100% dengan jumlah soal × durasi per soal (tidak terjadi kontradiksi *"Hanya 5 menit"* vs `7 × 01:00 = 7 menit`). |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-12 — Risiko Kehilangan Seluruh Data Onboarding (Step 2–8) Saat Pembatalan atau Kegagalan Google SSO di Step 9

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-12` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding — Step 9 Auth-Last Registration Gate (Google SSO Cancel/Error) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Critical` *(Likelihood: High \| Impact: Critical)* |
| **Risk Rationale & Observasi Live** | **Arsitektur Auth-Last Live:** Seluruh data personalisasi (Step 2–6) hingga 14 soal asesmen (Step 7–8) dikumpulkan **sebelum** autentikasi di Step 9. Jika pengguna membatalkan Google Account Picker atau OAuth gagal sementara di Step 9, hilangnya seluruh progres 8 tahap Onboarding langsung memicu *funnel drop-off* tinggi. |
| **Preconditions** | 1. Pengguna baru telah mengisi Step 2–6 dan menyelesaikan (atau melewati) Step 7–8 hingga berada di Step 9 (**Rencana belajarmu siap! 🎉**). |
| **Test Data** | Aksi 1: Ketuk **"Lanjutkan dengan Google"** → batalkan dialog Google Account Picker (tap di luar modal / tekan Back).<br>Aksi 2: Ulangi ketuk **"Lanjutkan dengan Google"** → pilih akun Google valid. |
| **Test Steps** | 1. Pada Step 9, tekan **"Lanjutkan dengan Google"** hingga muncul dialog pemilihan akun Google.<br>2. Batalkan dialog pemilihan akun Google tanpa memilih akun apa pun.<br>3. Verifikasi layar yang tampil dan tekan tombol Back `<-` untuk mengecek apakah data Step 2–6 masih utuh, lalu kembali ke Step 9.<br>4. Tekan kembali **"Lanjutkan dengan Google"** dan pilih akun Google baru yang valid.<br>5. Setelah masuk Beranda, verifikasi apakah seluruh data Step 2–8 tersimpan. |
| **Expected Result** | 1. Pembatalan Google Account Picker mengembalikan pengguna dengan aman ke Step 9 tanpa *crash*, tanpa *infinite loading*, dan **tanpa menghapus data Onboarding Step 2–8**.<br>2. Percobaan ulang **"Lanjutkan dengan Google"** langsung berhasil mendaftarkan akun beserta seluruh data profil, preferensi belajar, dan hasil diagnostik secara utuh. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru telah mengisi lengkap data Step 2–8 dan tiba di Step 9 (*Auth-Last Gate*), **When** pengguna membatalkan Google Account Picker atau OAuth gagal/timeout >10 detik, **Then** sistem menampilkan pesan error ramah dalam ≤10 detik dan mempertahankan 100% data Step 2–8 di state lokal sehingga retry Google Sign-In berhasil tanpa mengisi ulang. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-13 — Risiko Tabrakan & Penimpaan Data Saat Pengguna Baru Mengisi Onboarding (Step 2–8) Lalu Memilih Akun Google Eksisting di Step 9

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-13` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding — Account Collision & Existing Profile Integrity (Step 9) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Critical` *(Likelihood: Medium \| Impact: Critical)* |
| **Risk Rationale & Observasi Live** | Pada Welcome Screen, pengguna lama yang lupa status akunnya sangat mungkin menekan CTA utama **"Mulai sekarang"**, mengisi data Onboarding baru yang berbeda di Step 2–8, lalu login dengan akun Google yang **sudah terdaftar** di Step 9. Risiko fatal: data historis (XP, riwayat Tryout, status Premium, profil lama) tertimpa diam-diam atau server mengembalikan error `409`/`500`. |
| **Preconditions** | 1. Tersedia akun Google eksisting (Akun A) dengan profil lama (mis. PTN `UI`, XP > 0, riwayat latihan/Premium).<br>2. Aplikasi dalam kondisi *clear data* (seolah pengguna baru). |
| **Test Data** | - Input Step 2–6 baru (berbeda dari Akun A): Nama `"Akun Baru Test"`, PTN `"Universitas Airlangga"`, Jurusan `"Hukum"`, Jadwal berbeda.<br>- Autentikasi Step 9: Pilih **Akun A** (yang sudah terdaftar). |
| **Test Steps** | 1. Dari Welcome Screen, tekan **"Mulai sekarang"** (bukan *"Saya sudah punya akun"*).<br>2. Lengkapi Step 2–6 dengan data yang berbeda dari profil lama Akun A, lalu lanjut hingga Step 9.<br>3. Pada Step 9, tekan **"Lanjutkan dengan Google"** dan pilih **Akun A**.<br>4. Amati respons aplikasi (apakah tampil pesan informasi akun sudah terdaftar / opsi konfirmasi / masuk Beranda).<br>5. Periksa Profil, *Learning Path*, XP, riwayat latihan, dan status Premium pada Akun A. |
| **Expected Result** | 1. Aplikasi menangani tabrakan akun secara anggun (*graceful handling*) tanpa *crash* atau stuck pada loading.<br>2. Progres kritis historis Akun A (XP, riwayat Tryout, status langganan Premium) **tidak hilang atau rusak**.<br>3. Kebijakan atas profil baru vs lama berjalan deterministik dan transparan (mis. menampilkan pemberitahuan akun sudah terdaftar & memuat profil eksisting atau meminta konfirmasi sebelum memperbarui preferensi). |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru mengisi Step 2–8 dengan target baru lalu di Step 9 memilih akun Google yang sudah terdaftar sebelumnya, **When** backend mendeteksi *account collision*, **Then** sistem tidak diam-diam menimpa data akun lama maupun gagal *silent*; sistem menampilkan konfirmasi eksplisit (muat akun lama vs perbarui rencana) dengan integritas data terjaga. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-14 — Risiko Single Point of Failure (Google-Only SSO) Saat Perangkat Tanpa Akun Google, Play Services Bermasalah, atau Offline

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-14` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding & Login — Auth Resilience (Google-Only SSO SPOF) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Critical` *(Likelihood: Medium \| Impact: Critical)* |
| **Risk Rationale & Observasi Live** | **Observasi Live:** Baik modal **"Selamat datang kembali"** maupun Step 9 hanya menyediakan **satu metode autentikasi** (**"Lanjutkan dengan Google"**) tanpa opsi email/password. Kegagalan dependensi Google Play Services, ketiadaan akun Google di perangkat, atau kondisi offline pada titik gerbang ini berisiko memblokir total akuisisi pengguna. |
| **Environment & Testability Tools** | `Environment & Tools`: Emulator/device tanpa akun Google aktif atau Play Services nonaktif + *Android Network Link Conditioner* / *Airplane Mode* untuk simulasi *offline*. |
| **Preconditions** | 1. Pengguna berada di Modal Login (Welcome Screen) dan/atau Step 9 (**Rencana belajarmu siap! 🎉**). |
| **Test Data** | - **Kondisi 1:** Mode Pesawat / koneksi internet dimatikan total.<br>- **Kondisi 2:** Perangkat tanpa akun Google tertaut (atau Google Play Services dinonaktifkan/outdated). |
| **Test Steps** | 1. Pada Step 9, aktifkan Mode Pesawat (offline), lalu ketuk **"Lanjutkan dengan Google"**.<br>2. Amati pesan error, *loading state*, dan kemampuan tombol untuk dicoba ulang setelah internet dinyalakan kembali.<br>3. Ulangi pada Modal **"Selamat datang kembali"**.<br>4. Uji pula pada perangkat tanpa akun Google aktif saat menekan **"Lanjutkan dengan Google"**. |
| **Expected Result** | 1. Aplikasi menampilkan pesan error yang jelas dan dapat dipahami pengguna (mis. gangguan koneksi internet / layanan Google tidak tersedia) — bukan *crash*, *blank screen*, atau *spinner* tanpa batas.<br>2. Setelah koneksi dipulihkan atau akun Google ditambahkan, tombol **"Lanjutkan dengan Google"** kembali aktif dan seluruh state Onboarding Step 2–8 masih dapat diselesaikan tanpa mengulang dari awal. |
| **Acceptance Criteria (Given/When/Then)** | **Given** perangkat Android berada dalam kondisi tanpa akun Google aktif, Google Play Services bermasalah, atau jaringan *offline*, **When** pengguna menekan `Lanjut dengan Google` di Login atau Step 9, **Then** aplikasi tidak *crash* maupun *infinite spinner*; dalam ≤10 detik muncul pesan diagnostik jelas + opsi `Coba Lagi` / arahan tambah akun Google. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-15 — Risiko OS Process Kill / Force-Close di Tengah Onboarding & Sinkronisasi Timer Skill Scan Saat Kunci Layar / Background

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-15` |
| **Risk Mapping** | `RISK-OB-05` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding & Skill Scan — OS Process Kill & Lock-Screen Timer Sync |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `High` *(Likelihood: High \| Impact: High)* |
| **Risk Rationale & Observasi Live** | Fokus khusus *lifecycle* OS & kunci layar (terpisah tegas dari `TC-SGN-27` yang khusus menguji *offline/timeout* & idempotensi submit akhir): pada perangkat Android dengan RAM terbatas, OS dapat melakukan *force-close / process kill* di tengah Onboarding (Step 5/Step 7) atau pengguna mengunci layar selama 30 detik di tengah soal berwaktu Skill Scan. Risiko: *crash* saat *relaunch*, data korup, atau timer Skill Scan *desync* / negatif. |
| **Environment & Testability Tools** | `Lifecycle Tools`: Android Developer Options (`Don't keep activities`) & `adb shell am force-stop ai.oyentembusptn.app` / *lock screen* 30 detik. |
| **Preconditions** | 1. Skenario A: Pengguna sedang mengerjakan Q3 Skill Scan (`01:00`).<br>2. Skenario B: Pengguna berada di Step 5 (Jadwal Belajar) dan di Q3 Skill Scan dengan *Don't keep activities* aktif atau dilakukan *force-stop* sistem. |
| **Test Data** | - Kunci layar selama `30 detik` di tengah Q3 Skill Scan.<br>- *Force-close* / hapus aplikasi dari *Recent Apps* di Step 5 dan di Q3 Skill Scan. |
| **Test Steps** | 1. Pada Q3 Skill Scan (mis. sisa `00:50`), kunci layar perangkat selama `30 detik` lalu buka kembali; amati tampilan soal, opsi jawaban, dan sinkronisasi timer.<br>2. Saat berada di Step 5 (setelah mengisi Step 2–4), lakukan *force-close* aplikasi dari *Recent Apps* lalu buka kembali.<br>3. Lakukan *force-close* saat berada di Q3 Skill Scan lalu buka kembali aplikasi. |
| **Expected Result** | 1. Setelah buka kunci layar pada Skill Scan, layar tidak *freeze/crash* dan timer tersinkronisasi wajar (tidak negatif / tidak macet).<br>2. Setelah *process kill / force-close*, aplikasi pulih secara deterministik (baik memulihkan *draft* tahap terakhir maupun kembali bersih ke Welcome Screen tanpa *crash* atau state setengah korup). |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-16 — Risiko Stale State / Ketidaksinkronan Saat Mengubah Target Ujian di Step 3 Setelah Memilih Familiaritas di Step 6

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-16` |
| **Risk Mapping** | `RISK-OB-04` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Cross-Step Data Dependency (Step 3 ↔ Step 6) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `High` *(Likelihood: Medium \| Impact: High)* |
| **Risk Rationale & Observasi Live** | **Observasi Live:** Step 6 menampilkan pertanyaan yang terikat dinamis pada target ujian Step 3 (*"Seberapa familiar kamu dengan materi SNBT / UTBK?"*). Jika pengguna kembali dari Step 6 ke Step 3 dan mengganti ujian ke jenis lain (mis. `Ujian Kedinasan`), state familiaritas lama atau label judul yang belum di-refresh berisiko menghasilkan *Learning Path* yang salah sasaran. |
| **Preconditions** | 1. Pengguna telah memilih `SNBT / UTBK` di Step 3, melengkapi Step 4–5, dan telah memilih level `Mahir` di Step 6. |
| **Test Data** | - Ujian Awal (Step 3): `SNBT / UTBK` → Familiaritas (Step 6): `Mahir`.<br>- Perubahan (Step 3): Batalkan centang `SNBT / UTBK`, pilih `Ujian Kedinasan` (atau `TKA`). |
| **Test Steps** | 1. Dari Step 6 (setelah memilih `Mahir` untuk `SNBT / UTBK`), tekan tombol Back `<-` hingga kembali ke Step 3.<br>2. Hapus pilihan `SNBT / UTBK` dan pilih `Ujian Kedinasan`, lalu tekan **"Lanjut"** melewati Step 4 dan Step 5 kembali ke Step 6.<br>3. Periksa judul pertanyaan pada Step 6 dan status seleksi familiaritas (`Mahir` vs reset).<br>4. Lanjutkan hingga Step 9 dan periksa kesesuaian target ujian + tingkat familiaritas di Beranda. |
| **Expected Result** | 1. Judul Step 6 langsung diperbarui sesuai ujian baru (**Ujian Kedinasan**) — tidak lagi menampilkan teks usang `SNBT / UTBK`.<br>2. Status familiaritas tidak membawa data yatim (*orphaned state*) dari ujian yang telah dihapus; data akhir yang dikirim ke server sepenuhnya konsisten dengan ujian terbaru yang dipilih. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-17 — Risiko Penekanan Tombol Hardware / Gesture Back Android Selama Skill Scan & Asesmen Matematika Dasar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-17` |
| **Risk Mapping** | `RISK-OB-05` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Diagnostic Quiz Navigation Guard (System Back) |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `High` *(Likelihood: High \| Impact: High)* |
| **Risk Rationale & Observasi Live** | **Observasi Live:** Layar Skill Scan sengaja menghilangkan tombol Back UI dan hanya menyediakan tombol `X` yang memunculkan modal konfirmasi *"Keluar dari Skill Scan?"*. Namun pada perangkat Android, pengguna terbiasa menekan tombol/gesture **System Back**. Jika System Back tidak di-intercept, pengguna dapat tidak sengaja membatalkan tes tanpa konfirmasi atau kembali ke soal sebelumnya untuk memanipulasi jawaban. |
| **Preconditions** | 1. Pengguna sedang mengerjakan Q2 (`2/7`) pada Oyen Skill Scan (dan pada pengujian kedua sedang di Q2 Asesmen Matematika Dasar). |
| **Test Data** | Aksi: Tekan tombol *hardware Back* / lakukan *edge-swipe Back gesture* Android saat berada di Q2. |
| **Test Steps** | 1. Jawab Q1 Skill Scan lalu tekan **"Lanjut"** ke Q2.<br>2. Pada Q2, lakukan aksi **System Back** Android (bukan mengetuk ikon `X`).<br>3. Amati respons layar (apakah memunculkan modal konfirmasi keluar, kembali ke Q1, atau keluar langsung ke Step 7).<br>4. Ulangi langkah yang sama saat berada di Q2 Asesmen Matematika Dasar (Step 8). |
| **Expected Result** | 1. Aksi **System Back** di-intercept secara konsisten sehingga memunculkan modal konfirmasi **"Keluar dari Skill Scan?"** (atau konfirmasi setara pada Matematika Dasar), **bukan** keluar diam-diam maupun mengizinkan kembali ke Q1 yang sudah lewat waktu.<br>2. Tidak terjadi kerusakan *back stack* maupun *crash*. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-18 — Risiko Double-Tap / Rapid-Tap Tombol "Lanjut" pada Soal Skill Scan & Asesmen Matematika Dasar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-18` |
| **Risk Mapping** | `RISK-OB-05` \| **Risk Level:** `High` (`L:4 × I:4 = 16`) |
| **Modul / Fitur** | Onboarding — Diagnostic Quiz Submission Debounce & Race Condition |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `High` *(Likelihood: High \| Impact: Medium)* |
| **Risk Rationale & Observasi Live** | Fokus khusus *rapid-tap* pada kuis diagnostik (terpisah tegas dari *double-tap* submit akhir di `TC-SGN-27`): pada soal berwaktu `01:00`, pengguna cenderung mengetuk tombol **"Lanjut"** berulang kali dengan terburu-buru terutama jika ada jeda render singkat. Tanpa *click throttling/debounce*, aksi ini dapat melompati soal berikutnya tanpa terjawab, mengirim jawaban ganda, atau mengacaukan indeks `1/7`–`7/7`. |
| **Environment & Testability Tools** | `Concurrency Tools`: Uji *rapid multi-tap* (<500 ms) menggunakan skrip *UIAutomator* / *Appium* atau *Charles Proxy* (throttling 3G) untuk memperlebar jendela *race condition*. |
| **Preconditions** | 1. Pengguna berada pada Q1 (`1/7`) Skill Scan (dan ulangi pada Q1 Matematika Dasar). |
| **Test Data** | Pilih opsi `A` pada Q1, lalu ketuk cepat tombol **"Lanjut"** `3 kali berturut-turut` dalam < 500 ms. |
| **Test Steps** | 1. Pada Q1 (`1/7`), pilih salah satu opsi jawaban (`A–E`) hingga tombol **"Lanjut"** aktif.<br>2. Lakukan *rapid-tap* (`3x` ketukan cepat) pada tombol **"Lanjut"**.<br>3. Periksa nomor soal, *progress bar*, dan status opsi terpilih pada layar berikutnya.<br>4. Lakukan hal yang sama pada Q7 (`7/7`) saat *submit* akhir asesmen. |
| **Expected Result** | 1. Sistem hanya memproses **satu** perpindahan soal (dari `1/7` tepat ke `2/7`, bukan melompat ke `3/7`).<br>2. Opsi pada soal baru dalam keadaan bersih (tidak ikut terpilih akibat klik berlebih) dan tombol **"Lanjut"** kembali nonaktif hingga pengguna memilih jawaban baru.<br>3. *Rapid-tap* pada Q7 tidak memicu *duplicate submission* maupun *crash* saat transisi ke Step 8 / Step 9. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-19 — Risiko Pencemaran Data Diagnostik Setelah Menjawab Sebagian Soal Skill Scan Lalu Memilih "Keluar & Lewati"

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-19` |
| **Risk Mapping** | `RISK-OB-11` \| **Risk Level:** `Critical` (`L:5 × I:4 = 20`) |
| **Modul / Fitur** | Onboarding — Partial Skill Scan Data Isolation & Cleanup |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Medium` *(Likelihood: Medium \| Impact: High)* |
| **Risk Rationale & Observasi Live** | **Observasi Live:** Modal konfirmasi secara eksplisit menjanjikan *"Progressmu akan hilang dan kamu bisa lanjut tanpa Skill Scan"*. Jika jawaban parsial Q1–Q3 terlanjur tersimpan di cache lokal/server dan tidak dibersihkan saat **"Keluar & Lewati"**, skor parsial dapat mencemari level *Learning Path* awal atau membuat Skill Scan di Beranda tidak dimulai dari Q1. |
| **Preconditions** | 1. Pengguna baru berada pada Step 7 dan memulai Skill Scan.<br>2. Tersedia akun Google baru untuk menyelesaikan pendaftaran di Step 9. |
| **Test Data** | Jawab Q1, Q2, Q3 Skill Scan → pada Q4 tekan `X` → pilih **"Keluar & Lewati"** → lewati Step 8 → daftar di Step 9. |
| **Test Steps** | 1. Mulai Skill Scan, jawab `Q1`, `Q2`, dan `Q3` dengan lengkap hingga masuk `Q4 (4/7)`.<br>2. Tekan `X` pada Q4 lalu pilih **"Keluar & Lewati"**.<br>3. Lewati Step 8 dan selesaikan registrasi akun baru di Step 9.<br>4. Di Beranda, periksa *Learning Path* yang terbentuk dan buka kembali fitur **Skill Scan** dari Beranda. |
| **Expected Result** | 1. Jawaban parsial Q1–Q3 dibersihkan sepenuhnya (*discarded*) sesuai janji pada modal dan tidak digunakan untuk menilai skor akhir diagnostik.<br>2. Pengguna mendapatkan *Learning Path* standar (bukan hasil evaluasi parsial yang menganggap Q4–Q7 salah).<br>3. Saat pengguna membuka Skill Scan lagi dari Beranda, tes dimulai bersih dari soal `1/7` dengan progres `0%`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna baru menjawab sebagian soal Skill Scan (mis. Q1–Q3) lalu memilih `Keluar & Lewati`, **When** pengguna menyelesaikan Step 9 dan memeriksa profil kemampuan/rekomendasi di Beranda & Insight, **Then** jawaban parsial Q1–Q3 tidak mencemari skor diagnostik atau statistik akurasi (status Skill Scan tercatat *skipped/belum selesai* secara bersih). |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

### TC-ONB-20 — Risiko Pengulangan Paksa Onboarding (Re-Entry Loop) Saat Menekan Back dari Beranda atau Restart Aplikasi Pasca Registrasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-ONB-20` |
| **Risk Mapping** | `RISK-OB-02` \| **Risk Level:** `Critical` (`L:4 × I:5 = 20`) |
| **Modul / Fitur** | Onboarding → Home — Post-Registration Navigation Stack & Session Flag |
| **Pendekatan / Risk Level** | `Risk-Based Testing` \| `Medium` *(Likelihood: Medium \| Impact: High)* |
| **Risk Rationale & Observasi Live** | Setelah konversi berhasil di Step 9 (**Rencana belajarmu siap! 🎉** → Google SSO → Beranda), apabila *navigation back stack* Onboarding tidak dibersihkan atau flag `isOnboardingCompleted` gagal tersimpan lokal/remote, pengguna yang menekan tombol Back atau me-restart aplikasi akan kembali masuk ke Step 9/Welcome Screen dan berisiko melakukan submit ulang. |
| **Preconditions** | 1. Pengguna baru saja berhasil menyelesaikan registrasi Google SSO di Step 9 dan kini berada di halaman **Beranda**. |
| **Test Data** | Aksi 1: Tekan tombol Back Android dari Beranda.<br>Aksi 2: *Force-close* / tutup aplikasi dari *Recent Apps* lalu buka kembali. |
| **Test Steps** | 1. Segera setelah masuk ke halaman **Beranda** dari Step 9, tekan tombol **System Back** Android.<br>2. Amati apakah aplikasi kembali ke layar Step 9 (*"Rencana belajarmu siap!"*) atau tetap di Beranda / menawarkan keluar aplikasi.<br>3. Tutup aplikasi sepenuhnya dari *Recent Apps* lalu buka kembali aplikasi.<br>4. Periksa halaman pertama yang muncul setelah *splash screen*. |
| **Expected Result** | 1. Seluruh *navigation back stack* Onboarding telah dibersihkan pasca registrasi berhasil; menekan Back di Beranda **tidak mengembalikan** pengguna ke Step 9 maupun Welcome Screen.<br>2. Setelah restart aplikasi, sesi login & flag selesai Onboarding tetap persisten sehingga aplikasi langsung membuka **Beranda**. |
| **Actual Result** | `-` |
| **Evidence** | `-` |
| **Status** | `Not Executed` |

---

## 1.7 Evaluasi *Residual Risk* & Rekomendasi Rilis (Exit Criteria RBT)

Berdasarkan hasil eksekusi berbasis risiko terhadap 44 Test Case Onboarding (**11 Pass · 7 Fail · 1 Evidence Attached · 25 Not Executed**):

| Risk Level | Total Risiko | Risiko Masih Terbuka (*Open / Unmitigated*) | Status Kelayakan Rilis (*Go / No-Go*) |
| :---: | :---: | :--- | :---: |
| `Critical` (`20–25`) | **4** | `RISK-OB-01` (`TC-SGN-24` / `BUG-01`, `TC-ONB-01`, `03`, `07` belum dieksekusi), `RISK-OB-02` (`TC-ONB-02`, `06`, `08`, `12`–`14`, `20` belum dieksekusi), `RISK-OB-03` (`TC-SGN-04`, `TC-SGN-09`, `TC-SGN-10`, `TC-SGN-25` **Fail**; `TC-SGN-23` belum dieksekusi), `RISK-OB-11` (`TC-ONB-09`–`11`, `19` anomali timer & isolasi diagnostik Skill Scan teramati live) | ❌ **NO-GO** |
| `High` (`12–19`) | **5** | `RISK-OB-04` (`TC-SGN-15` **Fail**; `TC-SGN-16`, `TC-ONB-04`, `16` belum selesai), `RISK-OB-05` (`TC-SGN-27`, `TC-ONB-05`, `15`, `17`, `18`), `RISK-OB-06` (`TC-SGN-26` **Fail**), `RISK-OB-07` (`TC-SGN-05` **Fail**; `TC-SGN-20` belum dieksekusi) | ❌ **NO-GO** |
| `Medium` (`6–11`) | **2** | `RISK-OB-09` (`TC-SGN-22` batas ekstrem `200`/`1000` belum dieksekusi) · `RISK-OB-10` (**Mitigated — 100% Pass**) | ⚠️ **Conditional** |

**Prioritas Eksekusi & Perbaikan Berikutnya (Urutan RBT):**
1. **P0 (`Critical`):** Perbaiki & verifikasi timer Skill Scan (`RISK-OB-11`: `TC-ONB-09`, `10`, `11`, `19`), eksekusi alur *auth-last* Google SSO (`RISK-OB-02`: `TC-ONB-12`, `13`, `14`, `20`), eksekusi ulang `TC-SGN-24` & `TC-ONB-01` (regresi `BUG-01` selesai Skill Scan), tutup celah input bebas `Pakai "..."` (`TC-SGN-04`, `09`, `23`, `25`), terapkan filter & auto-reset relasi PTN–Jurusan (`TC-SGN-10`), dan kunci ujian utama `UTBK-SNBT` (`TC-SGN-25`).
2. **P1 (`High`):** Perbaiki sinkronisasi hari belajar antara Onboarding, Perkiraan Skor, dan Beranda (`TC-SGN-26`), selaraskan kebijakan *mandatory vs optional* Asal Sekolah & Tahun Lulus (`TC-SGN-05`, `TC-SGN-20`), konfirmasi `TC-SGN-16`, `TC-ONB-04`, `TC-ONB-16`, serta jalankan uji ketahanan & navigasi (`TC-SGN-27`, `TC-ONB-05`, `15`, `17`, `18`).
3. **P2 (`Medium`):** Lengkapi pengujian batas ujung slider skor `200` dan `1000` pada `TC-SGN-22`.

---

## Bagian 2 — Modul Exercise

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Exercise — Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, dan PawPlay (`TC-EXC`) |
| **Fokus Pengujian** | Functional, Access Control, Scoring & Resilience — Positive, Negative, Boundary, Edge Case, **User Critical Journey (UCJ)**, dan **Risk-Based Testing (RBT)** (`Likelihood 1–5 × Impact 1–5 = Risk Score 1–25`) beserta **Acceptance Criteria (AC)** |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§3.1, Learning Center, Mini Tryout, Full Tryout & TO Akbar, Clash, PawPlay, Jurnal Soal, & Gamification XP — hlm. 3–4, 22–63, 69, 111) & Observasi Live `mobile-mcp` di dalam tab `Exercise` (`192.168.1.14:41929`, Navigation Lock) |
| **Total Test Case** | **75 Test Case** (`22 Positive` \| `16 Negative` \| `6 Boundary` \| `6 Edge Case` \| `8 User Critical Journey` \| `17 Risk-Based Testing`) |
| **Progres Eksekusi** | **4 Pass** \| **2 Fail** \| **2 Partial** (`TC-EXC-05`, `TC-EXC-13`) \| **12 Evidence Attached** *(Pending Video Triage: `TC-EXC-01`–`04`, `06`–`10`, `14`, `31`–`32`)* \| **55 Not Executed** *(termasuk `TC-EXC-51` s.d. `TC-EXC-75`)* |
| **Relasi Bug Eksisting** | [BUG-02](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-02) (Pencarian materi tidak menerima input), [BUG-08](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-08) (Ketidaksesuaian jumlah soal Drill 50 vs 10), [BUG-09](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-09) (Bookmark soal tidak berfungsi), [BUG-13](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-13) (Link Tantangan Teman gagal memuat soal), [BUG-20](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-20) (Filter search pencarian rumus tidak berfungsi), [BUG-04](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04) (Bahasa campuran ID/EN), [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) (*Back stack* melompat ke Beranda — terkonfirmasi live saat observasi MCP) |
| **Status Dokumen** | In Progress |

---

## 2.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Positive Cases (22 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-EXC-01` | `RISK-EX-04` | `High (16)` | Learning Center | Filter kategori ujian & pencarian materi UTBK-SNBT berfungsi akurat *(regresi BUG-02)* | Positive | High | hlm. 22–25 | `Evidence Attached` | `2026-12-28` | QA Manual | `BUG-02` |
| `TC-EXC-02` | `RISK-EX-04` | `Critical (20)` | Learning Center | Penyelesaian Drill per topik & sinkronisasi mastery ke Learning Path *(regresi BUG-08)* | Positive | High | hlm. 22–23 | `Evidence Attached` | `2026-12-28` | QA Manual | `BUG-08` |
| `TC-EXC-03` | `RISK-EX-02` | `Critical (20)` | Mini Tryout | Pengerjaan paket harian Mini Tryout end-to-end dengan Confidence Check hingga Result & Rekomendasi | Positive | High | hlm. 25–27, 32 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-04` | `RISK-EX-04` | `High (16)` | Mini Tryout / Tools | Simpan soal via Oyen Bookmark & keterhubungan dengan daftar Bookmark / Oyen Journal *(regresi BUG-09)* | Positive | High | hlm. 23, 26–27, 69 | `Evidence Attached` | `2026-12-28` | QA Manual | `BUG-09` |
| `TC-EXC-05` | `RISK-EX-02` | `High (16)` | Mini Tryout | Retry paket Mini Tryout selesai menggunakan soal yang sama & riwayat attempt tersimpan terpisah | Positive | Medium | hlm. 25, 32 | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-EXC-06` | `RISK-EX-03` | `Critical (25)` | Full Tryout | Alur lengkap Full Tryout multi-subtes (Catalog → Prep → Exam → Final Result + `100 XP`) | Positive | High | hlm. 36–41, 111 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-07` | `RISK-EX-06` | `High (16)` | TO Akbar | Pendaftaran TO Akbar valid dengan upload bukti syarat lengkap & countdown jadwal | Positive | High | hlm. 24, 35–36 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-08` | `RISK-EX-05` | `High (16)` | Clash | Pertandingan Clash `Challenge Friend` via tautan berbagi hingga tampilan Match Result *(regresi BUG-13)* | Positive | High | hlm. 47–49 | `Evidence Attached` | `2026-12-28` | QA Manual | `BUG-13` |
| `TC-EXC-09` | `RISK-EX-04` | `High (16)` | PawPlay | Pengerjaan mode `Chill` (`5 soal` Free, `Mix`) hingga Session Summary, Mistake Review, & urutan rekomendasi | Positive | High | hlm. 50–53, 59–63 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-10` | `RISK-EX-05` | `Medium (10)` | PawPlay | Pemicu **Comeback Reward** setelah pengguna memperbaiki kesalahan pada kompetensi terkait | Positive | Medium | hlm. 61–62 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-31` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Akses & pemutaran **Video Pembelajaran Eksklusif** tanpa paywall pada akun Premium | Positive | High | hlm. 23–24 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-32` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Pengerjaan **Latihan Tingkat Lanjut (`Medium` & `Hard`)** & tampilan **Pembahasan Mendalam** | Positive | High | hlm. 11, 23–24 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-33` | `RISK-EX-01` | `High (16)` | Learning Center *(Premium)* | Penggunaan **AI Pembahasan Soal (Oyen AI)** pada layar pembahasan tanpa batas kuota Free | Positive | High | hlm. 23–24 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-34` | `RISK-EX-04` | `Medium (9)` | Learning Center *(Tools)* | Filter kesulitan & status penguasaan serta akses **Catatan Materi**, **Formula Pocket**, dan **Flash Cards** | Positive | Medium | hlm. 23 | `Not Executed` | `-` | `-` | - |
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
| `TC-EXC-14` | `RISK-EX-06` | `High (16)` | TO Akbar | Penolakan pendaftaran TO Akbar tanpa upload bukti syarat atau format/ukuran file tidak valid | Negative | High | hlm. 35–36 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-EXC-15` | `RISK-EX-03` | `Critical (25)` | Full Tryout | Penolakan ubah jawaban setelah sesi/subtes terkunci (simulasi ketat) & pencegahan reset timer | Negative | High | hlm. 41 | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-EXC-16` | `RISK-EX-06` | `High (16)` | Clash | Penanganan tautan `Challenge Friend` kedaluwarsa, rusak (*malformed*), atau room penuh *(regresi BUG-13)* | Negative | High | hlm. 47 | `Fail` | `2026-12-28` | QA Manual | `BUG-13` |
| `TC-EXC-17` | `RISK-EX-01` | `Critical (25)` | PawPlay | Penolakan akses difficulty `Easy`/`Medium`/`Hard` & jumlah soal `> 5` mode `Chill` untuk akun Free | Negative | High | hlm. 53, 59 | `Pass` | `2026-12-29` | QA Live (MCP) | - |
| `TC-EXC-18` | `RISK-EX-06` | `Critical (20)` | Full TO & Clash | Penolakan memulai ujian/match saat perangkat *offline* pada Exam Preparation / Matchmaking | Negative | High | hlm. 39, 47 | `Fail` | `2026-12-28` | QA Manual | `DEF-EX-01` |
| `TC-EXC-43` | `RISK-EX-06` | `Medium (9)` | Learning Center / Exercise | Penolakan/handling akses kategori ujian berstatus **`Segera`** (`Ujian Mandiri`, `Kedinasan`, `TKA`) | Negative | Medium | hlm. 22, 24–25 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-44` | `RISK-EX-04` | `Medium (9)` | Learning Center *(Tools)* | Penolakan simpan **Catatan Materi** kosong & pencarian tidak valid pada **Formula Pocket** *(regresi BUG-20)* | Negative | Medium | hlm. 23 | `Not Executed` | `-` | `-` | `BUG-20` |
| `TC-EXC-45` | `RISK-EX-06` | `Medium (10)` | Learning Center *(AI)* | Penolakan input kosong/ekstrem & penanganan gagal jaringan pada **AI Pembahasan Soal** Premium | Negative | Medium | hlm. 23–24 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-46` | `RISK-EX-02` | `High (16)` | Mini Tryout | Penolakan pemilihan/penggantian paket soal **Daily Mini Tryout** secara manual oleh pengguna | Negative | High | hlm. 25 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-47` | `RISK-EX-03` | `High (16)` | Mini & Full TO | Peringatan/konfirmasi ketat saat menekan **Submit** sementara masih terdapat soal berstatus belum dijawab | Negative | High | hlm. 26, 39, 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-48` | `RISK-EX-03` | `High (16)` | Full Tryout | Penolakan melompati urutan subtes secara acak sebelum subtes sebelumnya diselesaikan/di-submit | Negative | High | hlm. 41 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-49` | `RISK-EX-06` | `Medium (10)` | Clash | Pembatalan matchmaking (*Cancel*) & penanganan *timeout* saat lawan tidak ditemukan pada `Random`/`Public` | Negative | Medium | hlm. 47 | `Not Executed` | `-` | `-` | - |
| `TC-EXC-50` | `RISK-EX-06` | `Medium (10)` | PawPlay | Penolakan mulai sesi tanpa memilih subtes/kompetensi & konfirmasi keluar di tengah sesi PawPlay | Negative | Medium | hlm. 59, 61 | `Not Executed` | `-` | `-` | - |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_01.mp4](./evidence/exercise/tc_exc_01.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_02.mp4](./evidence/exercise/tc_exc_02.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_03.mp4](./evidence/exercise/tc_exc_03.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_04.mp4](./evidence/exercise/tc_exc_04.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_exc_05.jpeg](./evidence/exercise/tc_exc_05.jpeg) hanya menampilkan halaman **Hasil tryout** beserta CTA *"Ambil paket mini tryout lagi untuk latihan"*, **belum** memverifikasi eksekusi retry aktual (soal yang sama & pemisahan riwayat attempt #1 vs #2). Perlu eksekusi lanjutan untuk menutup ke `Pass`/`Fail`. |
| **Evidence** | [tc_exc_05.jpeg](./evidence/exercise/tc_exc_05.jpeg) |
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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_07.mp4](./evidence/exercise/tc_exc_07.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_08.mp4](./evidence/exercise/tc_exc_08.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_09.mp4](./evidence/exercise/tc_exc_09.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_10.mp4](./evidence/exercise/tc_exc_10.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_31.mp4](./evidence/exercise/tc_exc_31.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_32.mp4](./evidence/exercise/tc_exc_32.mp4) |
| **Status** | `Evidence Attached` |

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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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
| **Evidence** | [tc_exc_01.mp4](./evidence/exercise/tc_exc_01.mp4) |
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
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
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
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_exc_13.jpeg](./evidence/exercise/tc_exc_13.jpeg) hanya membuktikan penguncian opsi jumlah soal berbayar pada **PawPlay (Mode Chill)** *(cakupan PawPlay sendiri sudah terverifikasi `Pass` secara khusus di `TC-EXC-17`)*, sedangkan paywall pada 3 sub-modul inti TC ini (**Learning Center**, **Mini Tryout**, dan **Full Tryout**) **belum memiliki bukti pengujian**. Wajib rekam bukti terpisah untuk Learning Center, Mini Tryout, & Full Tryout. |
| **Evidence** | [tc_exc_13.jpeg](./evidence/exercise/tc_exc_13.jpeg) |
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
| **Actual Result** | Evidence video telah dilampirkan *(menunggu konfirmasi status `Pass`/`Fail`)*. |
| **Evidence** | [tc_exc_14.mp4](./evidence/exercise/tc_exc_14.mp4) |
| **Status** | `Evidence Attached` |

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
| **Evidence** | [tc_exc_06.mp4](./evidence/exercise/tc_exc_06.mp4) |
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
| **Evidence** | [tc_exc_08.mp4](./evidence/exercise/tc_exc_08.mp4) |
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
| **Evidence** | - [tc_exc_17_1_pawplay_locked.png](./evidence/exercise/tc_exc_17_1_pawplay_locked.png)<br>- [tc_exc_17_2_chill_10_paywall.png](./evidence/exercise/tc_exc_17_2_chill_10_paywall.png)<br>- [tc_exc_17_3_difficulty_paywall.png](./evidence/exercise/tc_exc_17_3_difficulty_paywall.png) |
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
| **Evidence** | [tc_exc_18.mp4](./evidence/exercise/tc_exc_18.mp4) |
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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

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

---

## Bagian 3 — Modul Premium

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN |
| **Modul Pengujian** | Premium (`TC-PRM`) |
| **Fokus Pengujian** | Functional, Monetization, Entitlement Gating, **User Critical Journey (UCJ)** & **Risk-Based Testing (RBT)** — mencakup *Paw Spin*, *Daily Reward*, *Premium Benefits*, *Testimoni*, *Subscription Steps*, *Floating AI Support (Navi)*, dan *FAQ* |
| **Sumber Acuan** | PRD `OyenTembusPTN.pdf` Version 1.0 (§0.5, §3.1, Learning Path, Exercise/Tryout/PawPlay, Insight, & PREMIUM §1–§9), & Observasi Live `mobile-mcp` (Navigation Lock pada tab `Premium` — device `192.168.1.14:41929`) |
| **Total Test Case** | **50 Test Case** (`27 Core`: `TC-PRM-01`–`29` tanpa `TC-PRM-13` & `TC-PRM-15` yang dipangkas [`8 Positive` \| `6 Negative` \| `6 Boundary` \| `7 Edge Case`] + `23 Tambahan`: `TC-PRM-30`–`52` [`8 User Critical Journey` \| `15 Risk-Based Testing`]) |
| **Progres Eksekusi** | **5 Pass** \| **2 Fail** \| **4 Partial** (`TC-PRM-07`, `TC-PRM-14`, `TC-PRM-16`, `TC-PRM-24`) \| **8 Evidence Attached** *(Pending Video Triage: `TC-PRM-04`–`06`, `11`–`12`, `20`, `23`, `26`)* \| **31 Not Executed** *(termasuk `TC-PRM-09` & `TC-PRM-30` s.d. `TC-PRM-52`)* |
| **Relasi Bug Eksisting** | [BUG-03](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-03) (Paket Premium gagal dimuat), [BUG-04](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04) (Bahasa campuran ID/EN), [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) (*Back stack* melompat ke Beranda), serta temuan live `mobile-mcp` (*Testimoni* tidak tampil di `Premium`, divergensi *Daily Reward*/*Paw Spin*, campuran nama `Tanya Oyen` vs `Navi`, & konsumsi jatah balasan Tutor Oyen pada `Chat di app`) |
| **Status Dokumen** | In Progress |

---

## 3.1 Ringkasan Daftar Test Case (Test Suite Matrix)

### A. Positive Cases (8 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-01` | `RISK-PR-04` | `High (16)` | Menu Premium | Kelengkapan struktur & seluruh komponen utama halaman Premium | Positive | High | §3.1 (hlm. 4), Premium §1–§2 (hlm. 99) | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-PRM-02` | `RISK-PR-03` | `Critical (25)` | Subscription | Alur berlangganan Premium end-to-end berhasil hingga fitur aktif | Positive | Critical | Premium §7 (hlm. 104–105) | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-PRM-03` | `RISK-PR-02` | `Critical (25)` | Paw Spin | Pemutaran Paw Spin berhasil mendapatkan reward acak & tercatat di akun | Positive | High | Premium §3 (hlm. 99–102) | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-PRM-04` | `RISK-PR-02` | `High (16)` | Paw Spin / Checkout | Penerapan Kupon Diskon 10% / 30% dari Paw Spin saat checkout paket Premium | Positive | High | Premium §3 & §7 (hlm. 102, 104–105) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-05` | `RISK-PR-05` | `High (16)` | AI Support (Navi) | Interaksi Floating AI Support (`Navi`) untuk info Premium, paket, benefit & FAQ | Positive | Medium | §3.1 (hlm. 4), Premium §8 (hlm. 105) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-06` | `RISK-PR-07` | `Medium (12)` | FAQ | Akses & filter seluruh 7 kategori FAQ pada menu Premium | Positive | Medium | Premium §9 (hlm. 105) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-07` | `RISK-PR-04` | `Critical (20)` | Entitlement (Learn/Exercise) | Pembukaan akses seluruh fitur eksklusif Premium pada Learning Path & Exercise | Positive | Critical | hlm. 11–12, 17, 24, 27, 32–36, 42, 46, 53, 59 | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-PRM-08` | `RISK-PR-04` | `High (16)` | Entitlement (Insight) | Pembukaan akses seluruh fitur eksklusif pada Oyen Insight Premium | Positive | High | Insight (hlm. 67, 73, 98–99) | `Pass` | `2026-12-29` | QA Manual | - |

### B. Negative Cases (6 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-09` | `RISK-PR-03` | `Critical (25)` | Subscription | Penanganan error saat daftar paket / Play Billing gagal dimuat *(regresi BUG-03)* | Negative | Critical | Premium §7 (hlm. 104–105) | `Not Executed` | `-` | `-` | `BUG-03` |
| `TC-PRM-10` | `RISK-PR-03` | `Critical (25)` | Subscription | Pembayaran dibatalkan user atau ditolak payment gateway (akun tetap Free) | Negative | Critical | Premium §7 (hlm. 104–105) | `Fail` | `2026-12-28` | QA Manual | `BUG-28` |
| `TC-PRM-11` | `RISK-PR-04` | `Critical (20)` | Access Control | Pengguna Free mengakses fitur berbayar/terkunci Premium di berbagai modul | Negative | Critical | hlm. 11–12, 17, 24, 27, 59, 98–99 | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-12` | `RISK-PR-02` | `Critical (20)` | Paw Spin | Penolakan putaran Paw Spin ketika kuota kesempatan spin habis (`0`) | Negative | High | Premium §3 (hlm. 102) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-14` | `RISK-PR-02` | `High (16)` | Reward Rules | Penolakan penggunaan reward/kupon kedaluwarsa & larangan tukar uang | Negative | High | Premium §3–§4 (hlm. 102, 104) | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-PRM-16` | `RISK-PR-05` | `High (16)` | AI Support (Navi) | Input kosong/karakter tidak valid & gangguan jaringan pada Floating AI Support | Negative | Medium | Premium §8 (hlm. 105) | `Partial` | `2026-12-29` | QA Manual | - |

### C. Boundary Cases (6 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-17` | `RISK-PR-04` | `High (16)` | Quota Boundary | Batas soal gratis PawPlay: soal ke-5 (diizinkan) vs soal ke-6 (paywall Premium) | Boundary | High | PawPlay (hlm. 53) | `Pass` | `2026-12-29` | QA Manual | - |
| `TC-PRM-18` | `RISK-PR-04` | `High (16)` | Quota Boundary | Batas sesi gratis PawPlay Freestyle `Mix`: ke-3 (lolos) vs ke-4 (diblokir) | Boundary | High | PawPlay Freestyle §3 (hlm. 59) | `Not Executed` | `-` | `-` | - |
| `TC-PRM-19` | `RISK-PR-02` | `Critical (20)` | Expiry Boundary | Batas masa berlaku reward durasi pendek (`3j`, `6j`, `12j`, `24j`) tepat sebelum & sesudah expired | Boundary | High | Premium §3–§4 (hlm. 102, 104) | `Not Executed` | `-` | `-` | - |
| `TC-PRM-20` | `RISK-PR-02` | `High (16)` | Quota Boundary | Batas bonus `Oyen AI Tutor +10 chat` dari Paw Spin: chat ke-10 vs chat ke-11 | Boundary | High | Premium §3 (hlm. 102) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-21` | `RISK-PR-01` | `Critical (20)` | Cycle Boundary | Batas siklus Daily Reward Day 1, Day 7, transisi ke Day 8, & pergantian hari `23:59`→`00:00` | Boundary | Medium | Premium §4 (hlm. 104) | `Not Executed` | `-` | `-` | - |
| `TC-PRM-22` | `RISK-PR-06` | `Medium (8)` | Promo Boundary | Batas kuota reward Testimoni Alumni PTN Rp250.000: peserta ke-20 vs ke-21 | Boundary | Low | Premium §6 (hlm. 104) | `Not Executed` | `-` | `-` | - |

### D. Edge Cases (7 Test Case)

| TC ID | Risk ID | Risk Level (Score) | Sub-Modul | Judul Test Case | Tipe | Prioritas | Ref. PRD | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-23` | `RISK-PR-03` | `Critical (25)` | Payment Resilience | Koneksi putus / app *force close* tepat setelah bayar sukses sebelum callback selesai | Edge Case | Critical | Premium §7 (hlm. 104–105) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-24` | `RISK-PR-02` | `High (16)` | Entitlement Stacking | Klaim/aktivasi reward `Premium 6j/12j` saat user sudah berlangganan Premium aktif | Edge Case | High | Premium §3–§4 (hlm. 102, 104) | `Partial` | `2026-12-29` | QA Manual | - |
| `TC-PRM-25` | `RISK-PR-03` | `High (16)` | Mid-Session Expiry | Masa aktif Premium/trial habis tepat di tengah pengerjaan Full Tryout / Practice Hard | Edge Case | High | Exercise §2 (hlm. 41–42), Premium §3–§4, §9 | `Not Executed` | `-` | `-` | - |
| `TC-PRM-26` | `RISK-PR-01` | `Critical (25)` | Concurrency | Multi-tap cepat (*double tap / race condition*) pada tombol Spin, Klaim, dan Bayar | Edge Case | High | Premium §3, §4, §7 (hlm. 102, 104–105) | `Evidence Attached` | `2026-12-28` | QA Manual | - |
| `TC-PRM-27` | `RISK-PR-03` | `Critical (20)` | Security & Sync | Sinkronisasi status Premium lintas perangkat/re-login & manipulasi jam perangkat (*clock tampering*) | Edge Case | High | §0.5 (hlm. 2), Premium §3–§4, §7 | `Not Executed` | `-` | `-` | - |
| `TC-PRM-28` | `RISK-PR-05` | `High (16)` | UX & Data Guard | *Back stack* & konsistensi bahasa UI di Premium (`BUG-04`, `BUG-24`) serta *Insufficient Data* di Insight Premium | Edge Case | Medium | §3.1 (hlm. 3–4), Insight AC (hlm. 99), Premium §2 | `Not Executed` | `-` | `-` | `BUG-04`/`BUG-24` |
| `TC-PRM-29` | `RISK-PR-03` | `Critical (25)` | Account Lifecycle | Pencegahan penghapusan akun saat langganan Premium masih aktif | Edge Case | Critical | §3.1 (hlm. 4), Premium §7 & §9 (hlm. 104–105) | `Fail` | `2026-12-28` | QA Manual | `BUG-26` |

### E. User Critical Journey — Tambahan Premium (8 Test Case)

| TC ID | Sub-Fitur | Judul Test Case | Pendekatan | Risk Level | Acceptance Criteria (Ringkas — Detail Given/When/Then di §3.7) | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-30` | Subscription Steps | Alur *end-to-end* 3 langkah langganan (`Pilih paket` → `Bayar Google Play` → `Langsung aktif di app & web`) | User Critical Journey | `Critical (25)` | Status Premium aktif di app & web ≤15 dtk pasca *billing success*; *timeout* >10 dtk memicu rekonsiliasi otomatis tanpa *double charge* | `Not Executed` | `-` | `-` | - |
| `TC-PRM-31` | Paw Spin | Alur *end-to-end* pemutaran *Paw Spin*, pencatatan *ledger* akun & masa berlaku reward | User Critical Journey | `Critical (25)` | Kuota berkurang tepat `1`, reward + timestamp kedaluwarsa tercatat persisten pasca *restart*; error jaringan >10 dtk tampilkan *retry* tanpa hilangkan kuota | `Not Executed` | `-` | `-` | - |
| `TC-PRM-32` | Daily Reward | Alur *end-to-end* klaim *Daily Reward* harian pasca syarat aktivitas & progres siklus 7 hari | User Critical Journey | `Critical (25)` | Klaim valid menaikkan progres `Hari ke-N` tepat `+1` dan menyinkronkan hadiah ke akun; *timeout* >10 dtk tidak menghasilkan klaim ganda | `Not Executed` | `-` | `-` | - |
| `TC-PRM-33` | Premium Benefits | Alur evaluasi kartu & matriks `Gratis vs Premium` serta `Tetap gratis untuk semua` menuju pilih paket | User Critical Journey | `High (16)` | Seluruh baris manfaat & catatan *Fair Usage* AI termuat utuh tanpa teks terpotong/placeholder; gangguan jaringan menampilkan fallback *retry* tanpa crash | `Not Executed` | `-` | `-` | - |
| `TC-PRM-34` | Floating AI Support (Navi) | Alur bantuan pra-berlangganan via `Tanya Oyen` → bottom sheet `Navi siap bantu` (`Lihat FAQ` & `Chat di app`) | User Critical Journey | `High (16)` | `Lihat FAQ` menutup sheet & menggulir tepat ke `Pertanyaan umum` di tab `Premium`; `Chat di app` menampilkan peringatan jatah Tutor sebelum mengirim pesan | `Not Executed` | `-` | `-` | - |
| `TC-PRM-35` | FAQ | Alur pencarian jawaban mandiri via chip kategori, ekspansi `Lihat 13 pertanyaan lainnya` & akordeon | User Critical Journey | `Medium (12)` | Semua 17+ pertanyaan dapat diekspansi, filter chip menyaring akurat 100%, & akordeon tetap berfungsi dengan *fallback* cache/pesan error saat *offline* | `Not Executed` | `-` | `-` | - |
| `TC-PRM-36` | Testimoni | Alur eksplorasi *Testimoni* & submisi cerita alumni PTN dengan persetujuan publikasi eksplisit (*opt-in*) | User Critical Journey | `Critical (20)` | Testimoni terpublikasi hanya setelah *opt-in consent* dicentang eksplisit & tersimpan bersama *timestamp*; *timeout* simpan tidak memublikasikan data parsial | `Not Executed` | `-` | `-` | - |
| `TC-PRM-37` | Subscription Steps | Alur manajemen & pembatalan perpanjangan otomatis (*cancel auto-renewal*) dengan retensi akses hingga akhir periode | User Critical Journey | `Critical (25)` | Pasca batal perpanjangan, akses Premium tetap aktif hingga `expiry_at`, status berubah `Berakhir pada <tanggal>`, & tidak terjadi tagihan siklus berikut | `Not Executed` | `-` | `-` | - |

### F. Risk-Based Testing — Tambahan Premium (15 Test Case)

| TC ID | Sub-Fitur | Judul Test Case | Pendekatan | Risk Level | Acceptance Criteria (Ringkas — Detail Given/When/Then di §3.7) | Status | Last Executed | Tester | Defect Ref |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `TC-PRM-38` | Daily Reward | Pencegahan klaim ganda (*anti double-claim*) saat *network retry*, *offline queue*, & *timeout* >10 dtk | Risk-Based Testing | `Critical (25)` | *Idempotency key* server menjamin maksimal `1` kredit hadiah per hari; percobaan ulang pasca *timeout* mengembalikan status sudah diklaim tanpa duplikasi | `Not Executed` | `-` | `-` | - |
| `TC-PRM-39` | Daily Reward | Pencegahan klaim ganda lintas perangkat (*multi-device concurrent claim*) & manipulasi zona waktu/tengah malam | Risk-Based Testing | `Critical (25)` | Permintaan simultan 2 perangkat hanya meloloskan tepat `1` klaim (`200`), perangkat kedua ditolak aman (`409`); ubah *timezone* lokal tidak membuka hari baru | `Not Executed` | `-` | `-` | - |
| `TC-PRM-40` | Daily Reward | Pencegahan klaim sebelum syarat aktivitas terpenuhi & integritas status pasca *app kill* saat klaim | Risk-Based Testing | `Critical (20)` | Backend menolak klaim jika prasyarat aktivitas belum selesai (`403`/`422`); *force close* di tengah klaim merekonsiliasi status persisten tanpa kredit ganda | `Not Executed` | `-` | `-` | - |
| `TC-PRM-41` | Paw Spin | Ketahanan *Paw Spin* saat koneksi putus / *force close* di tengah animasi roda (anti hilang kuota & anti duplikat) | Risk-Based Testing | `Critical (25)` | Hasil spin bersifat *server-atomic*: jika sudah dieksekusi server, reward tetap tercatat di akun pasca *restart*; jika gagal sebelum eksekusi, kuota tetap utuh | `Not Executed` | `-` | `-` | - |
| `TC-PRM-42` | Paw Spin | Integritas masa berlaku (*expiry*), pencatatan *ledger* akun, & pemisahan kuota harian (`Gratis 1x` vs `Premium 3x`) | Risk-Based Testing | `Critical (25)` | Setiap reward mencatat `issued_at`, `expired_at`, & status (`Aktif`/`Terpakai`/`Kedaluwarsa`); saat downgrade ke Free kuota harian turun ke `1x` pada reset berikut | `Not Executed` | `-` | `-` | - |
| `TC-PRM-43` | Subscription Steps | Ketahanan kegagalan/*timeout* >10 dtk muat paket & ketidakcocokan harga/SKU Play Billing vs backend *(regresi BUG-03)* | Risk-Based Testing | `Critical (25)` | Gagal muat/timeout tampilkan error + `Coba Lagi` ≤10 dtk tanpa *infinite spinner*; *mismatch* harga/SKU memblokir checkout sebelum dialog bayar muncul | `Not Executed` | `-` | `-` | `BUG-03` |
| `TC-PRM-44` | Subscription Steps | Penanganan status *pending payment* (*delayed webhook* / hold) & pembatalan tanpa aktivasi palsu atau kupon hangus | Risk-Based Testing | `Critical (25)` | Status *pending* tampil jelas tanpa aktivasi prematur; aktivasi terjadi otomatis pasca *settlement* atau batal penuh + kupon dikembalikan jika *expired/cancelled* | `Not Executed` | `-` | `-` | - |
| `TC-PRM-45` | Subscription Steps | Sinkronisasi *entitlement* tertunda/gagal lintas App ↔ Web & blokir penghapusan akun saat langganan aktif | Risk-Based Testing | `Critical (25)` | *Restore/sync* menyamakan status App & Web ≤30 dtk pasca pulih jaringan; hapus akun saat langganan aktif wajib diblokir dengan arahan batal Google Play | `Not Executed` | `-` | `-` | - |
| `TC-PRM-46` | Premium Benefits | Penanganan ketidaktersediaan data / respons API parsial pada kartu & tabel *Premium Benefits* (anti *placeholder* mentah) | Risk-Based Testing | `High (16)` | Saat payload kosong/korup/*timeout* >10 dtk, UI tidak merender `null`/`undefined`/`Lorem ipsum` melainkan fallback aman + `Coba Lagi` tanpa crash | `Not Executed` | `-` | `-` | - |
| `TC-PRM-47` | Premium Benefits | Konsistensi klaim tabel `Gratis vs Premium` & kebijakan *Fair Usage* AI terhadap *gating* fitur aktual | Risk-Based Testing | `High (16)` | Setiap limit pada tabel (`3 sesi/hari`, `10 balasan AI`, `1 percobaan SNBT`) cocok 100% dengan penegakan aktual di modul terkait & FUP tampil jelas saat terpicu | `Not Executed` | `-` | `-` | - |
| `TC-PRM-48` | Floating AI Support (Navi) | *Fallback* AI Support (`Navi`/`Tanya Oyen`) saat *timeout* >10 dtk, layanan AI *down*, atau kuota Tutor habis | Risk-Based Testing | `High (16)` | Kegagalan/timeout AI ≤10 dtk menampilkan pesan ramah + CTA langsung `Lihat FAQ` & `Coba Lagi` tanpa *freeze* atau keluar dari tab `Premium` | `Not Executed` | `-` | `-` | - |
| `TC-PRM-49` | Floating AI Support (Navi) | Risiko pemotongan kuota gratis *Tutor Oyen* saat `Chat di app`, konsistensi label `Tanya Oyen`/`Navi`, & *back stack* (`BUG-24`) | Risk-Based Testing | `High (16)` | Menutup sheet `Navi` (scrim/`Back`) selalu kembali ke tab `Premium` (bukan `Beranda`); pertanyaan bantuan langganan tidak diam-diam menghabiskan kuota tanpa info/konfirmasi | `Not Executed` | `-` | `-` | `BUG-24` |
| `TC-PRM-50` | Testimoni | Penegakan *explicit opt-in consent*, pencabutan izin publikasi (*takedown*), & pencegahan kebocoran PII pada *Testimoni* | Risk-Based Testing | `Critical (20)` | Submisi tanpa centang persetujuan ditolak (`422`); pencabutan izin menyembunyikan testimoni dari publik ≤24 jam; PII sensitif (email/no HP/NIK) tidak pernah terekspos | `Not Executed` | `-` | `-` | - |
| `TC-PRM-51` | Testimoni | *Fallback* tampilan *Testimoni* saat seksi belum tersedia / daftar kosong / gagal muat foto almamater (anti *broken placeholder*) | Risk-Based Testing | `High (16)` | Saat data kosong atau CDN foto gagal/*timeout* >10 dtk, UI menampilkan avatar inisial/*fallback* rapi atau menyembunyikan seksi bersih tanpa *broken image*/crash | `Not Executed` | `-` | `-` | - |
| `TC-PRM-52` | FAQ | Ketahanan *FAQ* saat *offline*/*timeout*, kategori filter kosong, & akurasi jawaban kebijakan kritis (*refund*/batal/lintas perangkat) | Risk-Based Testing | `Medium (12)` | Saat *offline*/*timeout* >10 dtk, tampil *cache* valid atau *empty/error state* + `Coba Lagi`; kategori tanpa item menampilkan pesan informatif; jawaban kebijakan sesuai aturan billing | `Not Executed` | `-` | `-` | - |

---

## 3.2 Detail Test Case — Positive Cases

---

### TC-PRM-01 — Kelengkapan Struktur & Seluruh Komponen Utama Halaman Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-01` |
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-PR-05` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-PR-07` \| **Risk Level:** `Medium (12)` |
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
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Cross-Module Entitlement — Learning Path & Exercise |
| **Tipe / Prioritas** | `Positive` \| `Critical` |
| **Referensi PRD** | Learning Path (hlm. 11–12, 17, 24), Mini/Full Tryout (hlm. 27, 32–36, 42, 46), PawPlay (hlm. 53, 59) |
| **Preconditions** | 1. Pengguna login dengan akun berstatus **Premium Aktif**. |
| **Test Data** | Akun Premium aktif. |
| **Test Steps** | 1. Buka **Learning Path** → buka Lesson → akses **Video pembelajaran eksklusif**, **Oyen AI / AI pembahasan soal**, dan pilih **Practice level Medium & Hard**.<br>2. Selesaikan **Mini Tryout** → buka **Advance Deep Analysis**, **Kerjakan Soal Sejenis**, dan **Rekomendasi 3 topik mastery terendah ke Learning Center**.<br>3. Buka **Full Tryout** → akses paket **Premium Oyen / Premium Kedinasan / TKA**.<br>4. Buka **PawPlay** → mulai sesi dengan jumlah soal **> 5 soal** dan pada **Freestyle** pilih difficulty **Easy, Medium, dan Hard**. |
| **Expected Result** | Seluruh ikon gembok/paywall tidak muncul dan seluruh fitur eksklusif Premium di atas dapat dibuka, dikerjakan, dan menampilkan hasil analisis secara penuh tanpa pembatasan kuota Free. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_prm_07_1_full_tryout.jpeg](./evidence/premium/tc_prm_07_1_full_tryout.jpeg) telah terverifikasi membuka akses **Full Tryout** (`Subtes 1/7 Penalaran Umum — Soal 1/30`) untuk akun Premium; namun 2 file video pelengkap (`tc_prm_07_2.mp4`, `tc_prm_07_3.mp4`) yang mencakup Learning Path, Deep Analysis, & PawPlay masih menunggu pemutaran ulang (*video triage*) untuk penutupan penuh. |
| **Evidence** | - [tc_prm_07_1_full_tryout.jpeg](./evidence/premium/tc_prm_07_1_full_tryout.jpeg)<br>- [tc_prm_07_2.mp4](./evidence/premium/tc_prm_07_2.mp4)<br>- [tc_prm_07_3.mp4](./evidence/premium/tc_prm_07_3.mp4) |
| **Status** | `Partial` |

---

### TC-PRM-08 — Pembukaan Akses Seluruh Fitur Eksklusif pada Oyen Insight Premium

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-08` |
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Cross-Module Entitlement — Oyen Insight Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Referensi PRD** | Insight — Performa & Hak Akses Free vs Premium (hlm. 67, 73, 98–99) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif**.<br>2. Akun sudah memiliki riwayat pengerjaan latihan/tryout yang memadai untuk analisis. |
| **Test Data** | Akun Premium dengan minimal 2 riwayat Tryout & latihan. |
| **Test Steps** | 1. Masuk ke tab **Insight** → **Performa Saya**.<br>2. Akses bagian **Oyen Insight Premium**.<br>3. Buka komponen: **Strongest Area**, **Needs Improvement**, **Improvement Tracking**, **Evidence Detail**, **Personal Action Plan**, dan **Re-evaluation**.<br>4. Pilih perbandingan riwayat lintas periode (`7 hari`, `30 hari`, `keseluruhan`). |
| **Expected Result** | 1. Seluruh 6 fitur analisis mendalam Insight Premium terbuka penuh.<br>2. **Evidence Detail** menampilkan bukti data soal/performa yang dapat dibuka.<br>3. **Personal Action Plan** mengarah ke materi/latihan sesuai kelemahan prioritas, dan **Re-evaluation** membandingkan hasil sebelum & sesudah rekomendasi. |
| **Actual Result** | Sesuai ekspektasi *(terverifikasi melalui screenshot [tc_prm_08.jpeg](./evidence/premium/tc_prm_08.jpeg))*: halaman **Overall Performance (Premium)** terbuka penuh tanpa gembok, menampilkan *Strongest Area*, *Needs Improvement*, *Improvement Tracking*, 5 Jenis Insight, *Prediksi Skor & Target*, *Kesiapan Kampus*, dan *Jurnal Soal*. Status ditutup **`Pass`**. |
| **Evidence** | [tc_prm_08.jpeg](./evidence/premium/tc_prm_08.jpeg) |
| **Status** | `Pass` |

---

## 3.3 Detail Test Case — Negative Cases

---

### TC-PRM-09 — Penanganan Error Saat Daftar Paket Langganan / Play Billing Gagal Dimuat *(Regresi BUG-03)*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-09` |
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Subscription — Load Package / Play Billing Failure |
| **Tipe / Prioritas** | `Negative` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105); Relasi: [BUG-03](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-03) |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (mock HTTP `500` / *timeout* >10 detik pada API katalog paket) atau *Airplane Mode* / akun tanpa Google Play Billing aktif. |
| **Preconditions** | 1. Pengguna login dengan akun `Free`.<br>2. Simulasikan kondisi: (a) mode pesawat / internet mati, atau (b) akun Google Play tidak login / SKU billing timeout. |
| **Test Data** | Kondisi jaringan `Offline` / HTTP `500` / Play Billing `SERVICE_UNAVAILABLE`. |
| **Test Steps** | 1. Buka tab **Premium**.<br>2. Putuskan koneksi internet (atau intercept API/SKU agar gagal).<br>3. Ketuk tombol **Aktifkan Premium**.<br>4. Amati tampilan layar error.<br>5. Nyalakan kembali koneksi internet lalu tekan tombol **Coba Lagi / Retry**. |
| **Expected Result** | 1. Aplikasi **tidak** *crash* atau *infinite loading*.<br>2. Muncul pesan error yang informatif disertai tombol **Coba Lagi / Muat Ulang**.<br>3. Setelah jaringan pulih dan tombol **Coba Lagi** ditekan, seluruh paket langganan & harga langsung termuat normal. |
| **Actual Result** | `-` *(Catatan audit QA: file `tc_prm_02.mp4` yang sebelumnya tertaut merupakan video happy-path berlangganan milik `TC-PRM-02`, bukan bukti skenario negatif gagal muat paket / Play Billing error. Tautan duplikat telah dilepas; wajib direkam bukti negatif terpisah menggunakan *Charles Proxy/mitmproxy* atau mode offline).* |
| **Evidence** | `-` *(Wajib lampirkan bukti negatif terpisah untuk skenario gagal muat paket / Play Billing error; bukan `tc_prm_02.mp4`)* |
| **Status** | `Not Executed` |

---

### TC-PRM-10 — Pembayaran Dibatalkan Pengguna atau Ditolak Payment Gateway

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-10` |
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (25)` |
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
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `Critical (20)` |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `Critical (20)` |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Paw Spin & Daily Reward — Validasi Masa Berlaku & Aturan Reward |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Referensi PRD** | PREMIUM §3–§4 — *"Reward memiliki masa berlaku; Reward tidak dapat ditukar dengan uang"* (hlm. 102, 104) |
| **Preconditions** | 1. Pengguna memiliki reward kupon (`Kupon 10%/30%`) dan reward fitur (`Tryout Premium 1x`) yang telah melewati tanggal kedaluwarsa. |
| **Test Data** | Kupon/Reward dengan `expired_at < current_server_time`. |
| **Test Steps** | 1. Buka riwayat reward akun pada menu **Premium**.<br>2. Verifikasi status reward yang telah lewat masa berlakunya.<br>3. Coba gunakan kupon kedaluwarsa saat checkout paket langganan.<br>4. Coba aktifkan/gunakan reward fitur yang sudah kedaluwarsa.<br>5. Periksa seluruh opsi aksi pada detail reward (pastikan tidak ada opsi pencairan dana/refund tunai). |
| **Expected Result** | 1. Reward berstatus **Kedaluwarsa / Expired** dan tidak dapat diaktifkan maupun memotong harga pembayaran.<br>2. Muncul pesan validasi bahwa kupon/reward sudah melewati masa berlaku.<br>3. Tidak tersedia opsi penukaran reward menjadi uang tunai/saldo dan ketentuan tersebut tertulis jelas. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_prm_14.jpeg](./evidence/premium/tc_prm_14.jpeg) memverifikasi aturan larangan tukar uang (**`"Hadiah tidak bisa ditukar dengan uang."`**) pada modal **Paw Spin**; namun skenario negatif **penolakan klaim kupon/reward yang sudah kedaluwarsa** belum dieksekusi (membutuhkan *Staging / Mock Clock*). |
| **Evidence** | [tc_prm_14.jpeg](./evidence/premium/tc_prm_14.jpeg) |
| **Status** | `Partial` |

---

### TC-PRM-16 — Input Tidak Valid & Gangguan Jaringan pada Floating AI Support (`Navi`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-16` |
| **Risk Mapping** | `RISK-PR-05` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi`) |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Referensi PRD** | PREMIUM §8 AI Support (hlm. 105) |
| **Preconditions** | 1. Pengguna membuka jendela chat **Floating AI Support** dari tab Premium. |
| **Test Data** | 1. String kosong / spasi saja: `"   "`<br>2. Karakter spesial / script injection: `<script>alert(1)</script>` & teks panjang `> 2000` karakter<br>3. Pertanyaan *out-of-scope*: *"Buatkan resep nasi goreng"*<br>4. Kondisi offline saat mengirim pesan valid. |
| **Test Steps** | 1. Coba kirim pesan kosong/hanya spasi.<br>2. Kirim payload karakter spesial/XSS dan teks sangat panjang.<br>3. Kirim pertanyaan di luar topik Premium/Oyen.<br>4. Matikan internet lalu kirim pesan valid *"Harga paket 3 bulan?"*. |
| **Expected Result** | 1. Pesan kosong/spasi tidak dapat dikirim (tombol kirim nonaktif).<br>2. Input spesial disanitasi dengan aman (tidak dieksekusi/merusak UI) dan teks ekstrem dibatasi atau ditangani tanpa crash.<br>3. Pertanyaan *out-of-scope* ditolak dengan sopan dan diarahkan kembali ke topik Premium/FAQ.<br>4. Saat offline, muncul indikator gagal kirim dengan opsi **Kirim Ulang**, bukan crash. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_prm_16.jpeg](./evidence/premium/tc_prm_16.jpeg) memverifikasi input kosong pada **Tutor Oyen** membuat tombol kirim (`↑`) nonaktif (*disabled*); namun skenario **karakter tidak valid/ekstrem** serta **gangguan jaringan/timeout pada Floating AI Support (`Navi`)** belum memiliki bukti pengujian. |
| **Evidence** | [tc_prm_16.jpeg](./evidence/premium/tc_prm_16.jpeg) |
| **Status** | `Partial` |

---

## 3.4 Detail Test Case — Boundary Cases

---

### TC-PRM-17 — Batas Kuota Gratis PawPlay: Soal ke-5 vs Soal ke-6

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-17` |
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | PawPlay — Batas Jumlah Soal Gratis vs Premium |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | Exercise / PawPlay — *"Jumlah soal 5 (gratis) sisanya premium"* (hlm. 53) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` (tanpa reward `Unlimited PawPlay 24 jam`). |
| **Test Data** | Pilihan jumlah soal: `5` (batas atas gratis) dan `6` / opsi di atas `5` (batas bawah Premium). |
| **Test Steps** | 1. Buka menu **Exercise** → **PawPlay**.<br>2. Pilih/mulai sesi latihan dengan **5 soal** (nilai batas atas Free).<br>3. Selesaikan soal ke-1 hingga soal ke-5 dan verifikasi hasil.<br>4. Mulai sesi baru dan coba pilih jumlah soal **> 5** (atau lanjut ke soal ke-6). |
| **Expected Result** | 1. Pada nilai batas **5 soal**, seluruh 5 soal dapat dikerjakan dan disubmit dengan normal tanpa paywall.<br>2. Pada nilai batas **ke-6 / > 5 soal**, sistem mengunci opsi atau menampilkan paywall **Upgrade ke Premium**. |
| **Actual Result** | Sesuai ekspektasi *(terverifikasi melalui screenshot [tc_prm_17.jpeg](./evidence/premium/tc_prm_17.jpeg))*: pada **PawPlay (Mode Chill)** akun Free, batas gratis `5 soal` aktif terpilih, sedangkan seluruh opsi di atas batas (`10`, `15`, `20` soal) terkunci rapat dengan ikon gembok Premium. Status ditutup **`Pass`**. |
| **Evidence** | [tc_prm_17.jpeg](./evidence/premium/tc_prm_17.jpeg) |
| **Status** | `Pass` |

---

### TC-PRM-18 — Batas Kuota Gratis PawPlay Freestyle Mode `Mix`: Sesi ke-3 vs Sesi ke-4

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-18` |
| **Risk Mapping** | `RISK-PR-04` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Paw Spin & Daily Reward — Boundary Durasi Aktif |
| **Tipe / Prioritas** | `Boundary` \| `High` |
| **Referensi PRD** | PREMIUM §3–§4 (`Premium 3 jam`, `6 jam`, `12 jam`, `Deep Analysis 24 jam`, `Unlimited PawPlay 24 jam`, hlm. 102, 104) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock / QA Flag` (tidak dapat diuji real-time 24 jam di Production; gunakan *server mock clock* atau TTL pendek 2 menit via QA Flag di Staging). |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `High (16)` |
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
| **Risk Mapping** | `RISK-PR-01` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Premium — Daily Reward Cycle & Midnight Reset |
| **Tipe / Prioritas** | `Boundary` \| `Medium` |
| **Referensi PRD** | PREMIUM §4 Daily Reward (Day 1 s.d. Day 7, hlm. 104) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock` (butuh *server clock override* pada `23:59:50 WIB` → `00:00:05 WIB` dan seed status `Day 7` di Staging; tidak direkomendasikan di Production). |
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
| **Risk Mapping** | `RISK-PR-06` \| **Risk Level:** `Medium (8)` |
| **Modul / Fitur** | Premium — Testimoni Alumni PTN (Versi 2) |
| **Tipe / Prioritas** | `Boundary` \| `Low` |
| **Referensi PRD** | PREMIUM §6 Testimoni Versi 2 — *"Dapet reward 250rb bagi 20 orang pertama"* (hlm. 104) |
| **Environment & Testability Tools** | `Environment: Staging / Seed Data / QA Flag` (membutuhkan database staging dengan tepat `19` pendaftar terverifikasi dan fitur Testimoni v2 aktif via *feature flag*; tidak dapat diuji di Production). |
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
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Subscription — Payment Recovery & Anti Double-Charge |
| **Tipe / Prioritas** | `Edge Case` \| `Critical` |
| **Referensi PRD** | PREMIUM §7 Subscription Steps (hlm. 104–105) |
| **Environment & Testability Tools** | `Network & Lifecycle Tools`: *Charles Proxy* / *mitmproxy* (tahan/putus callback pasca *Play Billing success*) + `adb shell am force-stop` untuk simulasi *force close* sebelum callback selesai. |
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
| **Risk Mapping** | `RISK-PR-02` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Entitlement Stacking — Subscription Aktif + Reward Premium Sementara |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | PREMIUM §3 Paw Spin (`Premium 6j/12j`), §4 Daily Reward (`Premium 6j/3j`), hlm. 102, 104 |
| **Preconditions** | 1. Pengguna sudah memiliki langganan **Premium Bulanan aktif** (misal sisa masa aktif 25 hari).<br>2. Pengguna memenangkan/mengklaim reward `Premium 12 jam` atau `Premium 6 jam`. |
| **Test Data** | Akun Premium aktif (`expiry = T + 25 hari`) + Reward `Premium 12 jam`. |
| **Test Steps** | 1. Catat tanggal & jam berakhir langganan Premium sebelum klaim reward.<br>2. Lakukan Paw Spin / klaim Daily Reward hingga memperoleh `Premium 12 jam` (atau `6 jam`).<br>3. Periksa tanggal berakhir masa aktif Premium setelah reward diterima.<br>4. Tunggu atau simulasikan lewat dari 12 jam dan periksa kembali status akun. |
| **Expected Result** | 1. Reward sementara **tidak menimpa/memperpendek** masa aktif langganan utama.<br>2. Masa aktif langganan bertambah (`T + 25 hari + 12 jam`) **atau** reward tersimpan untuk digunakan setelah langganan berakhir sesuai aturan bisnis yang transparan.<br>3. Setelah 12 jam berlalu, status akun tetap **Premium Aktif**. |
| **Actual Result** | **Verifikasi parsial (`Partial`):** Screenshot [tc_prm_24.jpeg](./evidence/premium/tc_prm_24.jpeg) memverifikasi fitur **Paw Spin** tetap aktif dengan kuota `3 putaran siap` (*Gratis 1x/hari • Premium 3x/hari*) pada akun Premium aktif; namun skenario inti **klaim/aktivasi hadiah `Premium 6j/12j` saat langganan sedang berjalan** (validasi *entitlement stacking* tanpa memutus langganan aktif) belum terekam buktinya. |
| **Evidence** | [tc_prm_24.jpeg](./evidence/premium/tc_prm_24.jpeg) |
| **Status** | `Partial` |

---

### TC-PRM-25 — Masa Aktif Premium Habis Tepat di Tengah Pengerjaan Full Tryout / Practice Hard

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-25` |
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Mid-Session Expiry Handling |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | Exercise §2 Aturan Tryout (hlm. 41–42), PREMIUM §3–§4 & §9 (hlm. 102–105) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock / QA Flag` (membutuhkan masa berlaku trial/Premium singkat 3–5 menit yang berakhir tepat saat sesi Full Tryout/Practice Hard berlangsung). |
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
| **Risk Mapping** | `RISK-PR-01` \| **Risk Level:** `Critical (25)` |
| **Modul / Fitur** | Concurrency / Idempotency — Paw Spin, Daily Reward, Checkout |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | PREMIUM §3, §4, §7 (hlm. 102, 104–105) |
| **Environment & Testability Tools** | `Concurrency Tools`: *Burp Suite Repeater (Send group in parallel)* / *Postman Collection Runner* / *Charles Proxy* (throttle 3G + multi-tap <500 ms) untuk menguji *race condition* Spin, Klaim, & Bayar. |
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
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (20)` |
| **Modul / Fitur** | Cross-Platform Sync & Anti-Tampering Security |
| **Tipe / Prioritas** | `Edge Case` \| `High` |
| **Referensi PRD** | §0.5 Platform Android/iOS/Web (hlm. 2), PREMIUM §3–§4, §7 (hlm. 102–105) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock` + 2 perangkat Android fisik/emulator + *Android Date/Time Override* untuk menguji manipulasi jam lokal vs validasi waktu server. |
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
| **Risk Mapping** | `RISK-PR-05` \| **Risk Level:** `High (16)` |
| **Modul / Fitur** | Global UX Integration & Insight Premium Data Guard |
| **Tipe / Prioritas** | `Edge Case` \| `Medium` |
| **Referensi PRD** | §3.1 Arsitektur Navigasi (hlm. 3–4), Insight Acceptance Criteria — *"Sistem tidak menghasilkan kesimpulan jika data belum mencukupi"* (hlm. 99), PREMIUM §2 & §9 (hlm. 99, 105) |
| **Preconditions** | 1. Akun **baru** yang baru saja mengaktifkan **Premium** tetapi **belum pernah mengerjakan** latihan/tryout sama sekali (`total_attempts = 0`). |
| **Test Data** | Akun Premium baru dengan `0` riwayat latihan/TO. |
| **Test Steps** | 1. Dari tab **Premium**, buka sub-halaman/modal (misal **Detail Paket**, **Paw Spin**, **FAQ**, dan **AI Support**), lalu tekan tombol **Back** (hardware/app bar).<br>2. Periksa konsistensi label bahasa (ID vs EN) pada seluruh komponen halaman Premium.<br>3. Buka tab **Insight** → **Oyen Insight Premium** menggunakan akun Premium baru yang belum memiliki data pengerjaan. |
| **Expected Result** | 1. Menekan tombol **Back** mengembalikan pengguna tepat ke halaman **Premium** sebelumnya, **bukan** melompat langsung ke Beranda *(regresi [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24))*.<br>2. Label bahasa pada seluruh elemen halaman Premium konsisten dan bebas typo/campuran bahasa janggal *(regresi [BUG-04](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-04))*.<br>3. Pada **Oyen Insight Premium**, sistem **tidak** memunculkan kesimpulan/angka palsu, melainkan menampilkan *empty state* informatif yang mengajak pengguna mengerjakan latihan/Tryout terlebih dahulu. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-29 — Pencegahan Penghapusan Akun Saat Langganan Premium Masih Aktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-29` |
| **Risk Mapping** | `RISK-PR-03` \| **Risk Level:** `Critical (25)` |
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

---

## 3.6 Observasi Live `mobile-mcp` (Navigation Lock) & Acceptance Criteria Tingkat Fitur Premium

### Ringkasan Observasi Real Device (`192.168.1.14:41929` — Tab `Premium`)

Observasi dilakukan secara terbatas di dalam tab **Premium** (`15/15` aksi MCP, maksimal 1 *screenshot*/*list elements* per kondisi layar, mematuhi *Navigation Lock* tanpa keluar ke tab lain/Play Store/WhatsApp, tanpa memutar *Paw Spin* atau mengubah status akun/pembayaran):

1. **Struktur Navigasi & Layout Tab `Premium`**: Navigasi bawah terdiri dari 5 tab (`Beranda`, `Exercise`, `Insight`, `Premium` aktif, `Lainnya`). Header tab menampilkan judul **`Premium`**.
2. **Kartu Manfaat & Matriks `Gratis vs Premium` (*Premium Benefits*)**:
   - Kartu sorotan terobservasi: **`Oyen Insight`** (*"Analisis lengkap"* | *"Gratis: ringkasan"*) dan **`Weekly Challenge`** (*"Langsung ikut"* | *"Gratis: syarat bagikan"*).
   - Tabel **`Gratis vs Premium`** mengelompokkan manfaat ke dalam 2 bagian:
     - **`Bertambah dengan Premium`**: `Weekly Challenge` (`Syarat bagikan` vs `Langsung`), `Subject Challenge` (`3 sesi/hari, 5 soal` vs `Tanpa batas sesi, sampai 30 soal`), `PawPlay` (`3 sesi/hari, maks 10 soal` vs `Tanpa batas sesi, maks 50 soal`), `Full Simulation` (`1 percobaan SNBT` vs `Semua`), `Pembahasan & analisis detail tryout` (`Mengikuti akses tryout` vs `termasuk`), `Mini game` (`1 per mini game per hari` vs `Tanpa batas`), `Oyen AI (Tutor, foto soal, analisis kesalahan)` (`1 percakapan (10 balasan)` vs `Tanpa batas`), `Campus Predictor` (`1 analisis dasar` vs `Semua`), dan `Leaderboard Global, Sekolah, Tryout & PawPlay` (`Terkunci` vs `termasuk`).
     - **`Tetap gratis untuk semua`**: `Learning Path, Latihan Topik, Ulang, flashcard & jadwal`, `Daily TO & Riwayat Tryout (daftar, skor, grafik)`, `Petunjuk 3 tingkat & "Kenapa B salah?"`, `Video kurasi interaktif`, `Campus Strategy`, dan `Liga & Clan PTN`.
   - Catatan *Fair Usage Policy (FUP)* AI ditampilkan di bawah tabel: *"Fitur AI punya batas wajar pemakaian dalam waktu singkat supaya server tetap lancar untuk semua."*
3. **Cara Berlangganan (*Subscription Steps*)**: Subjudul *"Bayar lewat Google Play, Premium aktif saat itu juga."* dengan 3 langkah visual: `(1) Pilih paket — Bulanan, 3 atau 6 bulan`, `(2) Bayar — Lewat Google Play`, `(3) Langsung aktif — Di app dan web`.
4. **Floating AI Support (`Tanya Oyen` / `Navi`)**:
   - Tombol mengambang di kanan bawah berlabel **`Tanya Oyen, bantuan Premium`** (teks `Tanya Oyen`).
   - Saat di-tap, terbuka *bottom sheet* berjudul **`Navi siap bantu`** (*"Tanya soal Premium, pilih paket, atau cara berlangganan. Mau ke mana?"*) dengan backdrop `Tutup` dan 2 opsi:
     - **`Chat di app`** — *"Tanya Tutor Oyen. Memakai jatah balasan Tutor-mu."*
     - **`Lihat FAQ`** — *"Jawaban soal pembayaran, pembatalan, AI, dan reward."* (teruji live: menutup sheet dan menggulir langsung ke bagian `Pertanyaan umum` di dalam tab `Premium`).
5. **Pertanyaan Umum (*FAQ*)**: Menampilkan filter chip **`Semua`**, **`Akun`**, **`Pembayaran`**, **`Premium`**, **`Tryout`** *(dapat digulir ke kategori lain)*, 4 pertanyaan awal (`Apakah Premium berlaku di semua perangkatku?`, `Bagaimana dengan data belajarku saat aku keluar dari akun?`, `Bayarnya lewat apa?`, `Pembayaranku gagal atau masih tertunda. Bagaimana?`), serta tombol ekspansi **`Lihat 13 pertanyaan lainnya`** (total 17 pertanyaan).
6. **Bagian `Lainnya` di bawah FAQ & Temuan Gap Risiko Live vs PRD**:
   - Di bawah FAQ pada tab `Premium`, tampil kartu **`MERCH IMPIAN · 1/7 TERBUKA`** (*"Berikutnya: Gantungan Kunci. Streak 7 hari (1/7 hari)."*) dan **`Koleksi badge`**.
   - **Risiko Kesenjangan PRD teridentifikasi**: (a) Seksi **`Testimoni`** (PRD §6) tidak muncul pada build live tab `Premium`; (b) **`Daily Reward`** (PRD §4) dan hadiah **`Paw Spin`** (PRD §3) berisiko divergensi/sinkronisasi *ledger* serta klaim ganda lintas perangkat; (c) Pencampuran penamaan **`Tanya Oyen`** (tombol) vs **`Navi siap bantu`** (*bottom sheet*) dan risiko **`Chat di app`** memotong kuota gratis *Tutor Oyen* (`1 percakapan / 10 balasan`) saat pengguna hanya menanyakan info paket/pembayaran; (d) Tidak tersedia *fallback* eskalasi manusia bila AI gagal/habis kuota selain `Lihat FAQ`.

### Risk Register Singkat — Tambahan Premium

| Risk ID | Area Risiko Utama | Likelihood (1–5) | Impact (1–5) | Risk Score | Level | Cakupan TC |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `RISK-PR-01` | Klaim Ganda (*Double-Claim*), Transisi Hari/Timezone & Manipulasi Syarat *Daily Reward* | 5 | 5 | **25** | `Critical` | `TC-PRM-32`, `TC-PRM-38`, `TC-PRM-39`, `TC-PRM-40` |
| `RISK-PR-02` | Integritas *Ledger* Akun, Masa Berlaku (*Expiry*), Kuota Harian (`1x` vs `3x`) & Interupsi Putaran *Paw Spin* | 5 | 5 | **25** | `Critical` | `TC-PRM-31`, `TC-PRM-41`, `TC-PRM-42` |
| `RISK-PR-03` | Kegagalan Muat Paket (`BUG-03`), *Pending/Cancelled Payment*, Sinkronisasi App↔Web & Hapus Akun Aktif pada *Subscription Steps* | 5 | 5 | **25** | `Critical` | `TC-PRM-30`, `TC-PRM-37`, `TC-PRM-43`, `TC-PRM-44`, `TC-PRM-45` |
| `RISK-PR-04` | Ketidaktersediaan Data/*Placeholder* Mentah & Ketidakcocokan Klaim Matriks/FUP pada *Premium Benefits* | 4 | 4 | **16** | `High` | `TC-PRM-33`, `TC-PRM-46`, `TC-PRM-47` |
| `RISK-PR-05` | Kegagalan *Fallback* AI Support (*Navi/Tanya Oyen*), Pemotongan Kuota Tutor Gratis & Regresi *Back Stack* (`BUG-24`) | 4 | 4 | **16** | `High` | `TC-PRM-34`, `TC-PRM-48`, `TC-PRM-49` |
| `RISK-PR-06` | Pelanggaran Persetujuan Publikasi (*Consent*), Kebocoran PII & *Missing/Broken Placeholder* pada *Testimoni* | 4 | 5 | **20** | `Critical` | `TC-PRM-36`, `TC-PRM-50`, `TC-PRM-51` |
| `RISK-PR-07` | Kegagalan Muat/Filter *FAQ*, Kategori Kosong & Ketidakakuratan Informasi Kebijakan Kritis (*Refund*/Pembatalan) | 3 | 4 | **12** | `Medium` | `TC-PRM-35`, `TC-PRM-52` |

### Acceptance Criteria Tingkat Fitur Premium

| AC ID | Sub-Fitur / Dimensi | Kriteria Penerimaan Terukur (Feature-Level Acceptance Criteria) |
| :---: | :--- | :--- |
| `AC-PRM-01` | **Daily Reward — Anti Double-Claim & Integritas Siklus** | Setiap klaim harian wajib bersifat *server-idempotent* (`1` klaim sah per akun per hari kalender berbasis waktu server UTC+7); *rapid tap*, *network retry*, *timeout* >10 dtk, klaim serentak lintas perangkat, maupun manipulasi jam/zona waktu perangkat tidak pernah menghasilkan hadiah ganda atau membuka hari berikutnya secara ilegal. |
| `AC-PRM-02` | **Paw Spin — Ledger Akun, Masa Berlaku & Kuota** | Eksekusi *Paw Spin* wajib bersifat *atomic* di server: kuota berkurang tepat `1` (`Gratis 1x/hari`, `Premium 3x/hari`), setiap reward tercatat di *ledger* akun beserta `issued_at`, `expired_at`, dan status (`Aktif`/`Terpakai`/`Kedaluwarsa`), tidak dapat ditukar uang, dan pemutusan jaringan/*app kill* di tengah animasi tidak menghilangkan kuota tanpa hasil maupun menggandakan reward. |
| `AC-PRM-03` | **Subscription Steps — Aktivasi, Kegagalan & Pembatalan** | Daftar paket (`Bulanan`, `3 bulan`, `6 bulan`) & harga wajib sinkron antara Google Play Billing dan backend; transaksi sukses mengaktifkan *entitlement* di app dan web dalam ≤15 dtk; kegagalan/timeout >10 dtk, *pending payment*, atau pembatalan user tidak menghasilkan aktivasi palsu, *double charge*, maupun hangusnya kupon; pembatalan *auto-renewal* mempertahankan akses hingga akhir periode dan penghapusan akun saat langganan aktif wajib diblokir. |
| `AC-PRM-04` | **Premium Benefits — Anti Placeholder & Paritas Klaim** | Seluruh kartu sorotan, matriks `Gratis vs Premium`, bagian `Tetap gratis untuk semua`, dan catatan *Fair Usage* AI wajib mencerminkan *gating* aktual 100%; saat data gagal dimuat/parsial/*timeout* >10 dtk, UI menampilkan fallback aman + `Coba Lagi` tanpa *placeholder* mentah (`null`, `undefined`, `Rp0`, `Lorem ipsum`) atau crash. |
| `AC-PRM-05` | **Floating AI Support (Navi / Tanya Oyen) — Fallback & Isolasi Kuota** | Tombol mengambang `Tanya Oyen` membuka *bottom sheet* `Navi siap bantu` yang dapat ditutup kembali ke tab `Premium` tanpa melompat ke `Beranda` (`BUG-24`); opsi `Lihat FAQ` menggulir akurat ke `Pertanyaan umum`; kegagalan/*timeout* >10 dtk atau habisnya kuota Tutor menyediakan *fallback* ramah ke `FAQ` + `Coba Lagi`, serta pemakaian jatah balasan Tutor disampaikan transparan sebelum dikonsumsi. |
| `AC-PRM-06` | **Testimoni — Persetujuan Publikasi & Resiliensi Media** | Publikasi testimoni pengguna/alumni PTN (nama, foto almamater, cerita) wajib melalui *explicit opt-in consent* (default *unchecked*), mendukung pencabutan izin (*takedown*), bebas kebocoran PII sensitif, dan menampilkan *fallback* rapi (avatar inisial atau menyembunyikan seksi bersih) bila data kosong atau aset gambar gagal dimuat. |
| `AC-PRM-07` | **FAQ — Filter Akurat, Fallback Offline & Kebijakan Benar** | Seluruh kategori chip, ekspansi `Lihat 13 pertanyaan lainnya`, dan akordeon jawaban wajib menyaring akurat, menyediakan *cache* atau pesan *error/empty state* + `Coba Lagi` saat *offline*/*timeout* >10 dtk, serta menyajikan informasi pembatalan, *refund*, pembayaran tertunda, dan akses lintas perangkat sesuai kebijakan aktif. |

---

## 3.7 Detail Test Case — Premium Tambahan (User Critical Journey & Risk-Based Testing)

### A. Detail Test Case — User Critical Journey (`TC-PRM-30` s.d. `TC-PRM-37`)

---

### TC-PRM-30 — Alur *End-to-End* 3 Langkah Langganan (`Pilih Paket` → `Bayar Google Play` → `Langsung Aktif di App & Web`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-30` |
| **Modul / Fitur** | Premium — Subscription Steps (App & Web Instant Activation) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD §0.5, PREMIUM §7 (hlm. 104–105); Observasi Live `Cara berlangganan`: `(1) Pilih paket (Bulanan, 3 atau 6 bulan)`, `(2) Bayar (Lewat Google Play)`, `(3) Langsung aktif (Di app dan web)` |
| **Environment & Testability Tools** | `Environment & Network Tools`: Google Play Billing *License Tester* (Staging) + *Charles Proxy* / *mitmproxy* (simulasi *timeout* >10 detik pasca *billing success*). |
| **Preconditions** | 1. Pengguna login dengan akun `Free` yang sama pada perangkat Android (*Google Play Billing sandbox/test account* aktif) dan sesi Web Oyen.<br>2. Koneksi internet stabil pada kedua perangkat. |
| **Test Data** | Paket langganan `Bulanan` (atau `3 bulan`/`6 bulan`) pada akun *Google Play license tester*. |
| **Test Steps** | 1. Pada tab `Premium`, tinjau 3 langkah di bagian **Cara berlangganan** lalu tap CTA pemilihan paket.<br>2. Verifikasi paket `Bulanan`, `3 bulan`, dan `6 bulan` tampil dengan harga, periode tagih, dan informasi perpanjangan yang jelas.<br>3. Pilih paket `Bulanan` dan selesaikan transaksi *sandbox* melalui **Google Play Billing**.<br>4. Kembali ke tab `Premium` di aplikasi Android dan verifikasi status langganan serta hilangnya kunci pada fitur Premium.<br>5. Buka/refresh akun yang sama di **Web Oyen** dan verifikasi status *entitlement* Premium. |
| **Expected Result** | 1. Seluruh 3 langkah berlangganan berjalan mulus tanpa error atau penundaan berlebih.<br>2. Status akun berubah menjadi **Premium Aktif** beserta tanggal masa berlaku baik di aplikasi Android maupun di Web.<br>3. Riwayat transaksi/receipt tercatat tunggal tanpa duplikasi tagihan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Free` berada di tab `Premium` dengan layanan Google Play Billing aktif, **When** pengguna memilih paket valid (`Bulanan`/`3 bulan`/`6 bulan`) dan menyelesaikan pembayaran *sandbox*, **Then** (1) status akun di aplikasi Android berubah ke `Premium Aktif` dengan tanggal berakhir akurat dalam ≤15 detik, (2) sesi Web akun yang sama merefleksikan status `Premium Aktif` setelah refresh tanpa perlu bayar ulang, (3) hanya terbentuk tepat `1` transaksi & `1` *entitlement* aktif di backend, dan (4) jika terjadi *timeout* >10 detik atau jaringan putus sesaat pasca otorisasi bayar, sistem menampilkan status pemrosesan/tombol `Pulihkan Pembelian` dan tetap mengaktifkan Premium secara otomatis saat koneksi pulih tanpa *double charge*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-31 — Alur *End-to-End* Pemutaran *Paw Spin*, Pencatatan *Ledger* Akun & Masa Berlaku Reward

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-31` |
| **Modul / Fitur** | Premium — Paw Spin (Spin-to-Ledger & Validity Tracking) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-02` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §3 (hlm. 99–102); Evidence Live `tc_prm_14.jpeg` & `tc_prm_24.jpeg` (`Gratis 1x sehari, Premium 3x`, *"Hadiah tidak bisa ditukar dengan uang."*) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` (`spin_quota = 1`) atau `Premium` (`spin_quota = 3`) pada perangkat Android dengan koneksi internet stabil.<br>2. Daftar riwayat/inventaris reward akun sebelum putaran telah dicatat. |
| **Test Data** | Akun dengan `spin_quota >= 1`; jenis reward yang dapat keluar: kupon diskon, akses trial/AI chat, atau stiker/item sesuai konfigurasi aktif. |
| **Test Steps** | 1. Dari tab `Premium`, buka fitur **Paw Spin** dan catat sisa kuota putaran (`N`) serta ketentuan *"Hadiah tidak bisa ditukar dengan uang."*.<br>2. Tap tombol **Putar** sekali dan tunggu hingga roda berhenti serta modal hadiah muncul.<br>3. Catat nama reward, kode/ID reward, dan tanggal/jam masa berlaku (*expiry*) yang ditampilkan.<br>4. Tutup modal, *force-close* lalu buka kembali aplikasi menuju tab `Premium` → riwayat/inventaris reward.<br>5. Verifikasi sisa kuota menjadi `N - 1`, reward tercatat di akun, dan jika reward berupa kupon/akses fitur, uji pemakaiannya 1x sesuai ketentuan. |
| **Expected Result** | 1. Roda berputar lancar, menampilkan 1 hadiah yang konsisten dengan catatan server, dan sisa kuota berkurang tepat `1`.<br>2. Reward tetap muncul di riwayat/inventaris akun pasca *restart* beserta informasi masa berlaku (`Aktif` hingga `expired_at`).<br>3. Reward dapat dipakai sesuai jenisnya dan statusnya berubah menjadi `Terpakai` setelah digunakan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun memiliki `spin_quota = N (≥1)` di `Premium → Paw Spin`, **When** pengguna men-tap `Putar` satu kali lalu melakukan *restart* aplikasi dan memeriksa inventaris akun, **Then** (1) `spin_quota` berkurang tepat menjadi `N - 1`, (2) tepat `1` entri reward baru tersimpan persisten di *ledger* akun lengkap dengan `issued_at`, `expired_at` (bila berjangka waktu), dan status `Aktif`, (3) label aturan *"Hadiah tidak bisa ditukar dengan uang"* tampil jelas tanpa opsi pencairan tunai, dan (4) jika terjadi error jaringan/*timeout* >10 detik saat menekan `Putar`, aplikasi menampilkan pesan gagal + `Coba Lagi` tanpa mengurangi kuota bila spin belum tercatat di server. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-32 — Alur *End-to-End* Klaim *Daily Reward* Harian Pasca Syarat Aktivitas & Progres Siklus 7 Hari

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-32` |
| **Modul / Fitur** | Premium — Daily Reward (Eligibility-to-Claim 7-Day Loop) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §4 (hlm. 104); Audit PRD (`Daily Reward` 7 hari & syarat aktivitas harian) |
| **Preconditions** | 1. Pengguna login dengan akun uji pada `Hari ke-1` siklus *Daily Reward* dan belum mengklaim hadiah hari ini.<br>2. Saldo awal XP / kuota *Paw Spin* / status fitur trial tercatat. |
| **Test Data** | Akun pada `Hari ke-1` (belum memenuhi syarat aktivitas harian) → menyelesaikan 1 aktivitas belajar/latihan harian yang sah. |
| **Test Steps** | 1. Buka bagian **Daily Reward** dan verifikasi status `Hari ke-1` sebelum syarat aktivitas terpenuhi.<br>2. Selesaikan 1 aktivitas belajar/latihan sesuai persyaratan yang ditampilkan.<br>3. Kembali ke **Daily Reward**, verifikasi status `Hari ke-1` berubah menjadi siap diklaim (`Klaim`), lalu tap **Klaim** sekali.<br>4. Verifikasi animasi/konfirmasi penerimaan hadiah, perubahan status `Hari ke-1` menjadi `Terklaim` (tombol nonaktif), dan status `Hari ke-2` terkunci hingga besok.<br>5. *Force-close* dan buka kembali aplikasi untuk memastikan hadiah dan progres `Hari ke-1` persisten di akun. |
| **Expected Result** | 1. Klaim hanya terbuka setelah syarat aktivitas harian terpenuhi.<br>2. Hadiah `Hari ke-1` langsung masuk tepat `1x` ke akun (XP/putaran spin/trial sesuai konfigurasi) dan status `Terklaim` bertahan pasca *restart*.<br>3. Tombol klaim tidak lagi bisa ditekan ulang untuk hari yang sama. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada pada `Hari ke-1` *Daily Reward* dan telah menyelesaikan syarat aktivitas harian yang valid, **When** pengguna men-tap `Klaim` sekali lalu memuat ulang aplikasi, **Then** (1) hadiah `Hari ke-1` dikreditkan tepat `1x` ke saldo/inventaris akun dalam ≤5 detik, (2) status kartu `Hari ke-1` berubah permanen menjadi `Terklaim` (nonaktif) dan `Hari ke-2` tetap terkunci hingga pergantian hari server, (3) status progres bertahan 100% pasca *force-close*, dan (4) jika jaringan terputus/*timeout* >10 detik saat men-tap `Klaim`, muncul pesan gagal + `Coba Lagi` tanpa mengkreditkan hadiah ganda saat dicoba ulang. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-33 — Alur Evaluasi Nilai Tambah (`Gratis vs Premium` & `Tetap Gratis untuk Semua`) menuju Keputusan Pilih Paket

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-33` |
| **Modul / Fitur** | Premium — Premium Benefits (Comparison-to-Conversion Journey) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-04` — `High (16)` |
| **Referensi PRD / Live** | PRD PREMIUM §2 (hlm. 99); Observasi Live `Oyen Insight`, `Weekly Challenge`, tabel `Gratis vs Premium` (`Bertambah dengan Premium` & `Tetap gratis untuk semua`) + catatan FUP AI |
| **Preconditions** | 1. Pengguna login dengan akun `Free` pada real device Android dengan koneksi stabil dan ukuran font sistem standar maupun *Large Font* (aksesibilitas). |
| **Test Data** | Daftar 9 item `Bertambah dengan Premium`, 6 item `Tetap gratis untuk semua`, serta catatan *Fair Usage* AI. |
| **Test Steps** | 1. Buka tab `Premium` dan gulir dari kartu sorotan (`Oyen Insight`, `Weekly Challenge`) melalui seluruh matriks **Gratis vs Premium** hingga bagian **Tetap gratis untuk semua**.<br>2. Periksa keterbacaan kolom `Gratis` vs `Premium` di seluruh baris (tidak tumpang tindih dengan tombol floating `Tanya Oyen` dan tidak terpotong).<br>3. Baca catatan batas wajar pemakaian AI (*Fair Usage Policy*) di bawah tabel.<br>4. Lanjutkan menggulir ke **Cara berlangganan** dan tap CTA pilih paket untuk memverifikasi transisi mulus ke daftar paket. |
| **Expected Result** | 1. Seluruh kartu sorotan, 9 baris peningkatan Premium, 6 baris fitur gratis, dan catatan FUP AI tampil lengkap, rapi, dan konsisten dalam Bahasa Indonesia.<br>2. Tombol mengambang `Tanya Oyen` tidak menghalangi teks atau CTA penting secara permanen saat halaman digulir sampai bawah.<br>3. CTA pilih paket merespons instan dan membuka rincian paket tanpa kehilangan konteks halaman. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Free` membuka tab `Premium` pada real device Android, **When** pengguna menelusuri kartu manfaat, tabel `Gratis vs Premium`, bagian `Tetap gratis untuk semua`, dan men-tap CTA pilih paket, **Then** (1) 100% baris manfaat & catatan FUP AI terender lengkap tanpa *placeholder* mentah, teks terpotong, atau overlap permanen dengan tombol `Tanya Oyen`, (2) transisi ke pemilihan paket berhasil dalam ≤3 detik pada jaringan normal, dan (3) jika pemuatan konten gagal/*timeout* >10 detik, layar menampilkan pesan error informatif + tombol `Coba Lagi` tanpa *blank screen* atau crash. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-34 — Alur Bantuan Pra-Berlangganan via `Tanya Oyen` → Bottom Sheet `Navi Siap Bantu` (`Lihat FAQ` & `Chat di app`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-34` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi` / `Tanya Oyen`) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-05` — `High (16)` |
| **Referensi PRD / Live** | PRD §3.1, PREMIUM §8 (hlm. 105); Observasi Live tombol `Tanya Oyen, bantuan Premium` → sheet `Navi siap bantu` (`Chat di app` — *"Memakai jatah balasan Tutor-mu"*, `Lihat FAQ`, backdrop `Tutup`) |
| **Preconditions** | 1. Pengguna akun `Free` berada pada posisi atas/tengah tab `Premium` dengan koneksi internet stabil.<br>2. Sisa kuota balasan Tutor Oyen dicatat sebelum pengujian. |
| **Test Data** | Pertanyaan pra-berlangganan: *"Bedanya paket 3 bulan dan 6 bulan apa?"*. |
| **Test Steps** | 1. Dari bagian atas/tengah tab `Premium`, tap tombol mengambang **Tanya Oyen**.<br>2. Verifikasi *bottom sheet* **Navi siap bantu** tampil dengan 2 opsi (`Chat di app` beserta info *"Memakai jatah balasan Tutor-mu."* dan `Lihat FAQ`).<br>3. Tap **Lihat FAQ** dan verifikasi sheet tertutup serta layar menggulir tepat ke bagian **Pertanyaan umum** di dalam tab `Premium`.<br>4. Tap kembali tombol **Tanya Oyen** → pilih **Chat di app** → kirim 1 pertanyaan pra-berlangganan → verifikasi balasan relevan tentang paket/benefit Premium.<br>5. Kembali dari layar chat menggunakan tombol kembali in-app/hardware `Back` dan pastikan pengguna kembali ke tab `Premium`. |
| **Expected Result** | 1. Opsi `Lihat FAQ` langsung memposisikan layar pada bagian `Pertanyaan umum` tanpa berpindah tab.<br>2. Opsi `Chat di app` membuka ruang chat dan menghasilkan jawaban akurat seputar paket/benefit Premium.<br>3. Menutup chat mengembalikan pengguna ke tab `Premium` dengan mulus. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di tab `Premium` dengan koneksi stabil, **When** pengguna men-tap `Tanya Oyen`, menguji `Lihat FAQ`, lalu membuka `Chat di app` dan mengirim 1 pertanyaan paket Premium, **Then** (1) `Lihat FAQ` menutup *bottom sheet* dan menggulir tepat ke header `Pertanyaan umum` dalam ≤1 detik, (2) `Chat di app` menampilkan informasi penggunaan jatah balasan secara eksplisit sebelum/saat dipilih dan memberikan jawaban relevan dalam ≤10 detik, (3) tombol kembali mengembalikan pengguna ke tab `Premium`, dan (4) jika permintaan AI *timeout* >10 detik atau *offline*, muncul pesan gagal + opsi `Coba Lagi` dan pintasan `Lihat FAQ` tanpa crash. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-35 — Alur Pencarian Jawaban Mandiri di *Pertanyaan Umum* (Filter Chip, Ekspansi `Lihat 13 Pertanyaan Lainnya` & Akordeon)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-35` |
| **Modul / Fitur** | Premium — FAQ (`Pertanyaan umum`) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-07` — `Medium (12)` |
| **Referensi PRD / Live** | PRD PREMIUM §9 (hlm. 105); Observasi Live `Pertanyaan umum` (`Semua`, `Akun`, `Pembayaran`, `Premium`, `Tryout`, dst.; 4 item awal + tombol `Lihat 13 pertanyaan lainnya`) |
| **Preconditions** | 1. Pengguna berada pada tab `Premium` bagian **Pertanyaan umum** dengan koneksi internet aktif. |
| **Test Data** | Chip kategori `Semua`, `Akun`, `Pembayaran`, `Premium`, `Tryout` (+ chip hasil scroll horizontal: `AI Tutor`, `Reward`, `Pembatalan dan masa aktif`); pertanyaan uji: *"Pembayaranku gagal atau masih tertunda. Bagaimana?"*. |
| **Test Steps** | 1. Verifikasi kondisi awal chip `Semua` aktif menampilkan 4 pertanyaan pertama dan tombol **Lihat 13 pertanyaan lainnya**.<br>2. Tap tombol **Lihat 13 pertanyaan lainnya** dan pastikan seluruh 17+ pertanyaan tampil tanpa duplikasi.<br>3. Tap satu per satu chip kategori (termasuk menggeser bar chip secara horizontal) dan verifikasi hanya pertanyaan kategori terkait yang tampil.<br>4. Pada chip `Pembayaran`, tap akordeon *"Pembayaranku gagal atau masih tertunda. Bagaimana?"* untuk membuka jawaban, lalu tap ulang untuk menutup.<br>5. Kembali ke chip `Semua` dan verifikasi state tampilan pulih rapi. |
| **Expected Result** | 1. Tombol ekspansi menampilkan seluruh sisa pertanyaan secara lengkap.<br>2. Setiap chip kategori menyaring daftar pertanyaan dengan tepat dan menandai chip aktif secara visual.<br>3. Akordeon membuka/menutup dengan mulus tanpa *glitch* layout atau lompatan scroll ekstrem. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna berada di bagian `Pertanyaan umum` pada tab `Premium`, **When** pengguna men-tap `Lihat 13 pertanyaan lainnya`, mengganti chip kategori, serta membuka dan menutup akordeon pertanyaan, **Then** (1) seluruh 17+ pertanyaan termuat lengkap tanpa duplikasi ID/judul, (2) 100% item yang tampil pada setiap chip cocok dengan kategorinya, (3) teks jawaban dapat dibaca penuh tanpa terpotong layar atau tertutup tombol `Tanya Oyen`, dan (4) jika jaringan terputus saat berpindah kategori/*timeout* >10 detik, FAQ tetap menampilkan data *cache* lokal atau pesan error ramah + `Coba Lagi` tanpa crash. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-36 — Alur Eksplorasi *Testimoni* & Submisi Cerita Alumni PTN dengan Persetujuan Publikasi Eksplisit (*Opt-In Consent*)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-36` |
| **Modul / Fitur** | Premium — Testimoni (Social Proof & Opt-In Publication Journey) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-06` — `Critical (20)` |
| **Referensi PRD / Live** | PRD PREMIUM §6 Testimoni v1 & v2 (hlm. 104); Gap Live: seksi `Testimoni` belum tampil di build live tab `Premium` saat observasi |
| **Preconditions** | 1. Fitur **Testimoni** (tampilan testimoni Play Store/alumni pada tab `Premium` serta alur submisi testimoni alumni PTN) telah diaktifkan pada build target/staging.<br>2. Pengguna login dengan akun valid yang memenuhi syarat submisi testimoni. |
| **Test Data** | Cerita perkembangan belajar valid (`150` karakter), foto almamater format JPG/PNG (`< 2 MB`), nama tampilan (`Inisial/Nama Depan`), PTN & prodi tujuan, serta kotak centang persetujuan publikasi (*default unchecked*). |
| **Test Steps** | 1. Pada tab `Premium`, gulir ke seksi **Testimoni** dan geser kartu testimoni (Play Store / alumni PTN) untuk memverifikasi isi kutipan, nama/label PTN, dan foto/avatar.<br>2. Buka alur kirim **Testimoni Alumni PTN**, isi cerita perkembangan belajar dan unggah foto almamater valid.<br>3. Verifikasi kotak centang **Persetujuan Publikasi** berada dalam kondisi **tidak tercentang** (*unchecked*) secara default beserta ringkasan ruang lingkup penggunaan data.<br>4. Centang persetujuan publikasi secara eksplisit, lalu tekan **Kirim Testimoni**.<br>5. Verifikasi status submisi tercatat (`Menunggu Moderasi`), bukti persetujuan tersimpan di backend (`consent_given = true`, `consent_timestamp`), dan tidak langsung tayang publik sebelum lulus moderasi. |
| **Expected Result** | 1. Seksi Testimoni di tab `Premium` tampil informatif dan dapat digeser mulus.<br>2. Submisi testimoni berhasil tercatat dengan status moderasi dan bukti *opt-in consent* yang dapat diaudit.<br>3. Konten baru tidak tayang secara publik sebelum diverifikasi moderator. |
| **Acceptance Criteria (Given/When/Then)** | **Given** fitur `Testimoni` aktif di tab `Premium` dan pengguna mengisi formulir submisi testimoni lengkap, **When** pengguna meninjau ketentuan publikasi, mencentang kotak *opt-in consent* (yang default-nya *unchecked*), dan menekan `Kirim Testimoni`, **Then** (1) submisi sukses (`HTTP 2xx`) dengan status `Menunggu Moderasi` dan `consent_given = true` beserta *timestamp* & versi kebijakan tersimpan di server, (2) testimoni tidak langsung tampil publik sebelum disetujui moderasi, dan (3) jika unggah foto atau submisi mengalami *timeout* >10 detik / putus jaringan di real device, aplikasi membatalkan pengiriman secara aman, mempertahankan isian form, dan menampilkan opsi `Coba Lagi` tanpa memublikasikan data parsial. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-37 — Alur Manajemen & Pembatalan Perpanjangan Otomatis (*Cancel Auto-Renewal*) dengan Retensi Akses Hingga Akhir Periode

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-37` |
| **Modul / Fitur** | Premium — Subscription Steps (Manage & Cancel Auto-Renewal) |
| **Pendekatan / Risk** | `User Critical Journey (UCJ)` \| `RISK-PR-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §7 & §9 FAQ (*Pembatalan dan masa aktif*, hlm. 104–105); Evidence Live `tc_prm_24.jpeg` (opsi `Kelola langganan`) |
| **Preconditions** | 1. Pengguna login dengan akun **Premium Aktif** (*sandbox Google Play subscription* dengan `auto_renew = true` dan sisa masa aktif masih berjalan). |
| **Test Data** | Langganan aktif `Bulanan` (`expiry_at = T_end`, `auto_renew = true`). |
| **Test Steps** | 1. Buka tab `Premium` dan verifikasi status langganan aktif beserta tanggal perpanjangan berikutnya (`T_end`) dan tombol **Kelola langganan**.<br>2. Tap **Kelola langganan** → lakukan pembatalan perpanjangan otomatis pada manajemen langganan Google Play (*sandbox*).<br>3. Kembali ke aplikasi Oyen Tembus PTN (refresh tab `Premium` atau lakukan *restart* aplikasi).<br>4. Verifikasi status langganan di tab `Premium` dan uji akses fitur Premium (`Full Tryout` / `Oyen Insight Premium`) sebelum `T_end`.<br>5. Setelah melewati `T_end` (*sandbox renewal cycle* berakhir), periksa kembali status akun. |
| **Expected Result** | 1. Setelah pembatalan, status berubah informatif (mis. `Aktif hingga <T_end> — Tidak diperpanjang otomatis`).<br>2. Seluruh fitur Premium tetap dapat diakses penuh hingga tepat `T_end` (tidak dicabut prematur).<br>3. Setelah `T_end`, akun kembali ke `Free` tanpa penagihan siklus baru. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun memiliki langganan `Premium Aktif` dengan `auto_renew = true` hingga `T_end`, **When** pengguna membatalkan perpanjangan melalui `Kelola langganan` lalu kembali ke aplikasi sebelum dan sesudah `T_end`, **Then** (1) status di tab `Premium` tersinkron menjadi non-perpanjangan dalam ≤30 detik (atau pasca *refresh*), (2) 100% fitur Premium tetap terbuka sampai tepat `T_end`, (3) pada `T_end + 1 menit` akun kembali ke `Free` dengan `0` tagihan baru, dan (4) jika sinkronisasi status gagal/*timeout* >10 detik saat kembali ke aplikasi, sistem tidak mencabut akses secara salah dan menampilkan tombol `Muat Ulang Status`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### B. Detail Test Case — Risk-Based Testing (`TC-PRM-38` s.d. `TC-PRM-52`)

---

### TC-PRM-38 — Pencegahan Klaim Ganda (*Anti Double-Claim*) *Daily Reward* Saat *Network Retry*, *Offline Queue*, & *Timeout* >10 Detik

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-38` |
| **Modul / Fitur** | Premium — Daily Reward (Server Idempotency & Retry Guard) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §4 Daily Reward (hlm. 104); Risiko prioritas pencegahan klaim ganda |
| **Environment & Testability Tools** | `Network & Concurrency Tools`: *Charles Proxy* / *mitmproxy* (inject *timeout* >10 detik & *replay request* klaim) atau *Android Network Link Conditioner* untuk memverifikasi *idempotency key* anti *double-claim*. |
| **Preconditions** | 1. Pengguna memenuhi syarat klaim *Daily Reward* hari berjalan (`Hari ke-N`, belum diklaim).<br>2. Perangkat uji tersambung ke *proxy/network conditioner* untuk menyimulasikan *response timeout* (>10 detik) dan *packet drop* pasca request sampai ke server.<br>3. Saldo awal XP / kuota *Paw Spin* / status trial tercatat. |
| **Test Data** | 1 request klaim valid yang sukses di server namun responsnya ter-drop (`client timeout >10 detik`), diikuti 2x percobaan klik ulang tombol `Coba Lagi` / `Klaim`. |
| **Test Steps** | 1. Buka **Daily Reward** dan aktifkan simulasi *response drop/latency* 15 detik pada endpoint klaim.<br>2. Tap tombol **Klaim** pada `Hari ke-N` sehingga request sampai ke server tetapi klien mengalami *timeout* >10 detik.<br>3. Pulihkan jaringan normal, lalu tekan tombol **Coba Lagi** (dan ulangi sekali lagi jika tombol masih aktif) serta kirim ulang *replay request* dengan payload sama via proxy.<br>4. Refresh halaman dan periksa saldo XP / kuota *Paw Spin* / riwayat reward di akun serta log backend. |
| **Expected Result** | 1. Saat *timeout* >10 detik, klien menghentikan *loading* dengan pesan kegagalan koneksi dan tombol `Coba Lagi` (tidak *hang* permanen).<br>2. Saat dicoba ulang/di-replay, backend mengenali klaim `Hari ke-N` sudah pernah diproses (*idempotent*) dan tidak mengkreditkan hadiah kedua kalinya.<br>3. UI langsung menyinkronkan status `Hari ke-N` menjadi `Terklaim`, dan total penambahan hadiah di akun tepat `1x`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun berhak mengklaim `Hari ke-N` *Daily Reward* dengan saldo awal `S`, **When** request klaim pertama sukses di server tetapi mengalami *client timeout* >10 detik lalu pengguna/klien melakukan *retry* 2x setelah jaringan pulih, **Then** (1) klien membatalkan *spinner* dalam ≤10 detik dan menampilkan opsi `Coba Lagi`, (2) total saldo/inventaris akun menjadi tepat `S + 1x hadiah Hari ke-N` (selisih duplikasi = `0`), (3) backend mengembalikan status idempoten/`409 Already Claimed` tanpa membuat entri *ledger* kedua, dan (4) UI `Daily Reward` langsung mengunci kartu `Hari ke-N` sebagai `Terklaim`. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-39 — Pencegahan Klaim Ganda *Daily Reward* Lintas Perangkat (*Multi-Device Concurrent Claim*) & Manipulasi Zona Waktu

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-39` |
| **Modul / Fitur** | Premium — Daily Reward (Multi-Device Concurrency & Timezone Guard) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-01` — `Critical (25)` |
| **Referensi PRD / Live** | PRD §0.5, PREMIUM §4 Daily Reward (hlm. 104) |
| **Environment & Testability Tools** | `Environment & Concurrency Tools`: `Staging / Mock Clock` + 2 perangkat simultan (<500 ms) atau *Burp Repeater* / *curl parallel* + ubah *timezone* perangkat lokal untuk memverifikasi *anti concurrent double-claim*. |
| **Preconditions** | 1. Akun yang sama login simultan pada **Device A** (Android) dan **Device B** (Android/Web) dalam keadaan siap klaim `Hari ke-N`.<br>2. Saldo awal hadiah akun dicatat. |
| **Test Data** | Eksekusi tombol `Klaim` secara bersamaan (`Δt < 500 ms`) di Device A & Device B; perubahan zona waktu perangkat dari `UTC+7` (WIB) ke `UTC+14` (Kiritimati) pada pukul `22:00 WIB`. |
| **Test Steps** | 1. Buka layar **Daily Reward** pada Device A dan Device B secara bersamaan sehingga keduanya menampilkan tombol `Klaim` aktif untuk `Hari ke-N`.<br>2. Tekan tombol **Klaim** secara serentak (`< 0,5 detik`) pada kedua perangkat.<br>3. Verifikasi respons pada kedua perangkat dan total perubahan hadiah pada akun.<br>4. Pada Device A (pukul `22:00 WIB`), matikan zona waktu otomatis lalu ubah *timezone* perangkat ke `UTC+14` sehingga jam lokal menunjukkan hari esok (`05:00`), lalu buka ulang **Daily Reward** dan coba klaim `Hari ke-(N+1)`. |
| **Expected Result** | 1. Tepat **1** perangkat berhasil mengklaim (`HTTP 200`), sementara perangkat lainnya menerima penolakan terkelola (status diperbarui menjadi `Terklaim`) tanpa *crash* dan tanpa kredit ganda.<br>2. Perubahan *timezone* lokal tidak membuka klaim `Hari ke-(N+1)` karena perhitungan hari kalender murni mengikuti server time. |
| **Acceptance Criteria (Given/When/Then)** | **Given** 1 akun login di Device A dan Device B dengan `Hari ke-N` siap diklaim, **When** keduanya menekan `Klaim` serentak (`< 500 ms`) lalu Device A memajukan *timezone* lokal melewati tengah malam, **Then** (1) hanya tepat `1` klaim sukses tercatat di *ledger* server dan saldo bertambah tepat `1x`, (2) perangkat kedua menerima status `409`/pesan *"Hadiah hari ini sudah diklaim"* dan memperbarui UI ke `Terklaim` tanpa *crash*, (3) `Hari ke-(N+1)` tetap terkunci meski jam lokal perangkat berada di hari berikutnya, dan (4) jika salah satu perangkat kehilangan jaringan saat sinkronisasi, status akan terkoreksi otomatis menjadi `Terklaim` begitu kembali *online*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-40 — Pencegahan Klaim *Daily Reward* Sebelum Syarat Aktivitas Terpenuhi & Integritas Pasca *App Kill*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-40` |
| **Modul / Fitur** | Premium — Daily Reward (Eligibility Bypass Guard & App-Kill Recovery) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-01` — `Critical (20)` |
| **Referensi PRD / Live** | PRD PREMIUM §4 Daily Reward (hlm. 104) |
| **Preconditions** | 1. Akun uji berada pada hari baru `Hari ke-N` dengan `0` aktivitas belajar/latihan diselesaikan hari ini.<br>2. Tersedia akses uji API (*token* akun sah) untuk memverifikasi validasi *server-side*. |
| **Test Data** | Request langsung `POST /daily-reward/claim` sebelum syarat terpenuhi; skenario kedua: *force-close* aplikasi tepat saat progress bar klaim berputar pasca syarat terpenuhi. |
| **Test Steps** | 1. Pada kondisi `0` aktivitas hari ini, periksa status tombol klaim pada UI **Daily Reward** (harus terkunci/mengarahkan menyelesaikan aktivitas).<br>2. Kirim request langsung ke endpoint klaim menggunakan token akun sah sebelum syarat terpenuhi.<br>3. Selesaikan syarat aktivitas harian yang valid, kembali ke **Daily Reward**, tap **Klaim**, dan segera lakukan *force-close* aplikasi tepat setelah request terkirim (`~300 ms`).<br>4. Buka kembali aplikasi dan verifikasi status `Hari ke-N` serta saldo hadiah di akun. |
| **Expected Result** | 1. Endpoint klaim menolak permintaan tanpa pemenuhan syarat aktivitas (`HTTP 403/422`) dan tidak mengkreditkan hadiah.<br>2. Pasca *force-close* saat klaim sah, status di aplikasi sinkron dengan hasil server (jika klaim sudah tereksekusi, hadiah masuk `1x` dan kartu berstatus `Terklaim`; jika belum, tombol `Klaim` tetap tersedia tanpa hadiah parsial). |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun belum menyelesaikan aktivitas harian wajib untuk `Hari ke-N`, **When** panggilan API klaim dikirim langsung (uji *bypass*) lalu pada percobaan kedua aplikasi di-*force-close* di tengah klaim yang sah, **Then** (1) klaim ilegal ditolak *server-side* (`HTTP 403`/`422`) dengan perubahan saldo = `0`, (2) pasca *force-close* pada klaim sah dan *relaunch*, status UI (`Terklaim` vs `Klaim`) 100% konsisten dengan status *ledger* server (`1x` hadiah atau `0x` hadiah, tidak pernah `2x` atau *stuck* terkunci tanpa hadiah), dan (3) kegagalan jaringan saat *relaunch* menampilkan tombol `Muat Ulang` dalam ≤10 detik. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-41 — Ketahanan *Paw Spin* Saat Koneksi Putus / *Force Close* di Tengah Animasi Roda (Anti Hilang Kuota & Anti Duplikat)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-41` |
| **Modul / Fitur** | Premium — Paw Spin (Mid-Spin Interruption & Atomic Transaction) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-02` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §3 Paw Spin (hlm. 99–102); Risiko prioritas pencatatan reward *Paw Spin* di akun |
| **Environment & Testability Tools** | `Network & Lifecycle Tools`: *Charles Proxy* / *mitmproxy* (putus koneksi di tengah animasi roda) + `adb shell am force-stop` untuk memverifikasi *server-atomic Paw Spin*. |
| **Preconditions** | 1. Pengguna akun `Premium` (`spin_quota = 3`) atau `Free` (`spin_quota = 1`) berada di modal **Paw Spin**.<br>2. Daftar riwayat reward akun sebelum spin telah dicatat. |
| **Test Data** | Skenario A: Aktifkan *Airplane Mode* tepat `0,5 detik` setelah tap `Putar` (saat roda sedang berputar).<br>Skenario B: *Force-close* aplikasi di tengah animasi roda berputar, lalu buka kembali aplikasi. |
| **Test Steps** | 1. Catat `spin_quota` awal (`N`) dan jumlah item pada riwayat reward akun (`R`).<br>2. Tap tombol **Putar** sekali; segera aktifkan *Airplane Mode* (Skenario A) atau *force-close* aplikasi (Skenario B) sebelum animasi modal hadiah selesai.<br>3. Nonaktifkan *Airplane Mode* / buka kembali aplikasi menuju tab `Premium` → **Paw Spin** dan riwayat reward akun.<br>4. Bandingkan `spin_quota` akhir dan jumlah entri reward (`R_akhir`) terhadap log transaksi server. |
| **Expected Result** | 1. Tidak pernah terjadi kondisi "kuota terpotong tanpa hadiah tercatat" maupun "hadiah tercatat tanpa kuota terpotong".<br>2. Jika server sudah mengeksekusi spin sebelum putus koneksi, maka `spin_quota = N - 1` dan tepat `1` reward baru (`R + 1`) tercatat di akun beserta notifikasi/riwayatnya.<br>3. Jika request belum mencapai server, maka `spin_quota` tetap `N` dan `R_akhir = R`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun memiliki `spin_quota = N (≥1)` dan `R` reward tercatat di akun, **When** koneksi diputus (*Airplane Mode*) atau aplikasi di-*force-close* di tengah animasi putaran *Paw Spin* lalu pengguna kembali *online*, **Then** (1) invariants atomik server selalu terpenuhi: `(spin_quota == N - 1 && jumlah_reward == R + 1)` **atau** `(spin_quota == N && jumlah_reward == R)`, (2) aplikasi tidak *crash* atau *hang* pada animasi roda >10 detik melainkan menampilkan status error/pemulihan yang jelas, dan (3) reward yang sudah terbentuk di server langsung terlihat di riwayat/inventaris akun setelah pulih koneksi tanpa perlu memutar ulang. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-42 — Integritas Masa Berlaku (*Expiry*), Pencatatan *Ledger* Akun, & Pemisahan Kuota Harian *Paw Spin* (`Gratis 1x` vs `Premium 3x`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-42` |
| **Modul / Fitur** | Premium — Paw Spin (Expiry Ledger, Tier Quota Split & Daily Reset) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-02` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §3 (hlm. 102); Evidence Live `tc_prm_24.jpeg` (`Gratis 1x sehari, Premium 3x`, `3 putaran siap`) & `tc_prm_14.jpeg` (`Putaran hari ini habis`) |
| **Environment & Testability Tools** | `Environment: Staging / Mock Clock / QA Flag` (butuh percepatan *expiry* & simulasi downgrade `Premium` → `Free` pada backend staging untuk memverifikasi reset kuota harian `3x` → `1x`). |
| **Preconditions** | 1. Akun uji `Premium` memiliki kuota harian `3 putaran siap` dan telah memenangkan minimal 1 reward berjangka waktu (misal kupon diskon / trial akses).<br>2. Environment uji mendukung simulasi *downgrade* ke `Free` dan transisi reset harian server (`00:00 WIB`). |
| **Test Data** | Akun `Premium` (kuota `3x/hari`) → pakai `1x` (sisa `2`) → *downgrade* ke `Free` → tunggu reset harian `00:00 WIB`; reward dengan `expired_at` yang dapat diuji pada `T_exp + 1 detik`. |
| **Test Steps** | 1. Pada akun `Premium`, cek kuota awal `3 putaran siap`, lakukan `1x` spin, dan verifikasi sisa `2` serta pencatatan lengkap reward di *ledger* akun (`nama`, `issued_at`, `expired_at`, `status = Aktif`).<br>2. Simulasikan masa aktif langganan berakhir (*downgrade* ke `Free`) dan lewati waktu reset harian server (`00:00 WIB`).<br>3. Buka kembali **Paw Spin** dan verifikasi kuota harian yang diberikan pada hari baru.<br>4. Uji reward yang melewati `expired_at + 1 detik` pada tampilan inventaris dan percobaan pemakaiannya (misal di checkout atau aktivasi fitur). |
| **Expected Result** | 1. Pasca *downgrade* ke `Free` dan melewati reset harian, kuota harian yang di-reset adalah tepat `1 putaran siap` (bukan tetap `3x` dan tidak menumpuk dari hari sebelumnya).<br>2. Reward yang telah melewati `expired_at` otomatis berstatus `Kedaluwarsa` di *ledger* akun dan ditolak jika dicoba dipakai.<br>3. Tidak ada inkonsistensi angka kuota antara badge di tab `Premium` dan modal *Paw Spin*. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Premium` (`3x/hari`) mengalami *downgrade* ke `Free` (`1x/hari`) dan memiliki reward *Paw Spin* dengan batas `expired_at`, **When** waktu server melewati reset harian (`00:00 WIB`) dan melewati `expired_at + 1 detik`, **Then** (1) kuota *Paw Spin* pada hari baru tersetel tepat menjadi `1` (tidak *carry-over* sisa hari sebelumnya dan tidak mewarisi kuota `3x` Premium), (2) status reward berubah otomatis dari `Aktif` menjadi `Kedaluwarsa` dan ditolak *server-side* (`HTTP 400`/`410`) bila dicoba digunakan, (3) badge kuota di tab `Premium` dan di dalam modal selalu identik, dan (4) jika API *ledger* gagal/*timeout* >10 detik, UI menampilkan pesan gagal muat + `Coba Lagi` tanpa menampilkan reward kedaluwarsa sebagai `Aktif` (*fail-closed*). |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-43 — Ketahanan Kegagalan/*Timeout* Muat Paket & Ketidakcocokan Harga/SKU (*Google Play Billing* vs Backend — Regresi `BUG-03`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-43` |
| **Modul / Fitur** | Premium — Subscription Steps (Package Load Timeout & Price/SKU Integrity) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §7 (hlm. 104–105); Relasi [BUG-03](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-03); Observasi Live paket `Bulanan, 3 atau 6 bulan` via Google Play |
| **Environment & Testability Tools** | `Environment & Network Tools`: `Staging` + *Charles Proxy* / *mitmproxy* (simulasi *timeout* >10 detik & *rewrite payload* harga/SKU untuk uji *mismatch* Play Billing vs backend). |
| **Preconditions** | 1. Pengguna akun `Free` berada di tab `Premium`.<br>2. Tersedia skenario simulasi jaringan (*timeout* >10 detik, HTTP `503`, Play Billing `SERVICE_DISCONNECTED`) serta skenario respons SKU/harga tidak sinkron antara backend dan Play Store. |
| **Test Data** | Skenario A: *Latency* 15 detik / HTTP `503` pada API katalog paket.<br>Skenario B: Google Play Billing mengembalikan `ITEM_UNAVAILABLE` / harga berbeda dari teks promo di kartu paket. |
| **Test Steps** | 1. Aktifkan simulasi *timeout* 15 detik / HTTP `503`, lalu tap CTA pilih paket pada bagian **Cara berlangganan**.<br>2. Amati apakah *loading* berhenti dalam ≤10 detik dengan pesan error + tombol `Coba Lagi`, lalu pulihkan jaringan dan tap `Coba Lagi`.<br>3. Pada Skenario B, simulasikan 1 SKU (`6 bulan`) gagal dimuat dari Play Billing atau memiliki selisih harga terhadap metadata backend.<br>4. Coba tap paket bermasalah tersebut untuk memastikan tidak ada *checkout* dengan harga menyesatkan atau *null price*. |
| **Expected Result** | 1. Aplikasi tidak *crash* dan tidak *infinite loading* saat paket gagal dimuat (`BUG-03` tertangani tuntas); tombol `Coba Lagi` berhasil memuat seluruh paket saat jaringan pulih.<br>2. Aplikasi selalu menampilkan harga otoritatif dari Google Play Billing; jika SKU tidak tersedia/gagal divalidasi, CTA bayar untuk SKU tersebut dinonaktifkan dengan pesan jelas. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Free` membuka alur pemilihan paket dari tab `Premium`, **When** pemuatan katalog/Play Billing mengalami *timeout* >10 detik (`HTTP 503`/`SERVICE_DISCONNECTED`) atau terjadi ketidakcocokan SKU/harga, **Then** (1) *loading state* berakhir dalam ≤10 detik dan menampilkan pesan error ramah + tombol `Coba Lagi` (bukan *blank screen* atau *spinner* tak berhenti), (2) pasca pulih jaringan dan tap `Coba Lagi`, seluruh paket (`Bulanan`, `3 bulan`, `6 bulan`) termuat lengkap dengan harga valid (tanpa `Rp0`/`null`/`NaN`), (3) SKU yang tidak tersedia di Play Billing tidak dapat dilanjutkan ke dialog bayar, dan (4) nominal yang tampil di layar pilih paket 100% cocok dengan nominal di *sheet* Google Play Billing. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-44 — Penanganan Status *Pending Payment* (*Delayed Webhook* / Hold) & Pembatalan Transaksi Tanpa Aktivasi Palsu atau Kupon Hangus

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-44` |
| **Modul / Fitur** | Premium — Subscription Steps (Pending Payment & Cancellation Rollback) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD PREMIUM §7 & §9 FAQ (*"Pembayaranku gagal atau masih tertunda. Bagaimana?"*, hlm. 104–105); Relasi `TC-PRM-10` (`Fail`) |
| **Environment & Testability Tools** | `Environment & Network Tools`: Google Play Billing *Slow Test Card (Pending)* di Staging + *Charles Proxy* / *mitmproxy* untuk simulasi *delayed webhook*. |
| **Preconditions** | 1. Pengguna akun `Free` memiliki 1 kupon diskon aktif (bila berlaku pada alur checkout) dan menggunakan akun uji *Google Play Billing Slow Test Card (Approves / Declines after a few minutes)*. |
| **Test Data** | Skenario A: *Slow Test Card, approves after a few minutes* (status awal `PENDING` → berubah `PURCHASED`).<br>Skenario B: *Slow Test Card, declines after a few minutes* / pembatalan manual sebelum bayar (status `PENDING` → `CANCELLED/DECLINED`). |
| **Test Steps** | 1. Mulai checkout paket Premium (terapkan kupon aktif bila tersedia) menggunakan kartu uji `PENDING` (Skenario A).<br>2. Saat transaksi berstatus **Tertunda / Pending**, periksa tampilan status di tab `Premium`, status akses fitur berbayar, dan apakah pengguna dicegah membeli paket yang sama dua kali secara tidak sengaja.<br>3. Tunggu hingga *settlement* selesai (`PURCHASED`) dan webhook diterima backend, lalu refresh tab `Premium`.<br>4. Ulangi dengan akun uji kedua pada Skenario B (*pending* → ditolak/dibatalkan), lalu periksa status akun, status kupon, dan kemampuan melakukan pembelian ulang. |
| **Expected Result** | 1. Selama status `PENDING`, aplikasi menampilkan banner/status *"Pembayaran sedang diproses/tertunda"* dan **tidak** mengaktifkan fitur Premium secara prematur (*fail-closed*).<br>2. Saat `PURCHASED`, Premium aktif otomatis tanpa perlu bayar ulang.<br>3. Saat `DECLINED/CANCELLED`, akun tetap `Free`, status `PENDING` dibersihkan, kupon dikembalikan menjadi `Aktif`, dan tombol beli kembali dapat digunakan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Free` melakukan checkout paket Premium dengan metode pembayaran tertunda (*pending*), **When** transaksi berada pada fase `PENDING` lalu berakhir sebagai `PURCHASED` (Skenario A) atau `DECLINED/CANCELLED` (Skenario B), **Then** (1) selama `PENDING`, fitur Premium tetap terkunci dan UI menampilkan status tertunda + panduan dari FAQ tanpa tombol bayar ganda yang memicu *double charge*, (2) pada Skenario A, status berubah otomatis menjadi `Premium Aktif` ≤30 detik setelah *settlement* diterima server, (3) pada Skenario B, akun tetap `Free`, status tertunda hilang, dan kupon yang sempat dipilih kembali berstatus `Aktif` (`100%` dapat dipakai ulang), dan (4) jika jaringan putus saat menunggu *callback*, status tetap direkonsiliasi akurat saat aplikasi dibuka kembali. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-45 — Sinkronisasi *Entitlement* Gagal/Tertunda Lintas Platform (*App ↔ Web*) & Blokir Hapus Akun Saat Langganan Aktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-45` |
| **Modul / Fitur** | Premium — Subscription Steps (Cross-Platform Entitlement Sync & Active-Sub Account Guard) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-03` — `Critical (25)` |
| **Referensi PRD / Live** | PRD §0.5, PREMIUM §7 & §9; Observasi Live `Langsung aktif — Di app dan web` & FAQ *"Apakah Premium berlaku di semua perangkatku?"*; Relasi `TC-PRM-29` (`Fail`) |
| **Environment & Testability Tools** | `Environment & Network Tools`: Akun uji lintas App (Android) & Web + *Charles Proxy* / *Android Network Link Conditioner* (tunda *entitlement sync* lalu pulihkan jaringan). |
| **Preconditions** | 1. Akun uji berstatus **Premium Aktif** login pada 2 sesi: Aplikasi Android (real device) dan Web Oyen.<br>2. Sesi Web sempat dibuka saat status masih `Free` (memiliki *cached JWT/session state* lama). |
| **Test Data** | Transisi `Free` → `Premium Aktif` pada Android sementara Web masih memegang sesi lama; percobaan aksi `Hapus Akun` ketika status langganan masih `Premium Aktif`. |
| **Test Steps** | 1. Login akun `Free` pada Web dan biarkan halaman terbuka; selesaikan aktivasi Premium pada aplikasi Android.<br>2. Pada Web, lakukan *refresh*/akses fitur Premium (juga uji kondisi sempat *offline* 10 detik lalu *online* di Android sekunder) untuk memverifikasi sinkronisasi *entitlement* lintas perangkat.<br>3. Verifikasi apakah pengguna yang sempat ter-logout atau ganti perangkat Android dapat memulihkan status Premium tanpa tagihan ulang.<br>4. Dengan akun **Premium Aktif** tersebut, navigasikan ke alur **Hapus Akun** (atau uji *endpoint* penghapusan akun pada staging) untuk memverifikasi penegakan pemblokiran hingga langganan dibatalkan. |
| **Expected Result** | 1. Sesi Web dan perangkat Android sekunder memperbarui status menjadi `Premium Aktif` tanpa memerlukan login ulang berulang atau pembayaran ganda.<br>2. Permintaan penghapusan akun saat langganan aktif **diblokir** baik di UI maupun backend dengan instruksi jelas untuk membatalkan langganan terlebih dahulu di Google Play. |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun baru saja berubah menjadi `Premium Aktif` di Android sementara sesi Web/perangkat kedua masih menyimpan state `Free`, **When** sesi Web/perangkat kedua menyegarkan halaman atau pulih dari *offline* dan pengguna mencoba menghapus akun saat langganan masih aktif, **Then** (1) seluruh perangkat dengan akun yang sama menampilkan status `Premium Aktif` dalam ≤30 detik tanpa *stale Free lock* permanen, (2) jika sinkronisasi gagal/*timeout* >10 detik, tersedia tombol `Muat Ulang / Pulihkan Pembelian` yang berhasil menyelaraskan status saat jaringan pulih, dan (3) aksi `Hapus Akun` selama langganan aktif wajib ditolak (`HTTP 409`/`400` di backend + dialog pemblokiran di UI) dengan arahan membatalkan langganan di Google Play terlebih dahulu. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-46 — Penanganan Ketidaktersediaan Data / Respons API Parsial pada Kartu & Tabel *Premium Benefits* (Anti *Placeholder* Mentah)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-46` |
| **Modul / Fitur** | Premium — Premium Benefits (Data Unavailability & Placeholder Guard) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-04` — `High (16)` |
| **Referensi PRD / Live** | PRD PREMIUM §2 (hlm. 99); Observasi Live kartu `Oyen Insight`, `Weekly Challenge`, & matriks `Gratis vs Premium`; Risiko prioritas ketidaktersediaan data/placeholder |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (*Map Local / Rewrite* respons API menjadi payload kosong/parsial/korup & *timeout* >10 detik). |
| **Preconditions** | 1. Pengguna membuka tab `Premium` pada real device Android dengan *cache* lokal dibersihkan (`fresh launch`).<br>2. Tersedia *proxy/mock interceptor* untuk mengembalikan respons kosong (`[]`), field `null`/hilang sebagian, *timeout* >10 detik, atau HTTP `500` pada endpoint konfigurasi manfaat/paket. |
| **Test Data** | Skenario A: *Offline* total saat *cold start* tab `Premium`.<br>Skenario B: Respons API parsial (`title: null`, `benefits: []`, atau *timeout* 15 detik). |
| **Test Steps** | 1. Bersihkan *cache* aplikasi, aktifkan mode *offline* (Skenario A), lalu buka tab `Premium` dan gulir seluruh bagian manfaat.<br>2. Aktifkan *interceptor* yang mengembalikan respons parsial/`null` atau *timeout* 15 detik (Skenario B), lalu muat ulang tab `Premium`.<br>3. Periksa seluruh kartu sorotan dan baris tabel `Gratis vs Premium` apakah muncul string mentah (`null`, `undefined`, `NaN`, `Lorem ipsum`, `{{placeholder}}`, atau kotak skeleton tak berhenti).<br>4. Pulihkan jaringan normal dan tekan tombol **Coba Lagi / Muat Ulang** (atau *pull-to-refresh*). |
| **Expected Result** | 1. Aplikasi tidak *crash* dan tidak menampilkan *placeholder* mentah maupun *skeleton loading* tanpa batas (>10 detik).<br>2. Sistem menampilkan *fallback* aman (konten statis tervalidasi atau pesan gagal muat + tombol `Coba Lagi`).<br>3. Setelah jaringan pulih dan di-refresh, seluruh kartu manfaat & tabel `Gratis vs Premium` tampil utuh. |
| **Acceptance Criteria (Given/When/Then)** | **Given** tab `Premium` dimuat pada kondisi *fresh launch* di real device Android, **When** endpoint data *Premium Benefits* mengembalikan *offline error*, *timeout* >10 detik, atau *payload* parsial/`null`, **Then** (1) `0` teks *placeholder* mentah (`null`, `undefined`, `NaN`, `Lorem ipsum`, template key mentah) terender di layar, (2) *skeleton/spinner* berhenti dalam ≤10 detik dan diganti *fallback* tervalidasi atau *error state* + tombol `Coba Lagi`, (3) aplikasi tetap stabil tanpa *force close*, dan (4) setelah jaringan pulih dan `Coba Lagi` ditekan, 100% kartu & tabel manfaat termuat normal dalam ≤5 detik. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-47 — Konsistensi Klaim Matriks `Gratis vs Premium` & Kebijakan *Fair Usage Policy (FUP)* AI Terhadap *Gating* Fitur Aktual

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-47` |
| **Modul / Fitur** | Premium — Premium Benefits (Claim-to-Entitlement Parity & AI FUP Accuracy) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-04` — `High (16)` |
| **Referensi PRD / Live** | PRD PREMIUM §2 (hlm. 99); Observasi Live tabel `Gratis vs Premium` (`Subject Challenge: 3 sesi/hari, 5 soal`, `PawPlay: 3 sesi/hari, maks 10 soal`, `Full Simulation: 1 percobaan SNBT`, `Oyen AI: 1 percakapan (10 balasan)`, `Campus Predictor: 1 analisis dasar`, `Leaderboard: Terkunci`) & catatan *"Fitur AI punya batas wajar pemakaian dalam waktu singkat..."* |
| **Preconditions** | 1. Tersedia 1 akun `Free` bersih dan 1 akun `Premium Aktif` pada build yang sama.<br>2. Nilai klaim pada tabel `Gratis vs Premium` di tab `Premium` telah dicatat seluruhnya. |
| **Test Data** | Sampel klaim kritis: (a) `Subject Challenge` (`3 sesi/hari, 5 soal` vs `tanpa batas, 30 soal`), (b) `PawPlay` (`3 sesi/hari, maks 10 soal` vs `tanpa batas, maks 50 soal`), (c) `Oyen AI` (`1 percakapan / 10 balasan` vs `Tanpa batas` + FUP), (d) daftar `Tetap gratis untuk semua` (mis. `Learning Path`, `Campus Strategy`, `Liga & Clan PTN`). |
| **Test Steps** | 1. Catat seluruh batas numerik dan status `Terkunci`/`termasuk` di tabel `Gratis vs Premium` pada tab `Premium`.<br>2. Gunakan akun `Free` untuk memverifikasi *gating* aktual pada sampel klaim kritis (termasuk memastikan item pada `Tetap gratis untuk semua` tidak ikut terkunci paywall).<br>3. Gunakan akun `Premium Aktif` untuk memverifikasi pembukaan akses sesuai kolom `Premium`, lalu picu ambang batas *rate-limit* / *Fair Usage Policy (FUP)* AI secara terkontrol di lingkungan staging.<br>4. Periksa apakah pesan saat FUP AI terpicu konsisten dengan catatan di halaman `Premium` (tidak salah menampilkan paywall "Upgrade ke Premium" pada akun yang sudah Premium). |
| **Expected Result** | 1. Seluruh klaim numerik dan status gratis/berbayar pada tabel `Gratis vs Premium` cocok 100% dengan *gating* aktual di aplikasi.<br>2. Item di daftar `Tetap gratis untuk semua` dapat diakses penuh oleh akun `Free`.<br>3. Saat FUP AI terpicu pada akun `Premium`, sistem menampilkan pesan *cooldown/rate-limit* wajar (bukan paywall suruh berlangganan lagi). |
| **Acceptance Criteria (Given/When/Then)** | **Given** tabel `Gratis vs Premium` dan catatan *Fair Usage Policy (FUP)* AI tampil di tab `Premium`, **When** QA membandingkan seluruh klaim tabel terhadap *gating* aktual akun `Free` & `Premium` serta memicu ambang FUP AI di staging, **Then** (1) `100%` batas kuota dan status fitur pada sampel uji cocok persis antara teks tabel dan penegakan aktual (termasuk `0` fitur dalam `Tetap gratis untuk semua` yang salah terkunci bagi akun `Free`), (2) akun `Premium` yang mencapai FUP AI menerima pesan batas wajar sementara (`HTTP 429` dengan durasi tunggu jelas) dan **bukan** modal upgrade paywall, dan (3) kegagalan jaringan saat cek *entitlement* ditangani aman tanpa mengubah teks klaim tabel menjadi salah. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-48 — *Fallback* Floating AI Support (`Navi` / `Tanya Oyen`) Saat *Timeout* >10 Detik, Layanan AI *Down*, atau Kuota Tutor Habis

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-48` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi` / `Tanya Oyen`) — Fallback Resilience |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-05` — `High (16)` |
| **Referensi PRD / Live** | PRD PREMIUM §8 (hlm. 105); Observasi Live `Tanya Oyen` → `Navi siap bantu` (`Chat di app` & `Lihat FAQ`); Risiko prioritas *fallback* AI Support |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (simulasi *timeout* >10 detik atau HTTP `503` pada endpoint layanan AI `Navi`). |
| **Preconditions** | 1. Pengguna berada di tab `Premium`.<br>2. Tersedia 3 kondisi uji: (A) *timeout* API AI >10 detik / HTTP `503` saat *chat*, (B) perangkat *offline* saat mengirim pesan, dan (C) akun `Free` dengan kuota balasan Tutor Oyen sudah `0` (habis 10/10 balasan). |
| **Test Data** | Pertanyaan uji: *"Kenapa pembayaran Google Play saya gagal?"* pada kondisi A (*timeout* 15 detik / HTTP `503`), B (*offline*), dan C (`tutor_quota = 0`). |
| **Test Steps** | 1. Tap tombol mengambang **Tanya Oyen** → pilih **Chat di app**.<br>2. Pada Kondisi A (*timeout* 15 detik / HTTP `503`) dan Kondisi B (*offline*), kirim pertanyaan uji dan amati respons UI dalam 10 detik.<br>3. Pada Kondisi C (akun `Free` dengan `tutor_quota = 0`), buka **Tanya Oyen** → periksa apakah opsi `Chat di app` memberi tahu kuota habis atau mengarahkan ke *fallback* `Lihat FAQ`.<br>4. Verifikasi apakah pengguna dapat langsung beralih ke **Lihat FAQ** atau menekan **Kirim Ulang / Coba Lagi** tanpa *freeze* dan tanpa kehilangan teks pesan yang sudah diketik. |
| **Expected Result** | 1. Pada *timeout* >10 detik, HTTP `503`, atau *offline*, *typing indicator* berhenti otomatis dengan pesan error ramah, tombol `Kirim Ulang / Coba Lagi`, dan opsi *fallback* langsung menuju `FAQ` (atau saluran bantuan resmi).<br>2. Saat `tutor_quota = 0`, pengguna tidak terjebak di *dead-end* error; tersedia jalur *fallback* `Lihat FAQ` yang langsung bisa digunakan tanpa membutuhkan kuota AI.<br>3. Teks pertanyaan pengguna tetap tersimpan/tidak hilang dan kegagalan kirim tidak mengurangi kuota balasan. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna membuka `Tanya Oyen → Navi siap bantu → Chat di app` dari tab `Premium`, **When** layanan AI mengalami *timeout* >10 detik, HTTP `503`, *offline*, atau akun `Free` memiliki `tutor_quota = 0`, **Then** (1) indikator proses berhenti dalam ≤10 detik dengan pesan *fallback* jelas (bukan *infinite typing* atau crash), (2) pesan gagal kirim **tidak** memotong kuota balasan Tutor (`delta_quota = 0`), (3) tombol `Coba Lagi` dan jalur *fallback* `Lihat FAQ` tersedia dan berfungsi mengarahkan ke jawaban mandiri di tab `Premium`, dan (4) saat jaringan pulih, `Coba Lagi` berhasil mengirim pesan tanpa duplikasi gelembung chat. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-49 — Risiko Pemotongan Kuota *Tutor Oyen* Gratis via `Chat di app`, Konsistensi Label `Tanya Oyen`/`Navi`, & *Back Stack* (`BUG-24`)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-49` |
| **Modul / Fitur** | Premium — Floating AI Support (`Navi` / `Tanya Oyen`) — Quota Fairness & Navigation Guard |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-05` — `High (16)` |
| **Referensi PRD / Live** | PRD §3.1, PREMIUM §8 (hlm. 105); Temuan Live `mobile-mcp`: tombol `Tanya Oyen` vs judul sheet `Navi siap bantu`, label `Chat di app — "Memakai jatah balasan Tutor-mu."`; Relasi [BUG-24](https://github.com/malyasalsabila12-blip/oyenPTN/blob/main/BUG_REPORT_OYEN_TEMBUS_PTN.md#bug-24) |
| **Preconditions** | 1. Pengguna login dengan akun `Free` yang memiliki kuota awal `10` balasan Tutor Oyen (`tutor_quota = 10`) dan berada pada tab `Premium`. |
| **Test Data** | Aksi tutup *bottom sheet* via: (1) tap area backdrop `Tutup`, (2) tekan tombol hardware `Back` Android; dilanjutkan tap `Chat di app` dan batal sebelum mengirim pesan vs mengirim `1` pertanyaan bantuan langganan. |
| **Test Steps** | 1. Dari tab `Premium`, tap **Tanya Oyen** → catat konsistensi nama (`Tanya Oyen` pada tombol vs `Navi siap bantu` pada *bottom sheet*) dan peringatan *"Memakai jatah balasan Tutor-mu."*.<br>2. Tutup *bottom sheet* dengan men-tap backdrop `Tutup`, lalu buka lagi dan tutup menggunakan tombol hardware **`Back`** Android; pastikan layar tetap berada di tab `Premium` (tidak melompat ke `Beranda`).<br>3. Buka **Tanya Oyen** → tap **Chat di app**, lalu segera tekan kembali **tanpa** mengirim pesan apa pun; periksa apakah `tutor_quota` tetap utuh (`10`).<br>4. Kirim `1` pertanyaan bantuan Premium dan periksa perubahan `tutor_quota` serta apakah peringatan pemakaian kuota konsisten dengan pengurangan aktual (dan catat risiko UX jika bantuan *sales/billing* memotong kuota belajar Free). |
| **Expected Result** | 1. Menutup *bottom sheet* `Navi siap bantu` via backdrop maupun hardware `Back` selalu mempertahankan posisi pengguna di tab `Premium` (bukan melompat ke `Beranda` / regresi `BUG-24`).<br>2. Sekadar membuka dan menutup `Chat di app` tanpa mengirim pesan **tidak** memotong kuota balasan Tutor.<br>3. Jika produk memang membebankan kuota Tutor pada `Chat di app`, pengurangan harus tepat `1` per balasan sukses (bukan >1) dan peringatan tertulis wajib selalu terlihat jelas sebelum pengguna masuk chat (ideal: dukungan pra-berlangganan dipisahkan dari kuota belajar). |
| **Acceptance Criteria (Given/When/Then)** | **Given** akun `Free` berada di tab `Premium` dengan `tutor_quota = 10`, **When** pengguna menutup *bottom sheet* `Navi siap bantu` dengan backdrop atau hardware `Back`, lalu membuka `Chat di app` tanpa mengirim pesan, dan kemudian mengirim 1 pertanyaan valid, **Then** (1) menutup sheet via backdrop maupun hardware `Back` 100% mempertahankan tab aktif di `Premium` (`0` lompatan ke `Beranda`), (2) membuka lalu keluar dari `Chat di app` tanpa mengirim pesan menjaga `tutor_quota` tetap `10`, (3) mengirim 1 pesan valid mengurangi kuota maksimal `1` (sesuai pemberitahuan eksplisit di sheet) dan `0` jika pesan gagal/*timeout* >10 detik, serta (4) inkonsistensi label `Tanya Oyen` vs `Navi` tercatat jelas untuk keselarasan *branding* PRD. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-50 — Penegakan *Explicit Opt-In Consent*, Pencabutan Izin Publikasi (*Takedown*), & Pencegahan Kebocoran PII pada *Testimoni*

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-50` |
| **Modul / Fitur** | Premium — Testimoni (Publication Consent Compliance, Withdrawal & PII Guard) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-06` — `Critical (20)` |
| **Referensi PRD / Live** | PRD PREMIUM §6 Testimoni v2 — *"Perlu persetujuan publikasi"* (hlm. 104); Risiko prioritas persetujuan publikasi *Testimoni* |
| **Preconditions** | 1. Alur submisi & publikasi **Testimoni** aktif pada build target/staging.<br>2. Tersedia akun uji untuk submisi testimoni dan akses verifikasi API/moderasi publikasi. |
| **Test Data** | Skenario A: Formulir lengkap tetapi kotak *opt-in consent* **tidak dicentang** (`consent_given = false`).<br>Skenario B: Bypass API `POST /testimonials` dengan `consent_given = false` atau field consent dihapus.<br>Skenario C: Testimoni yang sempat disetujui lalu pengguna mengajukan pencabutan persetujuan publikasi (*withdraw consent*) serta pemeriksaan payload publik untuk PII (`email`, `phone`, `student_id`). |
| **Test Steps** | 1. Isi formulir testimoni lengkap (cerita + foto almamater) **tanpa** mencentang kotak persetujuan publikasi, lalu coba tekan **Kirim Testimoni**.<br>2. Kirim request langsung ke API submisi testimoni dengan `consent_given = false` (atau tanpa field `consent`) untuk menguji penegakan *server-side*.<br>3. Pada testimoni yang sudah disetujui dan tayang di tab `Premium`, periksa respons API publik untuk memastikan tidak ada PII sensitif (`email`, nomor telepon, ID akun internal, alamat) yang ikut terekspos.<br>4. Ajukan pencabutan persetujuan publikasi (*withdraw consent / takedown*) dan verifikasi bahwa testimoni serta foto almamater terhapus/tersembunyi dari tab `Premium` dan endpoint publik. |
| **Expected Result** | 1. Tanpa *opt-in consent* eksplisit, submisi diblokir baik di UI (tombol nonaktif/validasi jelas) maupun di backend (`HTTP 422/400`).<br>2. Payload publik testimoni hanya memuat data yang disetujui (nama tampilan/inisial, PTN/prodi, kutipan, foto publik) tanpa PII sensitif.<br>3. Pencabutan persetujuan menurunkan testimoni dari tampilan publik dan menghapus referensi tampilnya secara konsisten. |
| **Acceptance Criteria (Given/When/Then)** | **Given** fitur submisi dan publikasi `Testimoni` aktif, **When** pengguna mencoba mengirim testimoni tanpa mencentang persetujuan publikasi (UI & API), memeriksa *payload* publik testimoni tayang, dan mencabut persetujuan publikasi, **Then** (1) submisi tanpa `consent_given = true` ditolak 100% di UI dan backend (`HTTP 400`/`422`) dengan `0` record terpublikasi, (2) *payload* publik tab `Premium` mengandung `0` atribut PII sensitif (`email`, `phone`, `nik`, `address`), (3) pencabutan persetujuan menonaktifkan penayangan testimoni & foto di tab `Premium` dalam SLA ≤24 jam (instan pada staging setelah aksi disetujui), dan (4) jika terjadi error jaringan/*timeout* >10 detik saat pencabutan izin, status tidak dilaporkan sukses palsu dan tombol `Coba Lagi` ditampilkan. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-51 — *Fallback* Tampilan *Testimoni* Saat Seksi Kosong / Belum Tersedia / Gagal Muat Foto Almamater (Anti *Broken Placeholder*)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-51` |
| **Modul / Fitur** | Premium — Testimoni (Empty State, Media Failure & Layout Resilience) |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-06` — `High (16)` |
| **Referensi PRD / Live** | PRD PREMIUM §6 (hlm. 104); Temuan Live `mobile-mcp`: seksi `Testimoni` belum tampil pada build live tab `Premium` |
| **Environment & Testability Tools** | `Network Tools`: *Charles Proxy* / *mitmproxy* (mock array testimoni kosong `[]` & blokir/HTTP `404` URL CDN foto almamater). |
| **Preconditions** | 1. Pengguna membuka tab `Premium` pada real device Android.<br>2. Tersedia simulasi kondisi: (A) daftar testimoni kosong (`[]`) / belum ada yang lulus moderasi, (B) URL foto almamater/avatar mengembalikan `HTTP 404` atau *timeout* >10 detik pada jaringan lambat (3G), dan (C) teks kutipan sangat panjang (`500` karakter) atau mengandung karakter khusus/emoji. |
| **Test Data** | Payload testimoni kosong (`[]`), gambar rusak (`404`/`timeout 15 dtk`), dan kutipan panjang `500` karakter. |
| **Test Steps** | 1. Muat tab `Premium` ketika API testimoni mengembalikan array kosong (`[]`) atau *feature flag* dimatikan (Kondisi A).<br>2. Muat tab `Premium` ketika item testimoni tersedia namun CDN foto almamater diblokir/lambat >10 detik (Kondisi B).<br>3. Muat kartu testimoni dengan kutipan `500` karakter + emoji (Kondisi C) dan geser carousel secara horizontal.<br>4. Verifikasi bahwa kegagalan pada seksi Testimoni tidak ikut memblokir tampilan *Premium Benefits*, *Cara berlangganan*, maupun *FAQ*. |
| **Expected Result** | 1. Pada Kondisi A, seksi Testimoni disembunyikan secara bersih atau menampilkan state informatif tanpa kotak kosong rusak/*placeholder* mentah.<br>2. Pada Kondisi B, foto yang gagal dimuat otomatis digantikan avatar inisial/ikon *fallback* rapi tanpa ikon *broken image* atau crash.<br>3. Pada Kondisi C, teks panjang dipotong rapi (*ellipsis* / tinggi kartu konsisten) dan tidak merusak tata letak halaman `Premium`. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna membuka tab `Premium` pada real device Android, **When** data `Testimoni` kosong (`[]`), mengalami *timeout* >10 detik, memiliki foto rusak (`HTTP 404`), atau teks kutipan ekstrem (`500` karakter), **Then** (1) halaman `Premium` tetap merender 100% komponen inti lain (*Premium Benefits*, *Cara berlangganan*, *FAQ*, `Tanya Oyen`) tanpa *crash* atau *block*, (2) foto yang gagal dimuat menampilkan avatar *fallback* valid dalam ≤10 detik tanpa *broken image* atau *placeholder* `null`/`Lorem ipsum`, (3) teks panjang tidak meluap keluar batas kartu, dan (4) bila data kosong, seksi disembunyikan bersih tanpa ruang kosong berlebih. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

### TC-PRM-52 — Ketahanan *FAQ* Saat *Offline*/*Timeout*, Kategori Filter Kosong, & Akurasi Jawaban Kebijakan Kritis (*Refund*, Pembatalan, Lintas Perangkat)

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-PRM-52` |
| **Modul / Fitur** | Premium — FAQ (`Pertanyaan umum`) — Offline Resilience & Policy Accuracy |
| **Pendekatan / Risk** | `Risk-Based Testing (RBT)` \| `RISK-PR-07` — `Medium (12)` |
| **Referensi PRD / Live** | PRD PREMIUM §9 (hlm. 105); Observasi Live `Pertanyaan umum` (`Apakah Premium berlaku di semua perangkatku?`, `Bagaimana dengan data belajarku saat aku keluar dari akun?`, `Bayarnya lewat apa?`, `Pembayaranku gagal atau masih tertunda. Bagaimana?`, + `Lihat 13 pertanyaan lainnya`) |
| **Environment & Testability Tools** | `Network & Staging Tools`: `Staging` (kosongkan 1 kategori FAQ) + *Charles Proxy* / *Android Network Link Conditioner* (simulasi *offline cold start* & *timeout* >10 detik). |
| **Preconditions** | 1. Pengguna membuka tab `Premium` bagian **Pertanyaan umum**.<br>2. Tersedia skenario jaringan *offline*/*timeout* >10 detik, skenario 1 kategori FAQ dikosongkan (`[]`) di staging, serta daftar kebijakan produk aktif (Google Play Billing, *refund*, pembatalan *auto-renewal*, lintas perangkat App & Web, & syarat hapus akun). |
| **Test Data** | Kondisi A: *Offline* saat *cold start* (tanpa *cache*) vs *offline* setelah *cache* terbentuk.<br>Kondisi B: Kategori chip (misal `Tryout` atau `Reward`) dengan `0` item di staging.<br>Kondisi C: Audit konten jawaban 4 pertanyaan kritis (*lintas perangkat*, *keluar akun*, *pembayaran tertunda*, *pembatalan & refund*). |
| **Test Steps** | 1. Uji Kondisi A: buka `Pertanyaan umum` saat *offline* (setelah *clear cache* dan setelah pernah dimuat sebelumnya) serta saat API FAQ mengalami *timeout* 15 detik.<br>2. Uji Kondisi B: pilih chip kategori yang tidak memiliki pertanyaan (`0` item) lalu kembali ke chip `Semua`.<br>3. Uji Kondisi C: perluas `Lihat 13 pertanyaan lainnya`, buka akordeon pertanyaan seputar *lintas perangkat*, *pembayaran tertunda*, *pembatalan langganan*, dan *refund*, lalu bandingkan kecocokannya dengan perilaku aktual aplikasi & kebijakan Google Play.<br>4. Pulihkan jaringan dan tekan `Coba Lagi` pada Kondisi A untuk memastikan daftar FAQ kembali lengkap. |
| **Expected Result** | 1. Saat *offline* dengan *cache*, FAQ tetap dapat dibaca; saat *offline* tanpa *cache* atau *timeout* >10 detik, tampil pesan gagal muat ramah + tombol `Coba Lagi` tanpa *crash* atau *infinite loader*.<br>2. Kategori dengan `0` item menampilkan *empty state* jelas (*"Belum ada pertanyaan untuk kategori ini"*) dan tidak mengunci perpindahan ke chip lain.<br>3. Seluruh jawaban kebijakan kritis akurat, selaras dengan mekanisme Google Play Billing & akses App/Web, dan bebas dari kontradiksi maupun tautan mati. |
| **Acceptance Criteria (Given/When/Then)** | **Given** pengguna mengakses bagian `Pertanyaan umum` pada tab `Premium`, **When** terjadi kondisi *offline*/*timeout* >10 detik, kategori filter kosong (`0` item), serta pemeriksaan jawaban kebijakan kritis (*pembatalan*, *refund*, *pembayaran tertunda*, *lintas perangkat*), **Then** (1) pada *offline/timeout* >10 detik, UI berhenti memuat dalam ≤10 detik dan menampilkan *cache* valid atau pesan error + tombol `Coba Lagi` (pulih 100% saat jaringan kembali), (2) kategori kosong menampilkan *empty state* informatif dan tetap memungkinkan pindah ke chip `Semua`, dan (3) `100%` jawaban kebijakan kritis akurat sesuai mekanisme Google Play & arsitektur App/Web tanpa tautan rusak atau kontradiksi dengan layar *Cara berlangganan*. |
| **Actual Result** | `-` |
| **Status** | `Not Executed` |

---

## Bagian 4 — Modul Homepage & Learning Path

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN (`ai.oyentembusptn.app`) |
| **Modul Pengujian** | Homepage & Learning Path (`TC-001 s.d. TC-052`) |
| **Cakupan Sub-Fitur** | Header & Gamifikasi (Profil, Streak, Petir, XP, Peti Misi, Notifikasi), Pencarian Materi & Topik, Target PTN & Jadwal UTBK/Google Calendar, Daily Rewards, Prediksi Skor, Learning Path & Pemutar Video Interaktif, serta Tutor Oyen AI |
| **Pendekatan Pengujian** | Manual Black Box Testing (Functional, UI, Navigation & Exploratory) |
| **Total Test Case** | **52 Test Case** (`6 Exploratory` \| `45 Positive` \| `1 Positive / Negative`) — Prioritas: `47 Medium` \| `4 High` \| `1 Low` |
| **Progres Eksekusi** | **48 Pass** \| **1 Fail** \| **3 In Progress** |
| **Status Dokumen** | Consolidated Single-File Documentation |

---

## 4.1 Ringkasan Daftar Test Case (Test Suite Matrix)

| TC ID | Sub-Modul | Fitur | Skenario Pengujian | Tipe | Prioritas | Status | Last Executed | Tester | Defect Ref |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-001` | Homepage | Profile Icon | Mengamati respons aplikasi ketika ikon profil pada bagian kiri atas Homepage diklik. | Exploratory | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-002` | Homepage | Streak Icon Navigation | Mengamati respons aplikasi ketika ikon streak berbentuk api pada Homepage diklik. | Exploratory | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-003` | Homepage | Lightning Icon | Mengamati respons aplikasi ketika ikon petir yang berada di sebelah angka pada Homepage diklik. | Exploratory | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-004` | Homepage | Streak Status Indicator | Memastikan perubahan tampilan ikon streak dan jumlah streak setelah pengguna menyelesaikan misi harian. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-005` | Homepage | XP Indicator Update | Mengamati perubahan jumlah XP setelah pengguna melakukan aktivitas belajar. | Exploratory | Medium | `In Progress` | `2026-12-28` | QA Manual | - |
| `TC-006` | Homepage | Mission Chest Popup | Mengamati tampilan informasi peti misi serta respons tombol yang tersedia ketika ikon peti misi pada Homepage diklik. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-007` | Homepage | Notification Page | Mengamati navigasi, informasi, dan pengaturan notifikasi yang tersedia pada halaman Notification. | Exploratory | Medium | `In Progress` | `2026-12-28` | QA Manual | - |
| `TC-008` | Homepage | Search Icon Navigation & Search Input | Mengamati navigasi ikon pencarian dan interaksi kolom pencarian pada halaman Exercise. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-009` | Homepage & Exercise | Search Results | Memastikan fitur pencarian menampilkan hasil yang sesuai dengan kata kunci yang dimasukkan pengguna. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-010` | Homepage | Search Category Filter | Mengamati perubahan daftar referensi pada halaman pencarian ketika pengguna memilih kategori Semua, Paket Soal, dan Topik. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-011` | Homepage | Topic Navigation | Memastikan referensi topik yang ditampilkan pada kategori Topik dapat diklik dan mengarahkan pengguna ke halaman sesuai judul topik yang dipilih. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-012` | Homepage | University Profile & UTBK Schedule Popup | Memastikan informasi jurusan dan universitas ditampilkan pada Homepage serta pop-up jadwal UTBK-SNBT dapat dibuka dan ditutup. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-013` | Homepage | View Study Schedule Navigation | Memastikan tombol Lihat jadwal belajar pada pop-up UTBK-SNBT mengarahkan pengguna ke halaman Jadwal. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-014` | Homepage | Change UTBK Date | Memastikan pengguna dapat mengubah tanggal UTBK-SNBT melalui pilihan tanggal yang tersedia dan melihat perubahan informasi tanggal pada pop-up. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-015` | Homepage | Add Exam Date to Calendar | Memastikan fitur Tambah hari ujian ke kalender dapat membuka Google Calendar dan menambahkan jadwal hari ujian ke kalender pengguna. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-016` | Homepage | Add Study Schedule to Calendar | Memastikan fitur Tambah jadwal belajar dapat membuka Google Calendar dan menambahkan jadwal belajar berulang ke kalender pengguna. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-017` | Homepage | UTBK Countdown Icon Navigation | Memastikan ikon kalender dan informasi hitung mundur UTBK pada Homepage dapat diklik dan mengarahkan pengguna ke pop-up Menuju UTBK-SNBT. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-018` | Homepage | Daily Rewards Popup | Mengamati tampilan pop-up Hadiah Harian dan informasi hadiah yang tersedia selama tujuh hari. | Exploratory | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-019` | Homepage | Daily Reward Progress | Mengamati persyaratan dan perubahan progres pengguna untuk memperoleh hadiah harian. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-020` | Homepage | Daily Reward Start Learning Navigation | Memastikan tombol Mulai Belajar pada pop-up Hadiah Harian mengarahkan pengguna ke halaman video pembelajaran berdasarkan misi pertama pada hari tersebut. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-021` | Homepage | Daily Reward Claim Availability | Mengamati perubahan indikator hadiah dan tampilan pop-up ketika persyaratan hadiah harian telah diselesaikan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-022` | Homepage | Locked Score Prediction Popup | Mengamati informasi persyaratan untuk membuka fitur Prediksi Skor pada Homepage. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-023` | Homepage | Score Prediction Practice Navigation | Memastikan tombol Latih pada daftar subtes Prediksi Skor mengarahkan pengguna ke halaman latihan sesuai subtes yang dipilih. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-024` | Homepage | Completed Challenge Detail Popup | Mengamati informasi detail Challenge ketika pengguna memilih misi yang telah diselesaikan pada jalur belajar Homepage. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-025` | Homepage | Learning Video Detail Popup | Mengamati informasi detail video pembelajaran ketika pengguna memilih video pada jalur belajar Homepage. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-026` | Homepage | Learning Video Player Navigation | Memastikan tombol Tonton video membuka halaman pemutar video pembelajaran dan menampilkan kontrol pemutaran yang tersedia. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-027` | Homepage | Oyen Skill Scan Navigation | Mengamati navigasi dari informasi Oyen Skill Scan pada Homepage menuju halaman pengenalan Skill Scan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-028` | Homepage | Locked Mission Chest Popup | Mengamati informasi peti misi ketika pengguna memilih peti yang masih terkunci pada jalur belajar Homepage. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-029` | Homepage | Prediksi Skor | Memastikan prediksi skor ditampilkan setelah seluruh subtest memenuhi minimal 3 soal yang dijawab. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-030` | Homepage | Navigasi Kolom Prediksi Skor | Memastikan kolom Prediksi Skor dapat diklik dan mengarahkan user ke halaman Performa Saya. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-031` | Homepage / Learning Path | Replay Completed Mission | Memastikan misi yang sudah diselesaikan pada hari sebelumnya dapat dibuka dan dikerjakan kembali. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-032` | Homepage / Learning Path | Mission Detail Popup | Memastikan popup misi yang belum dikerjakan menampilkan pilihan tindakan yang tersedia. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-033` | Homepage / Learning Path | Watch Learning Video Navigation | Memastikan pilihan Tonton Video mengarahkan user ke halaman pembelajaran video. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-034` | Learning Path | Video Player Controls | Memastikan tombol kontrol video dapat digunakan untuk menjalankan dan menghentikan sementara video. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-035` | Learning Path | Video Playback Mode — Otomatis | Memastikan video dapat berjalan secara otomatis dari awal hingga akhir ketika mode Otomatis dipilih. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-036` | Learning Path | Video Playback Mode — Ketuk per Langkah | Memastikan video berhenti pada setiap langkah dan hanya melanjutkan setelah user memberikan tindakan. | Positive / Negative | High | `Fail` | `2026-12-28` | QA Manual | `DEF-HP-01` |
| `TC-037` | Learning Path | Video Playback Mode — Coba Sendiri | Memastikan user dapat menjawab sendiri pada bagian video yang menyediakan pilihan jawaban. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-038` | Learning Path | Text / Translation Toggle | Memastikan pengaturan Teks Nyala dapat menampilkan dan menyembunyikan terjemahan atau teks pendamping video. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-039` | Learning Path | Oyen Voice Toggle | Memastikan pengaturan Suara Oyen dapat mengaktifkan dan menonaktifkan suara narasi pada video. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-040` | Learning Path | Transkrip & Adegan | Memastikan pilihan judul adegan pada bagian Transkrip & Adegan dapat mengarahkan pemutaran video ke bagian waktu yang sesuai. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-041` | Learning Path | Replay Video | Memastikan video dapat diputar ulang setelah selesai ditonton. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-042` | Learning Path | Continue to Exercise | Memastikan tombol Lanjut ke Latihan mengarahkan user ke halaman latihan soal yang relevan dengan video pembelajaran. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-043` | Learning Path | Exercise Result | Memastikan sistem menampilkan hasil setelah user menyelesaikan latihan soal dari video pembelajaran. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-044` | Learning Path | Review Topic Drill Navigation | Memastikan user dapat membuka latihan ulang berdasarkan topik yang perlu dipelajari kembali. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-045` | Learning Path | Exercise Result Action | Memastikan halaman hasil latihan menyediakan pilihan untuk melanjutkan atau mengulangi latihan. | Positive | Medium | `In Progress` | `2026-12-28` | QA Manual | - |
| `TC-046` | Homepage / Learning Path | Locked Mission Popup | Memastikan sistem menampilkan popup ketika user memilih misi yang belum terbuka karena misi sebelumnya belum diselesaikan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-047` | Homepage / Learning Path | Locked Mission – Lanjut Navigation | Memastikan tombol Lanjut pada popup misi terkunci mengarahkan user ke misi sebelumnya yang harus diselesaikan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-048` | Homepage / Learning Path | Locked Mission – Tutup Popup | Memastikan tombol Tutup dapat menutup popup misi terkunci. | Positive | Low | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-049` | Homepage | Floating Button – Lanjut Belajar | Memastikan tombol Lanjut Belajar muncul saat user melakukan scroll ke bawah dan dapat mengarahkan tampilan kembali ke bagian Learning Path misi hari ini. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-050` | Homepage | Tanya Oyen Navigation | Memastikan tombol Tanya Oyen mengarahkan user ke halaman Tutor Oyen AI. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-051` | Tutor Oyen AI | AI Permission Popup | Memastikan tombol Atur Izin AI menampilkan popup penjelasan mengenai penggunaan data oleh fitur AI. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-052` | Tutor Oyen AI | AI Permission Action | Memastikan sistem memberikan respons sesuai pilihan user pada popup izin AI. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-151` | Learning Path | Recommended Topic – Drill Navigation | Memastikan sistem menampilkan rekomendasi topik yang perlu dipelajari kembali ketika user melakukan kesalahan pada latihan soal, serta dapat membuka latihan berdasarkan topik tersebut. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-152` | Homepage | Tanya Oyen – AI Permission Request | Memastikan sistem menampilkan pengaturan izin AI ketika user belum memberikan izin untuk menggunakan AI Oyen. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |

---

## 4.2 Detail Test Case — Homepage & Learning Path

---

### TC-001 — Profile Icon

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-001` |
| **Modul / Fitur** | Homepage — Profile Icon |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati respons aplikasi ketika ikon profil pada bagian kiri atas Homepage diklik. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - Akun Free<br>- Akun Premium |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Klik ikon profil berbentuk lingkaran di bagian kiri atas.<br>4. Amati respons atau perubahan halaman setelah ikon diklik.<br>5. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Aplikasi memberikan respons ketika ikon profil diklik. |
| **Actual Result** | Setelah ikon profil diklik, aplikasi mengarahkan pengguna ke halaman Lainnya. |
| **Evidence** | - Free: [TC-001-Icon Profile(Free)](./evidence/TC-001-Icon%20Profile%28Free%29.mp4)<br>- Premium: [TC-001-Icon profile(premium)](./evidence/TC-001-Icon%20profile%28premium%29.mp4) |
| **Notes** | Pengujian bertujuan mengamati respons dan navigasi yang terjadi ketika ikon profil diklik pada kedua jenis akun. |
| **Status** | `Pass` |

---

### TC-002 — Streak Icon Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-002` |
| **Modul / Fitur** | Homepage — Streak Icon Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati respons aplikasi ketika ikon streak berbentuk api pada Homepage diklik. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - Akun Free<br>- Akun Premium |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Temukan ikon api yang berada di sebelah ikon profil.<br>4. Amati warna ikon dan angka streak yang ditampilkan.<br>5. Klik ikon api.<br>6. Amati respons aplikasi dan halaman yang ditampilkan.<br>7. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Aplikasi memberikan respons ketika ikon streak diklik. |
| **Actual Result** | Setelah ikon api diklik, aplikasi mengarahkan pengguna ke halaman Jadwal. |
| **Evidence** | - [TC-002-Icon streak](./evidence/TC-002-Icon%20streak.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium untuk mengamati fungsi navigasi ikon streak serta informasi streak yang ditampilkan. |
| **Status** | `Pass` |

---

### TC-003 — Lightning Icon

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-003` |
| **Modul / Fitur** | Homepage — Lightning Icon |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati respons aplikasi ketika ikon petir yang berada di sebelah angka pada Homepage diklik. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - Akun Free<br>- Akun Premium |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Temukan ikon petir yang memiliki angka di sebelahnya.<br>4. Klik ikon petir tersebut.<br>5. Amati respons dan halaman yang ditampilkan.<br>6. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Aplikasi memberikan respons terhadap interaksi pengguna pada ikon petir. |
| **Actual Result** | Setelah ikon petir diklik, aplikasi mengarahkan pengguna ke halaman Performa Saya. |
| **Evidence** | [TC-003-Icon petir](./evidence/TC-003-Icon%20petir.mp4) |
| **Notes** | Perilaku navigasi ikon petir diamati pada akun Free dan Premium. |
| **Status** | `Pass` |

---

### TC-004 — Streak Status Indicator

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-004` |
| **Modul / Fitur** | Homepage — Streak Status Indicator |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan perubahan tampilan ikon streak dan jumlah streak setelah pengguna menyelesaikan misi harian. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna belum menyelesaikan misi harian. |
| **Test Data** | - Akun Free<br>- Akun Premium<br>- Aktivitas penyelesaian misi harian. |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Amati tampilan ikon streak sebelum menyelesaikan misi harian.<br>4. Selesaikan misi harian yang tersedia.<br>5. Kembali ke Homepage.<br>6. Amati perubahan warna ikon streak dan angka yang ditampilkan.<br>7. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | 1. Sebelum misi harian diselesaikan, ikon streak ditampilkan berwarna abu-abu tanpa angka.<br>2. Setelah misi harian diselesaikan, ikon streak berubah menjadi oranye dan menampilkan jumlah streak sesuai aktivitas pengguna. |
| **Actual Result** | Sebelum misi harian diselesaikan, ikon api berwarna abu-abu dan tidak menampilkan angka. Setelah misi harian diselesaikan, ikon api berubah menjadi oranye dan menampilkan angka 1. |
| **Evidence** | - [TC-004-Icon streak mati](./evidence/TC-004-Icon%20streak%20mati.jpg)<br>- [TC-004-Icon streak nyala](./evidence/TC-004-Icon%20streak%20nyala.jpg) |
| **Notes** | Pengujian mengamati perubahan indikator streak sebelum dan setelah penyelesaian misi harian. |
| **Status** | `Pass` |

---

### TC-005 — XP Indicator Update

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-005` |
| **Modul / Fitur** | Homepage — XP Indicator Update |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati perubahan jumlah XP setelah pengguna melakukan aktivitas belajar. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - XP awal: 37<br>- Jumlah soal: 6 soal<br>- Jawaban benar: 3 soal<br>- Jawaban salah: 3 soal |
| **Test Steps** | 1. Catat jumlah XP pada Homepage sebelum mengerjakan soal.<br>2. Kerjakan 6 soal latihan.<br>3. Amati keterangan XP yang muncul setiap kali menjawab soal.<br>4. Catat jumlah XP setelah seluruh soal selesai dikerjakan.<br>5. Bandingkan jumlah XP sebelum dan sesudah mengerjakan soal. |
| **Expected Result** | Aplikasi memperbarui jumlah XP setelah pengguna melakukan aktivitas yang menghasilkan XP. |
| **Actual Result** | Jumlah XP pada indikator petir meningkat setelah pengguna mengerjakan 6 soal, dengan 3 jawaban benar dan 3 jawaban salah. Keterangan XP yang muncul setelah menjawab soal menunjukkan penambahan XP, tetapi jumlahnya dapat bervariasi. |
| **Evidence** | - [TC-005-Jumlah xp bertambah](./evidence/TC-005-Jumlah%20xp%20bertambah.mp4) |
| **Notes** | Mekanisme dan besaran XP untuk setiap aktivitas belum dapat dipastikan. Diperlukan pengamatan lebih lanjut untuk mengetahui faktor yang memengaruhi perolehan XP. |
| **Status** | `In Progress` |

---

### TC-006 — Mission Chest Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-006` |
| **Modul / Fitur** | Homepage — Mission Chest Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati tampilan informasi peti misi serta respons tombol yang tersedia ketika ikon peti misi pada Homepage diklik. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Masih terdapat misi harian yang belum diselesaikan. |
| **Test Data** | - Akun Free<br>- Akun Premium<br>- Ikon peti misi pada Homepage.<br>- Tombol "Lanjut Misi" dan "Nanti Dulu". |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Klik ikon peti misi yang berada di sebelah ikon petir.<br>4. Amati informasi yang ditampilkan pada pop-up.<br>5. Klik tombol Lanjut Misi.<br>6. Amati halaman yang ditampilkan aplikasi.<br>7. Kembali ke Homepage dan buka kembali pop-up peti misi.<br>8. Klik tombol Nanti Dulu.<br>9. Amati halaman yang ditampilkan setelah pop-up ditutup.<br>10. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | 1. Aplikasi menampilkan pop-up informasi peti misi.<br>2. Informasi mencakup status peti, jumlah misi yang harus diselesaikan, dan hadiah yang akan diperoleh.<br>3. Tombol Lanjut Misi mengarahkan pengguna ke misi pertama atau misi berikutnya yang belum dikerjakan pada hari tersebut.<br>4. Tombol Nanti Dulu menutup pop-up dan mengembalikan pengguna ke halaman Homepage. |
| **Actual Result** | 1. Ketika ikon peti misi diklik, aplikasi menampilkan pop-up dengan gambar peti dan keterangan "Peti misi masih terkunci".<br>2. Pop-up menampilkan informasi jumlah misi yang harus diselesaikan untuk membuka peti.<br>3. Bagian hadiah menampilkan keterangan "Isi peti (pasti, bukan acak.)", hadiah +30 XP, dan Stiker Oyen ngedip.<br>4. Ketika tombol Lanjut Misi diklik, aplikasi mengarahkan pengguna ke halaman misi pertama atau misi berikutnya yang belum dikerjakan pada hari tersebut.<br>5. Ketika tombol Nanti Dulu diklik, pop-up tertutup dan aplikasi kembali menampilkan halaman Homepage. |
| **Evidence** | - [TC-006-Icon peti misi](./evidence/TC-006-Icon%20peti%20misi.mp4) |
| **Notes** | Pengujian tampilan pop-up dan fungsi kedua tombol telah dilakukan pada akun Free dan Premium. Kedua akun menunjukkan perilaku yang sama. |
| **Status** | `Pass` |

---

### TC-007 — Notification Page

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-007` |
| **Modul / Fitur** | Homepage — Notification Page |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati navigasi, informasi, dan pengaturan notifikasi yang tersedia pada halaman Notification. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - Ikon Notification pada bagian kanan atas Homepage.<br>- Lima pengaturan notifikasi.<br>- Notifikasi jadwal tryout. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Klik ikon Notification pada bagian kanan atas.<br>3. Amati halaman yang ditampilkan.<br>4. Periksa judul halaman dan tombol Back.<br>5. Amati bagian Hari Ini dan Atur Notifikasi.<br>6. Periksa informasi notifikasi pada bagian Hari Ini.<br>7. Klik kolom informasi jadwal tryout dan amati halaman tujuan.<br>8. Amati lima pengaturan notifikasi beserta keterangan masing-masing.<br>9. Matikan pengaturan Pengingat tryout.<br>10. Amati perubahan informasi pada bagian Hari Ini. |
| **Expected Result** | 1. Ikon Notification mengarahkan pengguna ke halaman Notification.<br>2. Halaman menampilkan judul dan tombol Back.<br>3. Halaman memiliki dua bagian, yaitu Hari Ini dan Atur Notifikasi.<br>4. Kolom notifikasi jadwal tryout dapat diklik dan mengarahkan pengguna ke halaman Exercise.<br>5. Terdapat lima pengaturan notifikasi yang dapat diaktifkan dan dinonaktifkan.<br>6. Ketika Pengingat tryout dinonaktifkan, informasi jadwal tryout pada bagian Hari Ini tidak lagi ditampilkan dan digantikan dengan informasi bahwa belum ada kabar baru. |
| **Actual Result** | 1. Ketika ikon Notification diklik, aplikasi mengarahkan pengguna ke halaman Notification.<br>2. Bagian atas halaman menampilkan judul dan tombol panah Back di sebelah kiri judul.<br>3. Isi halaman terbagi menjadi dua bagian, yaitu Hari Ini dan Atur Notifikasi.<br>4. Bagian Hari Ini menampilkan kolom dengan informasi:<br>- "Besok jadwal tryout"<br>- "Siapkan waktu sekitar tiga jam tanpa gangguan."<br>- Terdapat ikon panah ke kanan pada kolom.<br>5. Ketika kolom tersebut diklik, aplikasi mengarahkan pengguna ke halaman Exercise.<br>6. Bagian Atur Notifikasi menampilkan lima pengaturan:<br>- **Pengingat belajar:** Pengingat harian di jam belajarmu.<br>- **Pengingat Learning Path:** Sapaan malam kalau misi hari itu belum selesai.<br>- **Pengingat tryout:** Pengingat tryout mingguan.<br>- **Hasil tryout:** Kabar saat hasil tryout sudah keluar.<br>- **Informasi penting:** Jadwal UTBK dan kabar dari Oyen.<br>7. Setiap pengaturan memiliki tombol untuk mengaktifkan dan menonaktifkan notifikasi.<br>8. Ketika Pengingat tryout dinonaktifkan, informasi jadwal tryout pada bagian Hari Ini menghilang dan berubah menjadi pesan "Belum ada kabar baru, pengingat misi, jadwal tryout, dan hasil tryout muncul disini". |
| **Evidence** | - [TC-007-Tombol notifikasi](./evidence/TC-007-Tombol%20notifikasi.mp4) |
| **Notes** | Pengujian telah mengamati navigasi halaman Notification, informasi jadwal tryout, dan perubahan tampilan setelah Pengingat tryout dinonaktifkan. Fungsi masing-masing pengaturan notifikasi lainnya masih perlu diuji lebih lanjut. |
| **Status** | `In Progress` |

---

### TC-008 — Search Icon Navigation & Search Input

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-008` |
| **Modul / Fitur** | Homepage — Search Icon Navigation & Search Input |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati navigasi ikon pencarian dan interaksi kolom pencarian pada halaman Exercise. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage. |
| **Test Data** | - Ikon pencarian pada Homepage.<br>- Kata kunci pencarian, misalnya "Matematika". |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Klik ikon pencarian yang berada di sebelah kiri ikon Notification.<br>4. Amati halaman yang ditampilkan.<br>5. Periksa bagian Cari pada halaman Exercise.<br>6. Temukan kolom pencarian dengan placeholder "Cari topik atau paket soal".<br>7. Klik kolom pencarian.<br>8. Ketik kata kunci, misalnya "Matematika".<br>9. Amati apakah kata kunci yang diketik ditampilkan pada kolom pencarian.<br>10. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | 1. Ikon pencarian dapat diklik dan mengarahkan pengguna ke halaman Exercise.<br>2. Halaman Exercise menampilkan bagian Cari.<br>3. Kolom pencarian menampilkan placeholder "Cari topik atau paket soal".<br>4. Kolom pencarian dapat menerima input teks dan menampilkan kata kunci yang diketik pengguna. |
| **Actual Result** | 1. Ketika ikon pencarian diklik, aplikasi mengarahkan pengguna ke halaman Exercise.<br>2. Pada halaman Exercise terdapat bagian Cari.<br>3. Bagian tersebut menampilkan kolom pencarian dengan placeholder "Cari topik atau paket soal".<br>4. Kolom pencarian dapat diklik, menerima teks yang diketik, dan menampilkan kata kunci tersebut di dalam kolom. |
| **Evidence** | - [TC-008-Icon pencarian](./evidence/TC-008-Icon%20pencarian.mp4) |
| **Notes** | Pengujian berfokus pada navigasi menuju halaman Exercise dan kemampuan kolom pencarian menerima serta menampilkan input teks. Hasil pengujian pada akun Free dan Premium perlu dicatat secara terpisah apabila terdapat perbedaan. |
| **Status** | `Pass` |

---

### TC-009 — Search Results

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-009` |
| **Modul / Fitur** | Homepage & Exercise — Search Results |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan fitur pencarian menampilkan hasil yang sesuai dengan kata kunci yang dimasukkan pengguna. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Exercise.<br>3. Pengguna berada pada bagian Cari. |
| **Test Data** | - Kata kunci pencarian yang tersedia di aplikasi. |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Exercise.<br>3. Pilih bagian Cari.<br>4. Masukkan kata kunci pada kolom pencarian.<br>5. Amati hasil pencarian yang ditampilkan.<br>6. Periksa kesesuaian hasil dengan kata kunci yang dimasukkan.<br>7. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Aplikasi menampilkan topik atau paket soal yang relevan dan sesuai dengan kata kunci pencarian. |
| **Actual Result** | Hasil pencarian yang ditampilkan sesuai dengan kata kunci yang dimasukkan pengguna. |
| **Evidence** | - [TC-009-Kata kunci pencarian paket](./evidence/TC-009-Kata%20kunci%20pencarian%20paket.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium. Kedua akun menunjukkan hasil pencarian yang sesuai dengan kata kunci yang dimasukkan. |
| **Status** | `Pass` |

---

### TC-010 — Search Category Filter

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-010` |
| **Modul / Fitur** | Homepage — Search Category Filter |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati perubahan daftar referensi pada halaman pencarian ketika pengguna memilih kategori Semua, Paket Soal, dan Topik. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Exercise, bagian Cari. |
| **Test Data** | - Kategori Semua.<br>- Kategori Paket Soal.<br>- Kategori Topik. |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Exercise.<br>3. Pilih bagian Cari.<br>4. Amati pilihan kategori di bawah kolom pencarian.<br>5. Klik kategori Semua dan amati daftar referensi yang ditampilkan.<br>6. Klik kategori Paket Soal dan amati perubahan daftar referensi.<br>7. Klik kategori Topik dan amati perubahan daftar referensi.<br>8. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Aplikasi menampilkan daftar referensi sesuai kategori yang dipilih pengguna, yaitu Semua, Paket Soal, atau Topik. |
| **Actual Result** | Ketika pengguna memilih kategori Semua, Paket Soal, atau Topik, daftar referensi di bawah kolom pencarian berubah dan menampilkan konten sesuai kategori yang dipilih. |
| **Evidence** | - [TC-010-Kategori pencarian paket](./evidence/TC-010-Kategori%20pencarian%20paket.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium. Ketiga kategori berhasil menampilkan daftar referensi yang sesuai dengan pilihan pengguna. |
| **Status** | `Pass` |

---

### TC-011 — Topic Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-011` |
| **Modul / Fitur** | Homepage — Topic Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan referensi topik yang ditampilkan pada kategori Topik dapat diklik dan mengarahkan pengguna ke halaman sesuai judul topik yang dipilih. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Exercise, bagian Cari.<br>3. Kategori Topik telah dipilih.<br>4. Terdapat referensi topik yang ditampilkan. |
| **Test Data** | - Daftar referensi topik yang sudah dipelajari pengguna. |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Exercise.<br>3. Pilih bagian Cari.<br>4. Klik kategori Topik.<br>5. Amati daftar referensi topik yang ditampilkan.<br>6. Pilih salah satu judul topik.<br>7. Klik judul topik tersebut.<br>8. Amati halaman yang ditampilkan aplikasi.<br>9. Pastikan halaman tujuan sesuai dengan judul topik yang dipilih.<br>10. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | Ketika salah satu referensi topik diklik, aplikasi mengarahkan pengguna ke halaman yang sesuai dengan judul topik yang dipilih. |
| **Actual Result** | Referensi topik dapat diklik dan aplikasi mengarahkan pengguna ke halaman sesuai dengan judul topik yang dipilih. |
| **Evidence** | [TC-011-Referensi topik](./evidence/TC-011-Referensi%20topik.mp4) |
| **Notes** | Referensi pada kategori Topik merupakan topik yang telah dipelajari pengguna. Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. |
| **Status** | `Pass` |

---

### TC-012 — University Profile & UTBK Schedule Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-012` |
| **Modul / Fitur** | Homepage — University Profile & UTBK Schedule Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan informasi jurusan dan universitas ditampilkan pada Homepage serta pop-up jadwal UTBK-SNBT dapat dibuka dan ditutup. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna sudah memilih jurusan dan universitas. |
| **Test Data** | - Jurusan: Arsitektur.<br>- Universitas: ITB.<br>- Tanggal UTBK-SNBT: 20 April 2027. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Amati ikon universitas di bawah ikon profil.<br>3. Periksa warna ikon dan teks jurusan serta universitas.<br>4. Klik ikon atau teks identitas universitas.<br>5. Amati pop-up yang muncul.<br>6. Periksa informasi hitung mundur dan tanggal UTBK-SNBT.<br>7. Klik tombol Tutup.<br>8. Amati respons aplikasi. |
| **Expected Result** | 1. Ikon universitas menampilkan warna yang menyesuaikan universitas yang dipilih.<br>2. Informasi jurusan dan universitas ditampilkan di samping ikon.<br>3. Ketika identitas universitas diklik, aplikasi menampilkan pop-up jadwal UTBK-SNBT.<br>4. Pop-up menampilkan informasi hitung mundur, tanggal ujian, dan pilihan fitur terkait jadwal.<br>5. Tombol Tutup menutup pop-up dan mengembalikan pengguna ke Homepage. |
| **Actual Result** | 1. Ikon universitas menampilkan warna yang menyesuaikan warna almamater universitas yang dipilih.<br>2. Di samping ikon ditampilkan teks "Arsitektur · ITB".<br>3. Ketika ikon atau teks diklik, aplikasi menampilkan pop-up dengan judul "Menuju UTBK-SNBT".<br>4. Pop-up menampilkan informasi H-116, 16 minggu 4 hari lagi, dan Selasa, 20 April 2027.<br>5. Pop-up menampilkan keterangan hari pertama UTBK dan empat pilihan fitur.<br>6. Ketika tombol Tutup diklik, pop-up tertutup dan aplikasi kembali ke Homepage. |
| **Evidence** | - [TC-012-Tombol univ](./evidence/TC-012-Tombol%20univ.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. |
| **Status** | `Pass` |

---

### TC-013 — View Study Schedule Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-013` |
| **Modul / Fitur** | Homepage — View Study Schedule Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Lihat jadwal belajar pada pop-up UTBK-SNBT mengarahkan pengguna ke halaman Jadwal. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna sudah memilih jurusan dan universitas.<br>4. Pop-up Menuju UTBK-SNBT sudah dibuka. |
| **Test Data** | - Tombol Lihat jadwal belajar. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT.<br>2. Pilih tombol Lihat jadwal belajar.<br>3. Amati halaman yang ditampilkan aplikasi.<br>4. Ulangi pengujian pada akun Premium. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman Jadwal ketika tombol Lihat jadwal belajar dipilih. |
| **Actual Result** | Ketika tombol Lihat jadwal belajar diklik, aplikasi mengarahkan pengguna ke halaman Jadwal. |
| **Evidence** | - [TC-013-Lihat jadwal belajar](./evidence/TC-013-Lihat%20jadwal%20belajar.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium. Kedua akun menunjukkan perilaku navigasi yang sama. |
| **Status** | `Pass` |

---

### TC-014 — Change UTBK Date

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-014` |
| **Modul / Fitur** | Homepage — Change UTBK Date |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat mengubah tanggal UTBK-SNBT melalui pilihan tanggal yang tersedia dan melihat perubahan informasi tanggal pada pop-up. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pop-up Menuju UTBK-SNBT sudah dibuka. |
| **Test Data** | - Pilihan tanggal UTBK-SNBT: Selasa, 20 April 2027 sampai Kamis, 29 April 2027. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT.<br>2. Klik pilihan Ubah tanggal UTBK-ku.<br>3. Amati pilihan tanggal yang ditampilkan.<br>4. Pilih salah satu tanggal yang tersedia.<br>5. Amati perubahan informasi tanggal pada kolom hitung mundur di bagian atas pop-up.<br>6. Ulangi pengujian pada akun Premium. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan tanggal UTBK-SNBT yang tersedia.<br>2. Pengguna dapat memilih tanggal ujian.<br>3. Setelah tanggal dipilih, informasi tanggal pada kolom bagian atas pop-up diperbarui sesuai tanggal yang dipilih. |
| **Actual Result** | Ketika pilihan Ubah tanggal UTBK-ku diklik, aplikasi menampilkan pilihan tanggal mulai Selasa, 20 April sampai Kamis, 29 April. Setelah pengguna memilih tanggal yang berbeda, keterangan tanggal pada kolom bagian atas pop-up berubah menyesuaikan tanggal yang dipilih. |
| **Evidence** | - [TC-014-Ubah tanggal utbk](./evidence/TC-014-Ubah%20tanggal%20utbk.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. |
| **Status** | `Pass` |

---

### TC-015 — Add Exam Date to Calendar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-015` |
| **Modul / Fitur** | Homepage — Add Exam Date to Calendar |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan fitur Tambah hari ujian ke kalender dapat membuka Google Calendar dan menambahkan jadwal hari ujian ke kalender pengguna. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pop-up Menuju UTBK-SNBT sudah dibuka.<br>3. Perangkat memiliki aplikasi atau akses Google Calendar. |
| **Test Data** | - Pilihan Tambah hari ujian ke kalender.<br>- Tanggal ujian yang dipilih pengguna. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT.<br>2. Klik pilihan Tambah hari ujian ke kalender.<br>3. Amati pilihan aplikasi untuk membuka tautan.<br>4. Pilih Chrome atau Mi Browser.<br>5. Amati halaman yang dibuka.<br>6. Periksa informasi jadwal ujian pada Google Calendar.<br>7. Tambahkan jadwal ke Google Calendar.<br>8. Periksa apakah jadwal berhasil ditambahkan.<br>9. Ulangi pengujian pada akun Premium. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan aplikasi untuk membuka tautan.<br>2. Pengguna diarahkan ke Google Calendar.<br>3. Informasi hari ujian ditampilkan pada Google Calendar.<br>4. Jadwal hari ujian berhasil ditambahkan ke kalender. |
| **Actual Result** | Ketika pilihan Tambah hari ujian ke kalender diklik, perangkat menampilkan pilihan "Open with" berupa Chrome atau Mi Browser. Setelah salah satu browser dipilih, aplikasi mengarahkan pengguna ke Google Calendar. Jadwal hari ujian berhasil ditambahkan ke Google Calendar. |
| **Evidence** | - [TC-015](./evidence/TC-015-Tambah%20tgl%20google%20calender.mp4)<br>- [TC-015](./evidence/TC-015-Tambah%20tgl.jpg) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. |
| **Status** | `Pass` |

---

### TC-016 — Add Study Schedule to Calendar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-016` |
| **Modul / Fitur** | Homepage — Add Study Schedule to Calendar |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan fitur Tambah jadwal belajar dapat membuka Google Calendar dan menambahkan jadwal belajar berulang ke kalender pengguna. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pop-up Menuju UTBK-SNBT sudah dibuka.<br>3. Perangkat memiliki aplikasi atau akses Google Calendar. |
| **Test Data** | - Pilihan Tambah jadwal belajar.<br>- Jadwal belajar mingguan dari Senin sampai Sabtu. |
| **Test Steps** | 1. Buka pop-up Menuju UTBK-SNBT.<br>2. Klik pilihan Tambah jadwal belajar.<br>3. Amati pilihan aplikasi untuk membuka tautan.<br>4. Pilih Chrome atau Mi Browser.<br>5. Amati halaman yang dibuka.<br>6. Periksa informasi jadwal belajar yang ditampilkan pada Google Calendar.<br>7. Periksa pengulangan jadwal pada hari Senin, Selasa, Rabu, Kamis, Jumat, dan Sabtu.<br>8. Periksa tanggal akhir jadwal.<br>9. Tambahkan jadwal ke Google Calendar.<br>10. Pastikan jadwal berhasil ditambahkan.<br>11. Ulangi pengujian pada akun Premium. |
| **Expected Result** | 1. Aplikasi menampilkan pilihan aplikasi untuk membuka tautan.<br>2. Pengguna diarahkan ke Google Calendar.<br>3. Google Calendar menampilkan jadwal belajar berulang sesuai hari yang ditentukan.<br>4. Jadwal belajar berhasil ditambahkan ke kalender dengan informasi pengulangan dan tanggal akhir yang sesuai. |
| **Actual Result** | Ketika pilihan Tambah jadwal belajar diklik, perangkat menampilkan pilihan "Open with" berupa Chrome atau Mi Browser. Setelah browser dipilih, aplikasi mengarahkan pengguna ke Google Calendar. Jadwal belajar mingguan ditampilkan untuk hari Senin, Selasa, Rabu, Kamis, Jumat, dan Sabtu, dengan tanggal akhir 21 April 2027. Jadwal berhasil ditambahkan ke Google Calendar. |
| **Evidence** | - [TC-016](./evidence/TC-016-Hari%20belajar%20google%20calender.mp4)<br>- [TC-016](./evidence/TC-016-Tambah%20hari%20belajar.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. Jadwal yang ditambahkan merupakan jadwal berulang setiap minggu sesuai hari yang ditampilkan pada Google Calendar. |
| **Status** | `Pass` |

---

### TC-017 — UTBK Countdown Icon Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-017` |
| **Modul / Fitur** | Homepage — UTBK Countdown Icon Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan ikon kalender dan informasi hitung mundur UTBK pada Homepage dapat diklik dan mengarahkan pengguna ke pop-up Menuju UTBK-SNBT. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna sudah memiliki tanggal UTBK-SNBT yang dipilih. |
| **Test Data** | - Ikon kalender dengan keterangan tanggal 21 APR.<br>- Informasi hitung mundur 117 hari lagi. |
| **Test Steps** | 1. Login menggunakan akun Free.<br>2. Buka halaman Homepage.<br>3. Temukan ikon kalender di samping informasi jurusan dan universitas.<br>4. Amati tanggal yang ditampilkan pada ikon kalender.<br>5. Amati informasi hitung mundur di samping ikon.<br>6. Klik ikon kalender atau informasi hitung mundur tersebut.<br>7. Amati pop-up yang ditampilkan aplikasi.<br>8. Bandingkan informasi pada pop-up dengan informasi yang muncul ketika identitas universitas diklik.<br>9. Ulangi pengujian menggunakan akun Premium. |
| **Expected Result** | 1. Homepage menampilkan ikon kalender dengan tanggal UTBK-SNBT dan informasi hitung mundur.<br>2. Ikon kalender atau informasi hitung mundur dapat diklik.<br>3. Aplikasi menampilkan pop-up Menuju UTBK-SNBT yang sama dengan pop-up ketika identitas universitas diklik. |
| **Actual Result** | Pada Homepage terdapat ikon kalender dengan keterangan tanggal 21 APR dan informasi hitung mundur 117 hari lagi. Ketika ikon kalender atau informasi hitung mundur diklik, aplikasi menampilkan pop-up Menuju UTBK-SNBT yang sama dengan pop-up yang muncul ketika identitas universitas diklik. |
| **Evidence** | - [TC-017](./evidence/TC-017-Tombol%20kalender.mp4) |
| **Notes** | Pengujian dilakukan pada akun Free dan Premium dengan hasil yang sama. Ikon kalender dan informasi hitung mundur menjadi akses alternatif untuk membuka pop-up jadwal UTBK-SNBT. |
| **Status** | `Pass` |

---

### TC-018 — Daily Rewards Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-018` |
| **Modul / Fitur** | Homepage — Daily Rewards Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Exploratory` \| `Medium` |
| **Test Scenario** | Mengamati tampilan pop-up Hadiah Harian dan informasi hadiah yang tersedia selama tujuh hari. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna belum mengklaim hadiah harian yang tersedia. |
| **Test Data** | - Ikon hadiah di samping ikon kalender.<br>- Hadiah harian hari pertama sampai hari ketujuh. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Klik ikon hadiah yang berada di samping ikon kalender.<br>3. Amati pop-up yang ditampilkan.<br>4. Periksa judul dan keterangan pop-up.<br>5. Amati kolom hadiah dari hari pertama sampai hari ketujuh.<br>6. Periksa jenis hadiah yang ditampilkan pada setiap hari. |
| **Expected Result** | Aplikasi menampilkan pop-up Hadiah Harian beserta informasi hadiah yang tersedia untuk setiap hari selama tujuh hari. |
| **Actual Result** | Ketika ikon hadiah diklik, aplikasi menampilkan pop-up dengan judul "Hadiah Harian" dan keterangan "Belajar tiap hari, hadiahnya makin besar."<br>Pop-up menampilkan tujuh kolom hadiah dengan rincian:<br>1. Hari ini: +10 XP.<br>2. Hari 2: 1x spin.<br>3. Hari 3: +15 XP.<br>4. Hari 4: 1x spin.<br>5. Hari 5: +20 XP.<br>6. Hari 6: 2x spin.<br>7. Hari 7: Stiker epik. |
| **Evidence** | - [TC-018](./evidence/TC-018-Tombol%20hadiah.mp4) |
| **Notes** | Pengujian berfokus pada tampilan informasi hadiah harian dan jenis hadiah yang tersedia selama tujuh hari. |
| **Status** | `Pass` |

---

### TC-019 — Daily Reward Progress

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-019` |
| **Modul / Fitur** | Homepage — Daily Reward Progress |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati persyaratan dan perubahan progres pengguna untuk memperoleh hadiah harian. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pop-up Hadiah Harian dibuka.<br>4. Pengguna belum memenuhi persyaratan hadiah hari pertama. |
| **Test Data** | - Persyaratan: Menjawab 5 soal hari ini.<br>- Progres awal: 0/5.<br>- Alternatif persyaratan: Menyelesaikan satu pelajaran. |
| **Test Steps** | 1. Buka pop-up Hadiah Harian.<br>2. Amati persyaratan pada hadiah hari pertama.<br>3. Periksa jumlah progres soal yang ditampilkan.<br>4. Amati garis indikator progres di bawah persyaratan.<br>5. Kerjakan beberapa soal.<br>6. Buka kembali pop-up Hadiah Harian.<br>7. Amati perubahan jumlah progres dan garis indikator.<br>8. Periksa keterangan alternatif persyaratan di bawah indikator progres. |
| **Expected Result** | 1. Aplikasi menampilkan persyaratan untuk memperoleh hadiah harian.<br>2. Jumlah progres soal diperbarui sesuai jumlah soal yang telah dikerjakan.<br>3. Garis indikator progres bergerak mengikuti perkembangan jumlah soal yang dikerjakan.<br>4. Aplikasi menampilkan alternatif persyaratan berupa menyelesaikan satu pelajaran. |
| **Actual Result** | Pada bagian hadiah hari pertama ditampilkan persyaratan "Jawab 5 soal hari ini" dengan progres awal 0/5. Jumlah progres dapat berubah menyesuaikan jumlah soal yang telah dikerjakan pengguna. Di bawahnya terdapat garis indikator yang bergerak mengikuti progres pengerjaan soal. Terdapat pula keterangan "Atau selesaikan satu pelajaran". |
| **Evidence** | - [TC-019](./evidence/TC-019-Garis%20indikator%20berubah.jpg)<br>- [TC-019](./evidence/TC-019-Persyaratan%20hadiah.jpg) |
| **Notes** | Persyaratan hadiah hari pertama dapat dipenuhi melalui pengerjaan lima soal atau menyelesaikan satu pelajaran. |
| **Status** | `Pass` |

---

### TC-020 — Daily Reward Start Learning Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-020` |
| **Modul / Fitur** | Homepage — Daily Reward Start Learning Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Mulai Belajar pada pop-up Hadiah Harian mengarahkan pengguna ke halaman video pembelajaran berdasarkan misi pertama pada hari tersebut. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pop-up Hadiah Harian sudah dibuka.<br>4. Persyaratan hadiah harian belum diselesaikan. |
| **Test Data** | - Tombol Mulai Belajar.<br>- Misi pertama yang tersedia pada hari tersebut. |
| **Test Steps** | 1. Buka pop-up Hadiah Harian.<br>2. Pastikan persyaratan hadiah harian belum terpenuhi.<br>3. Klik tombol Mulai Belajar.<br>4. Amati halaman yang ditampilkan aplikasi.<br>5. Periksa kesesuaian video pembelajaran dengan misi pertama hari tersebut. |
| **Expected Result** | Ketika tombol Mulai Belajar diklik, aplikasi mengarahkan pengguna ke halaman video pembelajaran yang sesuai dengan misi pertama pada hari tersebut. |
| **Actual Result** | Ketika tombol Mulai Belajar diklik, aplikasi mengarahkan pengguna ke halaman video pembelajaran berdasarkan misi pertama pada hari tersebut. |
| **Evidence** | - [TC-020](./evidence/TC-020-Mulai%20belajar-hadiah.mp4) |
| **Notes** | Pengujian berfokus pada navigasi dari pop-up Hadiah Harian menuju video pembelajaran berdasarkan misi pertama hari tersebut. |
| **Status** | `Pass` |

---

### TC-021 — Daily Reward Claim Availability

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-021` |
| **Modul / Fitur** | Homepage — Daily Reward Claim Availability |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati perubahan indikator hadiah dan tampilan pop-up ketika persyaratan hadiah harian telah diselesaikan. |
| **Preconditions** | 1. Pengguna sudah login ke aplikasi Oyen.<br>2. Pengguna berada di halaman Homepage.<br>3. Pengguna telah memenuhi persyaratan untuk memperoleh hadiah harian. |
| **Test Data** | - Hadiah hari pertama: +10 XP.<br>- Indikator ikon hadiah pada Homepage.<br>- Tombol Ambil +10 XP. |
| **Test Steps** | 1. Selesaikan persyaratan hadiah harian.<br>2. Kembali ke halaman Homepage.<br>3. Amati perubahan tampilan ikon hadiah.<br>4. Klik ikon hadiah.<br>5. Amati pop-up Hadiah Harian yang muncul.<br>6. Periksa apakah informasi persyaratan pengerjaan soal masih ditampilkan.<br>7. Amati tombol klaim hadiah yang tersedia. |
| **Expected Result** | 1. Ikon hadiah berubah menjadi warna oranye dan menampilkan titik oranye sebagai penanda hadiah yang dapat diklaim.<br>2. Ketika ikon hadiah diklik, aplikasi menampilkan pop-up Hadiah Harian.<br>3. Informasi persyaratan pengerjaan soal tidak lagi ditampilkan setelah persyaratan terpenuhi.<br>4. Aplikasi menampilkan tombol untuk mengambil hadiah yang tersedia. |
| **Actual Result** | Setelah persyaratan hadiah harian diselesaikan, ikon hadiah pada Homepage berubah menjadi oranye dan menampilkan titik oranye. Ketika ikon diklik, aplikasi menampilkan pop-up Hadiah Harian. Bagian persyaratan pengerjaan soal tidak lagi ditampilkan dan digantikan dengan tombol "Ambil +10 XP" di bawah kolom hadiah hari pertama sampai hari ketujuh. |
| **Evidence** | -[TC-021](./evidence/TC-021-Syarat%20terpenuhi-hadiah.mp4) |
| **Notes** | Pengujian mencatat perubahan indikator hadiah dan tampilan pop-up setelah persyaratan hadiah harian terpenuhi. Fungsi tombol klaim hadiah perlu diuji secara terpisah untuk memastikan hadiah benar-benar diterima pengguna. |
| **Status** | `Pass` |

---

### TC-022 — Locked Score Prediction Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-022` |
| **Modul / Fitur** | Homepage — Locked Score Prediction Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati informasi persyaratan untuk membuka fitur Prediksi Skor pada Homepage. |
| **Preconditions** | 1. Pengguna sudah login.<br>2. Pengguna berada di halaman Homepage.<br>3. Fitur Prediksi Skor masih terkunci. |
| **Test Data** | - Kartu Prediksi skor terkunci.<br>- Persyaratan menjawab minimal 3 soal di setiap subtes. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Klik kartu Prediksi skor terkunci.<br>3. Amati pop-up yang muncul.<br>4. Periksa daftar subtes dan progres pengerjaan.<br>5. Amati informasi Cara Oyen menghitung.<br>6. Klik Tutup. |
| **Expected Result** | Aplikasi menampilkan pop-up informasi persyaratan membuka Prediksi Skor, daftar subtes, progres pengerjaan, dan informasi perhitungan. |
| **Actual Result** | Ketika kartu Prediksi skor terkunci diklik, muncul pop-up "Buka prediksi skor" dengan keterangan "Jawab minimal 3 soal di tiap subtes · 0/7 siap". Pop-up menampilkan tujuh subtes, yaitu Penalaran Umum, Pengetahuan dan Pemahaman Umum, Pemahaman Bacaan dan Menulis, Pengetahuan Kuantitatif, Literasi Bahasa Indonesia, Literasi Bahasa Inggris, dan Penalaran Matematika. Setiap subtes menampilkan progres 0/3 dan tombol Latih. Terdapat bagian Cara Oyen menghitung dan tombol Tutup. |
| **Evidence** | -[TC-022](./evidence/TC-022-Prediksi%20skor.mp4) |
| **Notes** | Pengujian mencatat tampilan persyaratan dan daftar subtes ketika fitur Prediksi Skor masih terkunci. |
| **Status** | `Pass` |

---

### TC-023 — Score Prediction Practice Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-023` |
| **Modul / Fitur** | Homepage — Score Prediction Practice Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Latih pada daftar subtes Prediksi Skor mengarahkan pengguna ke halaman latihan sesuai subtes yang dipilih. |
| **Preconditions** | 1. Pengguna berada di Homepage.<br>2. Pop-up Buka prediksi skor sudah terbuka.<br>3. Daftar subtes ditampilkan. |
| **Test Data** | - Subtes Penalaran Umum (PU).<br>- Tombol Latih. |
| **Test Steps** | 1. Buka pop-up Buka prediksi skor.<br>2. Temukan subtes Penalaran Umum.<br>3. Klik tombol Latih pada subtes tersebut.<br>4. Amati halaman yang ditampilkan.<br>5. Periksa nama subtes pada halaman tujuan. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman latihan sesuai subtes yang dipilih. |
| **Actual Result** | Setelah tombol Latih pada Penalaran Umum diklik, aplikasi mengarahkan pengguna ke halaman Drill PU. Halaman menampilkan topik latihan "Semua, sebagian, tidak ada" dan soal latihan Penalaran Umum. |
| **Evidence** | - [TC-023](./evidence/TC-023-Latih%20prediksi%20skor.mp4) |
| **Notes** | Pengujian dilakukan pada subtes Penalaran Umum. Subtes lainnya belum dapat disimpulkan memiliki hasil navigasi yang sama hanya dari pengujian ini. |
| **Status** | `Pass` |

---

### TC-024 — Completed Challenge Detail Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-024` |
| **Modul / Fitur** | Homepage — Completed Challenge Detail Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati informasi detail Challenge ketika pengguna memilih misi yang telah diselesaikan pada jalur belajar Homepage. |
| **Preconditions** | 1. Pengguna berada di Homepage.<br>2. Terdapat misi dengan status selesai pada jalur belajar. |
| **Test Data** | - Challenge: Simpulan & maksud penulis. |
| **Test Steps** | 1. Buka Homepage.<br>2. Temukan misi yang memiliki status selesai.<br>3. Klik node atau informasi misi tersebut.<br>4. Amati pop-up detail Challenge.<br>5. Periksa informasi status, pencapaian, kriteria, dan tujuan belajar.<br>6. Amati tombol Main lagi. |
| **Expected Result** | Aplikasi menampilkan detail Challenge yang dipilih, termasuk status penyelesaian dan informasi pencapaian pengguna. |
| **Actual Result** | Ketika Challenge "Simpulan & maksud penulis" diklik, aplikasi menampilkan pop-up detail dengan informasi:<br>- Status Selesai.<br>- Capaian 1 cakar.<br>- Terbaik 25%.<br>- 1 percobaan.<br>- Kriteria pencapaian cakar berikutnya.<br>- Tujuan belajar dan kemampuan yang akan dikuasai.<br>- Estimasi waktu sekitar 8 menit.<br>- Tombol Main lagi. |
| **Evidence** | - [TC-024](./evidence/TC-024-Challenges%20selesai.mp4) |
| **Notes** | Pengujian berfokus pada tampilan informasi detail Challenge yang telah diselesaikan. |
| **Status** | `Pass` |

---

### TC-025 — Learning Video Detail Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-025` |
| **Modul / Fitur** | Homepage — Learning Video Detail Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati informasi detail video pembelajaran ketika pengguna memilih video pada jalur belajar Homepage. |
| **Preconditions** | 1. Pengguna berada di Homepage.<br>2. Terdapat video pembelajaran pada jalur belajar. |
| **Test Data** | - Video 2.<br>- Tingkat kesulitan Sedang.<br>- Topik Rata-rata & jumlah data. |
| **Test Steps** | 1. Buka Homepage.<br>2. Temukan video pembelajaran pada jalur belajar.<br>3. Klik node video yang tersedia.<br>4. Amati pop-up informasi video.<br>5. Periksa judul, status, tujuan belajar, dan estimasi waktu.<br>6. Amati tombol Tonton video dan Sudah bisa, lewati. |
| **Expected Result** | Aplikasi menampilkan informasi video pembelajaran dan pilihan tindakan yang tersedia. |
| **Actual Result** | Aplikasi menampilkan pop-up dengan informasi:<br>- Video 2 · Sedang · Rata-rata & jumlah data.<br>- Judul "Data ditambah atau dihapus".<br>- Status Siap dimulai.<br>- Rekomendasi Oyen berdasarkan Skill Scan.<br>- Keterangan bahwa video bersifat interaktif.<br>- Tujuan belajar mengenai penghitungan jumlah data lama dan baru.<br>- Estimasi waktu sekitar 3 menit.<br>- Tombol Tonton video.<br>- Tombol Sudah bisa, lewati. |
| **Evidence** | - [TC-025](./evidence/TC-025-Challenges%20belum%20dikerjakan.mp4) |
| **Notes** | Pengujian berfokus pada tampilan informasi video sebelum pengguna memulai pembelajaran. |
| **Status** | `Pass` |

---

### TC-026 — Learning Video Player Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-026` |
| **Modul / Fitur** | Homepage — Learning Video Player Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Tonton video membuka halaman pemutar video pembelajaran dan menampilkan kontrol pemutaran yang tersedia. |
| **Preconditions** | 1. Pengguna berada di Homepage.<br>2. Pop-up detail video pembelajaran sudah dibuka. |
| **Test Data** | - Video 3: Data diganti.<br>- Durasi video: 2 menit 36 detik. |
| **Test Steps** | 1. Buka pop-up detail video pembelajaran.<br>2. Klik tombol Tonton video.<br>3. Amati halaman pemutar video.<br>4. Periksa informasi judul dan durasi video.<br>5. Amati kontrol pemutaran yang tersedia.<br>6. Periksa pilihan mode pembelajaran dan transkrip. |
| **Expected Result** | Aplikasi membuka halaman pemutar video dan menampilkan konten serta kontrol pembelajaran yang tersedia. |
| **Actual Result** | Setelah tombol Tonton video diklik, aplikasi membuka halaman pemutar video "Data diganti". Halaman menampilkan:<br>- Area pemutaran video.<br>- Kontrol sebelumnya, play/pause, dan berikutnya.<br>- Pengaturan kecepatan pemutaran.<br>- Pilihan Otomatis, Ketuk per langkah, dan Coba sendiri.<br>- Fitur Teks nyala dan Suara Oyen.<br>- Bagian Transkrip & Adegan.<br>- Keterangan bahwa video harus ditonton sampai selesai untuk membuka latihan.<br>- Tombol Lewati lewat Mastery Check. |
| **Evidence** | - [TC-026](./evidence/TC-026-Tonton%20vidio.mp4) |
| **Notes** | Pengujian ini mencatat tampilan halaman pemutar video dan kontrol yang tersedia. Fungsi setiap kontrol pemutaran belum diuji secara terpisah. |
| **Status** | `Pass` |

---

### TC-027 — Oyen Skill Scan Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-027` |
| **Modul / Fitur** | Homepage — Oyen Skill Scan Navigation |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati navigasi dari informasi Oyen Skill Scan pada Homepage menuju halaman pengenalan Skill Scan. |
| **Preconditions** | 1. Pengguna sudah login.<br>2. Pengguna berada di Homepage.<br>3. Informasi atau tautan Oyen Skill Scan tersedia. |
| **Test Data** | - Tautan "Coba Oyen Skill Scan untuk tahu mulai dari mana". |
| **Test Steps** | 1. Buka Homepage.<br>2. Temukan informasi Oyen Skill Scan.<br>3. Klik informasi tersebut.<br>4. Amati halaman yang ditampilkan.<br>5. Periksa penjelasan dan pilihan tindakan pada halaman Skill Scan. |
| **Expected Result** | Aplikasi mengarahkan pengguna ke halaman pengenalan Oyen Skill Scan yang menampilkan informasi dan pilihan untuk memulai atau melewati fitur. |
| **Actual Result** | Setelah informasi Oyen Skill Scan diklik, aplikasi menampilkan halaman pengenalan Oyen Skill Scan. Halaman menjelaskan bahwa fitur digunakan untuk mengetahui kemampuan awal pengguna melalui beberapa soal singkat, tanpa nilai. Terdapat tombol Mulai scan dan Lewati dulu. |
| **Evidence** | - [TC-027](./evidence/TC-027-Skill%20scan.mp4) |
| **Notes** | Pengujian berfokus pada navigasi dan tampilan halaman pengenalan Skill Scan. Proses pengerjaan scan belum termasuk dalam test case ini. |
| **Status** | `Pass` |

---

### TC-028 — Locked Mission Chest Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-028` |
| **Modul / Fitur** | Homepage — Locked Mission Chest Popup |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Mengamati informasi peti misi ketika pengguna memilih peti yang masih terkunci pada jalur belajar Homepage. |
| **Preconditions** | 1. Pengguna berada di Homepage.<br>2. Jalur belajar menampilkan Peti Misi dalam keadaan terkunci.<br>3. Masih terdapat misi harian yang belum diselesaikan. |
| **Test Data** | - Peti Misi.<br>- Jumlah misi tersisa: 8 misi. |
| **Test Steps** | 1. Buka Homepage.<br>2. Temukan Peti Misi pada jalur belajar.<br>3. Klik Peti Misi.<br>4. Amati pop-up yang muncul.<br>5. Periksa status peti dan jumlah misi yang harus diselesaikan.<br>6. Amati tombol Lanjut dan Tutup. |
| **Expected Result** | Aplikasi menampilkan informasi bahwa peti masih terkunci beserta jumlah misi yang harus diselesaikan dan pilihan tindakan yang tersedia. |
| **Actual Result** | Ketika Peti Misi diklik, aplikasi menampilkan pop-up dengan keterangan "Peti masih terkunci". Di bawahnya terdapat informasi "Tuntaskan 8 misi lagi hari ini untuk membukanya." Pop-up menyediakan tombol Lanjut dan Tutup. |
| **Evidence** | - [TC-028](./evidence/TC-028-Peti%20terkunci.mp4) |
| **Notes** | Jumlah misi yang ditampilkan merupakan kondisi pada saat perekaman video dan dapat berubah sesuai progres misi harian pengguna. |
| **Status** | `Pass` |

---

### TC-029 — Prediksi Skor

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-029` |
| **Modul / Fitur** | Homepage — Prediksi Skor |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan prediksi skor ditampilkan setelah seluruh subtest memenuhi minimal 3 soal yang dijawab. |
| **Preconditions** | - User sudah login dan berada di halaman Homepage.<br>- Seluruh 7 subtest sudah dikerjakan minimal 3 soal pada setiap subtest. |
| **Test Data** | - 7 subtest UTBK.<br>- Minimal 3 soal pada setiap subtest. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Kerjakan soal pada setiap subtest hingga masing-masing mencapai minimal 3 soal.<br>3. Kembali ke halaman Homepage.<br>4. Amati kolom Prediksi Skor. |
| **Expected Result** | - Kolom Prediksi Skor menampilkan hasil prediksi setelah seluruh subtest memenuhi persyaratan.<br>- Informasi prediksi skor dan persentase menuju target skor ditampilkan pada kolom tersebut. |
| **Actual Result** | - Setelah seluruh subtest dikerjakan minimal 3 soal, kolom Prediksi Skor menampilkan hasil prediksi.<br>- Contoh hasil yang ditampilkan adalah **Prediksi Skor 538 ± 24** dan indikator **76,9% ke 700 (target skor)**. |
| **Evidence** | - [TC-029](./evidence/TC-029-Prediksi%20skor%20terisi.jpg) |
| **Notes** | Nilai prediksi dan persentase merupakan contoh hasil yang terlihat saat pengujian. Nilainya dapat berubah mengikuti hasil pengerjaan soal. |
| **Status** | `Pass` |

---

### TC-030 — Navigasi Kolom Prediksi Skor

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-030` |
| **Modul / Fitur** | Homepage — Navigasi Kolom Prediksi Skor |
| **Account Type** | Both (Free & Premium) |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kolom Prediksi Skor dapat diklik dan mengarahkan user ke halaman Performa Saya. |
| **Preconditions** | - User sudah login dan berada di halaman Homepage.<br>- Kolom Prediksi Skor sudah menampilkan hasil prediksi. |
| **Test Data** | Kolom Prediksi Skor pada Homepage. |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Pastikan kolom Prediksi Skor sudah menampilkan hasil prediksi.<br>3. Klik kolom Prediksi Skor.<br>4. Amati halaman yang ditampilkan setelah kolom diklik. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Performa Saya. |
| **Actual Result** | - Setelah kolom Prediksi Skor diklik, user berpindah ke halaman Performa Saya. |
| **Evidence** | - [TC-030](./evidence/TC-030-Klik%20Prediksi%20skor.mp4) |
| **Notes** | Pengujian ini mencakup navigasi dari kolom Prediksi Skor menuju halaman Performa Saya. |
| **Status** | `Pass` |

---

### TC-031 — Mengulang Misi yang Sudah Selesai

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-031` |
| **Modul / Fitur** | Homepage / Learning Path — Replay Completed Mission |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan misi yang sudah diselesaikan pada hari sebelumnya dapat dibuka dan dikerjakan kembali. |
| **Preconditions** | - User sudah login.<br>- Terdapat misi pada Learning Path yang sudah diselesaikan pada hari sebelumnya. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Learning Path.<br>2. Cari misi yang sudah diselesaikan pada hari sebelumnya.<br>3. Klik misi tersebut.<br>4. Amati pilihan yang ditampilkan. |
| **Expected Result** | - Misi yang sudah selesai dapat dibuka kembali.<br>- Tersedia pilihan untuk memainkan atau mengerjakan kembali misi. |
| **Actual Result** | - Saat misi yang sudah selesai diklik, muncul pilihan **Main Lagi**.<br>- Misi dapat dikerjakan kembali. |
| **Evidence** | - [TC-031](./evidence/TC-031-Misi%20yang%20selesai.mp4) |
| **Notes** | Pengujian berfokus pada misi yang sudah selesai pada hari sebelumnya. |
| **Status** | `Pass` |

---

### TC-032 — Popup Misi yang Belum Dikerjakan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-032` |
| **Modul / Fitur** | Homepage / Learning Path — Mission Detail Popup |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan popup misi yang belum dikerjakan menampilkan pilihan tindakan yang tersedia. |
| **Preconditions** | - User sudah login.<br>- Terdapat misi hari ini yang belum dikerjakan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Learning Path.<br>2. Pilih salah satu misi hari ini yang belum dikerjakan.<br>3. Amati popup yang muncul. |
| **Expected Result** | - Sistem menampilkan detail misi dan pilihan tindakan yang tersedia. |
| **Actual Result** | - Popup menampilkan pilihan:<br>- **Tonton Video**<br>- **Sudah Bisa, Lewati** |
| **Evidence** | -[TC-032](./evidence/TC-032-Misi%20bisa%20dikerjakan.mp4) |
| **Notes** | Pengujian hanya mencakup tampilan popup dan pilihan tindakan. |
| **Status** | `Pass` |

---

### TC-033 — Navigasi ke Halaman Tonton Video

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-033` |
| **Modul / Fitur** | Homepage / Learning Path — Watch Learning Video Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pilihan Tonton Video mengarahkan user ke halaman pembelajaran video. |
| **Preconditions** | - User sudah login.<br>- Popup misi yang belum dikerjakan sedang terbuka. |
| **Test Data** | - |
| **Test Steps** | 1. Klik salah satu misi yang belum dikerjakan.<br>2. Pada popup, pilih **Tonton Video**.<br>3. Amati halaman yang terbuka. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Tonton Video yang sesuai dengan misi yang dipilih. |
| **Actual Result** | - Setelah memilih Tonton Video, user diarahkan ke halaman Tonton Video. |
| **Evidence** | - [TC-033](./evidence/TC-033-Pilih%20tonton%20vidio.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-034 — Kontrol Play dan Pause Video

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-034` |
| **Modul / Fitur** | Learning Path — Video Player Controls |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol kontrol video dapat digunakan untuk menjalankan dan menghentikan sementara video. |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** | - |
| **Test Steps** | 1. Amati kontrol pemutar video.<br>2. Klik tombol kontrol Play/Pause.<br>3. Amati perubahan kondisi video.<br>4. Klik kembali tombol kontrol tersebut. |
| **Expected Result** | - Video dapat dijalankan dan dihentikan sementara melalui tombol kontrol.<br>- Durasi video dan pengaturan kecepatan dapat terlihat pada bagian kontrol. |
| **Actual Result** | - Tombol kontrol dapat digunakan untuk menjalankan video.<br>- Pada bagian bawah video ditampilkan kontrol Play/Pause, durasi video, dan pengaturan kecepatan. |
| **Evidence** | - [TC-034](./evidence/TC-034-Tombol%20kontrol.mp4) |
| **Notes** | Pengujian ini mencakup kontrol pemutaran dasar dan tampilan durasi serta kecepatan video. |
| **Status** | `Pass` |

---

### TC-035 — Mode Otomatis pada Video Pembelajaran

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-035` |
| **Modul / Fitur** | Learning Path — Video Playback Mode — Otomatis |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan video dapat berjalan secara otomatis dari awal hingga akhir ketika mode Otomatis dipilih. |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** | - |
| **Test Steps** | 1. Cari pilihan mode pembelajaran di bawah pemutar video.<br>2. Pilih **Otomatis**.<br>3. Jalankan video.<br>4. Amati jalannya video hingga selesai. |
| **Expected Result** | - Video berjalan secara otomatis dari awal hingga akhir.<br>- Proses penjelasan atau perpindahan langkah dilakukan secara otomatis oleh sistem/AI. |
| **Actual Result** | - Pada mode Otomatis, video berjalan dari awal hingga akhir.<br>- AI menjalankan atau memberikan jawaban secara otomatis pada bagian interaktif. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-036 — Mode Ketuk per Langkah pada Video Pembelajaran

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-036` |
| **Modul / Fitur** | Learning Path — Video Playback Mode — Ketuk per Langkah |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive / Negative` \| `High` |
| **Test Scenario** | Memastikan video berhenti pada setiap langkah dan hanya melanjutkan setelah user memberikan tindakan. |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** | - |
| **Test Steps** | 1. Pilih mode **Ketuk per Langkah**.<br>2. Jalankan video.<br>3. Amati apakah video berhenti pada setiap langkah.<br>4. Amati apakah video menunggu tindakan user sebelum melanjutkan ke langkah berikutnya. |
| **Expected Result** | - Video berhenti pada setiap langkah.<br>- Video tidak melanjutkan langkah berikutnya secara otomatis.<br>- User perlu mengetuk atau memberikan tindakan untuk melanjutkan. |
| **Actual Result** | - Video tetap berjalan terus secara otomatis meskipun mode Ketuk per Langkah sudah dipilih.<br>- Video tidak berhenti pada setiap langkah sebagaimana yang diharapkan. |
| **Evidence** | [Tambahkan video bukti bug] |
| **Notes** | Ditemukan ketidaksesuaian antara perilaku mode Ketuk per Langkah dengan fungsi yang diharapkan. Video masih berjalan otomatis tanpa menunggu tindakan user. |
| **Status** | `Fail` |

---

### TC-037 — Mode Coba Sendiri pada Video Pembelajaran

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-037` |
| **Modul / Fitur** | Learning Path — Video Playback Mode — Coba Sendiri |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat menjawab sendiri pada bagian video yang menyediakan pilihan jawaban. |
| **Preconditions** | - User sudah berada di halaman Tonton Video.<br>- Video memiliki bagian interaktif yang menyediakan pilihan jawaban. |
| **Test Data** | - |
| **Test Steps** | 1. Pilih mode **Coba Sendiri**.<br>2. Jalankan video hingga muncul bagian interaktif.<br>3. Amati pilihan jawaban yang tersedia.<br>4. Pilih salah satu jawaban. |
| **Expected Result** | - User dapat memilih dan memberikan jawaban sendiri.<br>- Sistem memproses jawaban yang dipilih user. |
| **Actual Result** | - Pada mode Coba Sendiri, user dapat menjawab sendiri ketika bagian interaktif dengan pilihan jawaban muncul. |
| **Evidence** | [Tambahkan screenshot/video] |
| **Notes** | Pengujian hanya berlaku pada bagian video yang menyediakan pilihan jawaban. |
| **Status** | `Pass` |

---

### TC-038 — Pengaturan Teks Nyala

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-038` |
| **Modul / Fitur** | Learning Path — Text / Translation Toggle |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengaturan Teks Nyala dapat menampilkan dan menyembunyikan terjemahan atau teks pendamping video. |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** | - |
| **Test Steps** | 1. Amati pilihan **Teks Nyala**.<br>2. Aktifkan pengaturan tersebut.<br>3. Amati tampilan teks pada video.<br>4. Nonaktifkan pengaturan tersebut.<br>5. Amati kembali tampilan video. |
| **Expected Result** | - Ketika Teks Nyala aktif, terjemahan atau teks pendamping ditampilkan.<br>- Ketika Teks Nyala tidak aktif, terjemahan atau teks pendamping tidak ditampilkan. |
| **Actual Result** | - Saat Teks Nyala diaktifkan, terjemahan ditampilkan.<br>- Saat dinonaktifkan, terjemahan tidak ditampilkan. |
| **Evidence** | - [TC-038](./evidence/TC-038-Teks%20nyala%20mati%20vidio.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-039 — Pengaturan Suara Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-039` |
| **Modul / Fitur** | Learning Path — Oyen Voice Toggle |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengaturan Suara Oyen dapat mengaktifkan dan menonaktifkan suara narasi pada video. |
| **Preconditions** | - User sudah berada di halaman Tonton Video. |
| **Test Data** | - |
| **Test Steps** | 1. Amati pilihan **Suara Oyen**.<br>2. Aktifkan pengaturan tersebut.<br>3. Jalankan video dan dengarkan suara narasi.<br>4. Nonaktifkan pengaturan tersebut.<br>5. Amati perubahan suara pada video. |
| **Expected Result** | - Ketika Suara Oyen aktif, suara narasi terdengar.<br>- Ketika Suara Oyen dinonaktifkan, suara narasi menjadi mute. |
| **Actual Result** | - Saat Suara Oyen aktif, suara Oyen terdengar.<br>- Saat dinonaktifkan, suara Oyen menjadi mute. |
| **Evidence** | - [TC-039](./evidence/TC-039-Tombol%20mute.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-040 — Navigasi Transkrip dan Adegan Video

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-040` |
| **Modul / Fitur** | Learning Path — Transkrip & Adegan |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pilihan judul adegan pada bagian Transkrip & Adegan dapat mengarahkan pemutaran video ke bagian waktu yang sesuai. |
| **Preconditions** | - User sudah berada di halaman Tonton Video.<br>- Bagian Transkrip & Adegan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka bagian **Transkrip & Adegan**.<br>2. Amati daftar transkrip beserta informasi waktu dan judul adegan.<br>3. Klik salah satu judul adegan pada waktu tertentu.<br>4. Amati posisi pemutaran video. |
| **Expected Result** | - Transkrip menampilkan isi video berdasarkan waktu atau detik tertentu.<br>- Ketika judul adegan dipilih, video berpindah ke bagian waktu yang sesuai. |
| **Actual Result** | - Transkrip menampilkan isi video berdasarkan waktu dan judul adegan.<br>- Ketika salah satu judul adegan diklik, video berpindah ke bagian yang sesuai. |
| **Evidence** | - [TC-040](./evidence/TC-040-Tombol%20transkrip.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-041 — Memutar Ulang Video yang Selesai

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-041` |
| **Modul / Fitur** | Learning Path — Replay Video |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan video dapat diputar ulang setelah selesai ditonton. |
| **Preconditions** | - User sudah berada di halaman Tonton Video.<br>- Video sudah selesai diputar. |
| **Test Data** | - |
| **Test Steps** | 1. Putar video hingga selesai.<br>2. Amati tampilan setelah video selesai.<br>3. Klik tombol **Putar Ulang**.<br>4. Amati pemutaran video. |
| **Expected Result** | - Setelah video selesai, tersedia pilihan Putar Ulang.<br>- Ketika dipilih, video diputar kembali dari awal. |
| **Actual Result** | - Setelah video selesai, tersedia fitur Putar Ulang.<br>- Fitur tersebut dapat digunakan untuk mengulang video. |
| **Evidence** | [TC-041-putar ulang vidio.mp4](./evidence/TC-041-putar%20ulang%20vidio.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-042 — Navigasi ke Latihan Soal dari Video

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-042` |
| **Modul / Fitur** | Learning Path — Continue to Exercise |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Lanjut ke Latihan mengarahkan user ke halaman latihan soal yang relevan dengan video pembelajaran. |
| **Preconditions** | - User sudah berada di halaman Tonton Video.<br>- Video sudah diselesaikan atau tombol Lanjut ke Latihan sudah tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Amati bagian bawah halaman Tonton Video.<br>2. Klik tombol **Lanjut ke Latihan**.<br>3. Amati halaman yang terbuka. |
| **Expected Result** | - Sistem mengarahkan user ke halaman latihan soal.<br>- Latihan soal yang ditampilkan relevan dengan materi video yang telah dipelajari. |
| **Actual Result** | - Setelah tombol Lanjut ke Latihan diklik, user berpindah ke halaman latihan soal yang relevan dengan video. |
| **Evidence** | [TC-042-lanjut latihan.mp4](./evidence/TC-042-lanjut%20latihan.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-043 — Tampilan Hasil Latihan Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-043` |
| **Modul / Fitur** | Learning Path — Exercise Result |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan sistem menampilkan hasil setelah user menyelesaikan latihan soal dari video pembelajaran. |
| **Preconditions** | - User sudah menyelesaikan latihan soal yang berasal dari video pembelajaran. |
| **Test Data** | - |
| **Test Steps** | 1. Masuk ke halaman latihan soal melalui tombol Lanjut ke Latihan.<br>2. Kerjakan soal hingga selesai.<br>3. Amati halaman hasil latihan. |
| **Expected Result** | - Sistem menampilkan hasil pengerjaan latihan.<br>- Informasi hasil mencakup XP yang diperoleh, akurasi jawaban, combo, dan Cakar. |
| **Actual Result** | - Setelah latihan selesai, sistem menampilkan hasil berupa:<br>- Jumlah XP yang diperoleh.<br>- Akurasi jawaban.<br>- Combo.<br>- Cakar sebagai indikator pencapaian yang ditampilkan menyerupai bintang. |
| **Evidence** | [TC-043-tampilan hasil latihan.jpg](./evidence/TC-043-tampilan%20hasil%20latihan.jpg) |
| **Notes** | Nilai XP, akurasi, combo, dan Cakar mengikuti hasil pengerjaan user. |
| **Status** | `Pass` |

---

### TC-044 — Navigasi Latihan Ulang Berdasarkan Topik

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-044` |
| **Modul / Fitur** | Learning Path — Review Topic Drill Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat membuka latihan ulang berdasarkan topik yang perlu dipelajari kembali. |
| **Preconditions** | - User sudah menyelesaikan latihan soal.<br>- Halaman hasil latihan menampilkan bagian topik yang perlu diulang. |
| **Test Data** | - |
| **Test Steps** | 1. Amati bagian topik yang perlu diulang pada halaman hasil latihan.<br>2. Klik pilihan **Latihan** pada salah satu topik.<br>3. Amati halaman yang terbuka. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Drill.<br>- Topik latihan sesuai dengan topik yang perlu diulang. |
| **Actual Result** | - Ketika pilihan Latihan diklik, user berpindah ke halaman Drill sesuai topik yang perlu diulang. |
| **Evidence** | [TC-044-tombol ulangi lesson.mp4](./evidence/TC-044-tombol%20ulangi%20lesson.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-045 — Pilihan Lanjut dan Ulangi Setelah Hasil Latihan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-045` |
| **Modul / Fitur** | Learning Path — Exercise Result Action |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman hasil latihan menyediakan pilihan untuk melanjutkan atau mengulangi latihan. |
| **Preconditions** | - User sudah menyelesaikan latihan soal.<br>- Halaman hasil latihan ditampilkan. |
| **Test Data** | - |
| **Test Steps** | 1. Amati bagian bawah halaman hasil latihan.<br>2. Identifikasi pilihan tindakan yang tersedia.<br>3. Klik pilihan **Lanjut** dan amati halaman berikutnya.<br>4. Kembali ke halaman hasil latihan.<br>5. Klik pilihan **Ulangi** dan amati halaman berikutnya. |
| **Expected Result** | - Tersedia pilihan Lanjut dan Ulangi.<br>- Masing-masing pilihan menjalankan tindakan sesuai fungsinya. |
| **Actual Result** | - Halaman hasil latihan menampilkan dua pilihan, yaitu Lanjut dan Ulangi. |
| **Evidence** | [TC-045-tombol selesai.mp4](./evidence/TC-045-tombol%20selesai.mp4)<br>[TC-045-tombol ulangi lesson.mp4](./evidence/TC-045-tombol%20ulangi%20lesson.mp4) |
| **Notes** | Perilaku setelah masing-masing tombol diklik masih perlu diuji secara terpisah. |
| **Status** | `In Progress` |

---

### TC-046 — Locked Mission Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-046` |
| **Modul / Fitur** | Homepage / Learning Path — Locked Mission Popup |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan sistem menampilkan popup ketika user memilih misi yang belum terbuka karena misi sebelumnya belum diselesaikan. |
| **Preconditions** | - User sudah login.<br>- Terdapat misi yang belum terbuka pada Learning Path.<br>- Misi sebelumnya belum diselesaikan. |
| **Test Data** | - Misi sebelumnya: Rata-rata & jumlah data.<br>- Misi terkunci: Latihan 3 – Data diganti. |
| **Test Steps** | 1. Buka halaman Learning Path.<br>2. Cari misi yang masih terkunci, yaitu Latihan 3 – Data diganti.<br>3. Klik misi tersebut.<br>4. Amati popup yang muncul. |
| **Expected Result** | - Sistem menampilkan popup dengan informasi bahwa misi belum terbuka.<br>- Popup memberikan informasi bahwa misi hari ini harus dikerjakan secara berurutan.<br>- Sistem menginformasikan bahwa user perlu menyelesaikan misi Rata-rata & jumlah data terlebih dahulu. |
| **Actual Result** | - Ketika misi terkunci diklik, muncul popup bertuliskan **Belum Terbuka**.<br>- Popup menjelaskan bahwa misi hari ini harus dikerjakan secara berurutan dan user perlu menyelesaikan Rata-rata & jumlah data terlebih dahulu agar Latihan 3 – Data diganti terbuka.<br>- Terdapat dua pilihan, yaitu **Lanjut** dan **Tutup**. |
| **Evidence** | [TC-046-misi terkunci.mp4](./evidence/TC-046-misi%20terkunci.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-047 — Locked Mission – Lanjut Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-047` |
| **Modul / Fitur** | Homepage / Learning Path — Locked Mission – Lanjut Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Lanjut pada popup misi terkunci mengarahkan user ke misi sebelumnya yang harus diselesaikan. |
| **Preconditions** | - User sudah login.<br>- Popup Belum Terbuka sedang ditampilkan.<br>- Misi sebelumnya belum diselesaikan. |
| **Test Data** | - |
| **Test Steps** | 1. Klik misi yang masih terkunci.<br>2. Pada popup Belum Terbuka, klik tombol **Lanjut**.<br>3. Amati halaman yang ditampilkan. |
| **Expected Result** | - Sistem mengarahkan user ke halaman misi sebelumnya yang harus diselesaikan terlebih dahulu. |
| **Actual Result** | - Setelah tombol Lanjut diklik, user diarahkan ke halaman misi Rata-rata & jumlah data. |
| **Evidence** | [TC-047-lanjut pada misi terkunci.mp4](./evidence/TC-047-lanjut%20pada%20misi%20terkunci.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-048 — Locked Mission – Tutup Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-048` |
| **Modul / Fitur** | Homepage / Learning Path — Locked Mission – Tutup Popup |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Low` |
| **Test Scenario** | Memastikan tombol Tutup dapat menutup popup misi terkunci. |
| **Preconditions** | - User sudah login.<br>- Popup Belum Terbuka sedang ditampilkan. |
| **Test Data** | - |
| **Test Steps** | 1. Klik salah satu misi yang masih terkunci.<br>2. Pada popup Belum Terbuka, klik tombol **Tutup**.<br>3. Amati tampilan halaman. |
| **Expected Result** | - Popup tertutup.<br>- User kembali melihat halaman Learning Path. |
| **Actual Result** | - Setelah tombol Tutup diklik, popup tertutup. |
| **Evidence** | [TC-048-tutup pada misi terkunci.mp4](./evidence/TC-048-tutup%20pada%20misi%20terkunci.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-049 — Floating Button – Lanjut Belajar

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-049` |
| **Modul / Fitur** | Homepage — Floating Button – Lanjut Belajar |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Lanjut Belajar muncul saat user melakukan scroll ke bawah dan dapat mengarahkan tampilan kembali ke bagian Learning Path misi hari ini. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Homepage. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Lakukan scroll ke bawah hingga bagian Learning Path tidak lagi terlihat pada layar.<br>3. Amati apakah tombol **Lanjut Belajar** muncul.<br>4. Klik tombol Lanjut Belajar.<br>5. Amati posisi halaman setelah tombol diklik. |
| **Expected Result** | - Tombol Lanjut Belajar muncul ketika user melakukan scroll ke bawah.<br>- Ketika tombol diklik, halaman melakukan scroll otomatis menuju bagian Learning Path yang menampilkan misi hari ini. |
| **Actual Result** | - Setelah user melakukan scroll ke bawah, tombol Lanjut Belajar muncul.<br>- Ketika tombol diklik, halaman otomatis melakukan scroll kembali ke bagian Learning Path pada misi hari ini. |
| **Evidence** | [TC-049-lanjut belajar scroll.mp4](./evidence/TC-049-lanjut%20belajar%20scroll.mp4) |
| **Notes** | Tombol berfungsi sebagai shortcut untuk memudahkan user kembali ke bagian misi hari ini tanpa harus melakukan scroll secara manual. |
| **Status** | `Pass` |

---

### TC-050 — Tanya Oyen Navigation

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-050` |
| **Modul / Fitur** | Homepage — Tanya Oyen Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Tanya Oyen mengarahkan user ke halaman Tutor Oyen AI. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Homepage.<br>- Izin AI belum diatur. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Klik fitur **Tanya Oyen**.<br>3. Amati halaman yang ditampilkan. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Tutor Oyen AI. |
| **Actual Result** | - Setelah fitur Tanya Oyen diklik, user diarahkan ke halaman Tutor Oyen AI.<br>- Karena izin AI belum diatur, tersedia tombol **Atur Izin AI** pada bagian bawah halaman. |
| **Evidence** | [TC-050-fitur tanya oyen.mp4](./evidence/TC-050-fitur%20tanya%20oyen.mp4) |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-051 — AI Permission Popup

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-051` |
| **Modul / Fitur** | Tutor Oyen AI — AI Permission Popup |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Atur Izin AI menampilkan popup penjelasan mengenai penggunaan data oleh fitur AI. |
| **Preconditions** | - User berada di halaman Tutor Oyen AI.<br>- Izin AI belum disetujui. |
| **Test Data** | - |
| **Test Steps** | 1. Klik tombol **Atur Izin AI**.<br>2. Amati popup yang ditampilkan.<br>3. Periksa informasi mengenai data yang dikirim dan tidak dikirim. |
| **Expected Result** | - Sistem menampilkan popup penjelasan izin AI.<br>- Popup memberikan informasi mengenai data yang dikirim dan data yang tidak dikirim.<br>- Tersedia pilihan Setuju dan Nanti Dulu. |
| **Actual Result** | - Setelah tombol Atur Izin AI diklik, muncul popup berisi penjelasan mengenai data yang dikirim dan tidak dikirim.<br>- Terdapat pilihan **Setuju** dan **Nanti Dulu**. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-052 — AI Permission Action

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-052` |
| **Modul / Fitur** | Tutor Oyen AI — AI Permission Action |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan sistem memberikan respons sesuai pilihan user pada popup izin AI. |
| **Preconditions** | - Popup pengaturan izin AI sedang ditampilkan. |
| **Test Data** | - |
| **Test Steps** | 1. Klik tombol Atur Izin AI.<br>2. Pilih **Nanti Dulu**.<br>3. Amati perubahan tampilan.<br>4. Buka kembali popup pengaturan izin AI.<br>5. Pilih **Setuju**.<br>6. Amati perubahan halaman Tutor Oyen AI. |
| **Expected Result** | - Ketika Nanti Dulu dipilih, popup tertutup.<br>- Ketika Setuju dipilih, sistem menerima persetujuan user dan menampilkan halaman Tutor Oyen AI dalam bentuk room chat. |
| **Actual Result** | - Ketika Nanti Dulu diklik, popup menghilang.<br>- Ketika Setuju diklik, halaman Tutor Oyen AI berubah menjadi tampilan seperti room chat dengan Tutor Oyen. |
| **Evidence** | - |
| **Notes** | Pengujian ini mencakup respons kedua pilihan pada popup. Detail fungsi room chat akan didokumentasikan pada test case berikutnya. |
| **Status** | `Pass` |


---

### TC-151 — Navigasi Latihan Ulang Berdasarkan Rekomendasi Topik

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-151` |
| **Modul / Fitur** | Learning Path — Recommended Topic – Drill Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan sistem menampilkan rekomendasi topik yang perlu dipelajari kembali ketika user melakukan kesalahan pada latihan soal, serta dapat membuka latihan berdasarkan topik tersebut. |
| **Preconditions** | - User sudah masuk ke halaman Learning Path.<br>- User mengerjakan latihan soal dan terdapat minimal satu jawaban yang salah.<br>- Halaman hasil latihan menampilkan rekomendasi materi dan pilihan Latihan pada topik yang perlu diperkuat. |
| **Test Data** | - |
| **Test Steps** | 1. Buka salah satu latihan soal pada Learning Path.<br>2. Kerjakan soal dengan memberikan minimal satu jawaban yang salah.<br>3. Selesaikan latihan soal hingga halaman hasil ditampilkan.<br>4. Amati bagian rekomendasi materi atau topik yang perlu dipelajari kembali.<br>5. Klik pilihan **Latihan** pada salah satu topik yang direkomendasikan.<br>6. Amati halaman yang terbuka. |
| **Expected Result** | - Sistem menampilkan rekomendasi materi atau topik yang perlu dipelajari kembali ketika terdapat jawaban yang salah.<br>- Pilihan **Latihan** tersedia pada topik yang direkomendasikan.<br>- Sistem mengarahkan user ke halaman Drill sesuai dengan topik yang dipilih. |
| **Actual Result** | - Sistem menampilkan rekomendasi materi dan topik yang perlu dipelajari kembali setelah user melakukan kesalahan pada latihan soal.<br>- Ketika pilihan Latihan diklik, user berpindah ke halaman Drill sesuai topik yang direkomendasikan. |
| **Evidence** | [TC-151](./evidence/TC-151-fitur%20latihan%20rekomendasi%20topik.mp4) |
| **Notes** | Fitur rekomendasi topik tidak muncul apabila seluruh soal dijawab dengan benar. |
| **Status** | `Pass` |

---

### TC-152 — Menampilkan Pengaturan Izin AI pada Tanya Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-152` |
| **Modul / Fitur** | Homepage — Tanya Oyen – AI Permission Request |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan sistem menampilkan pengaturan izin AI ketika user belum memberikan izin untuk menggunakan AI Oyen. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Homepage.<br>- Izin AI belum diberikan atau belum diatur. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Homepage.<br>2. Klik fitur **Tanya Oyen**.<br>3. Amati halaman yang ditampilkan.<br>4. Identifikasi tombol **Atur Izin AI**. |
| **Expected Result** | - Sistem tidak langsung mengarahkan user ke Room Chat.<br>- Sistem menampilkan halaman Tutor Oyen AI dengan tombol **Atur Izin AI**.<br>- User dapat mengakses pengaturan izin AI melalui tombol tersebut. |
| **Actual Result** | - Setelah fitur Tanya Oyen diklik, sistem menampilkan halaman Tutor Oyen AI.<br>- Tersedia tombol **Atur Izin AI** pada bagian bawah halaman. |
| **Evidence** | - |
| **Notes** | Pengaturan izin AI diperlukan sebelum user dapat menggunakan fitur Room Chat AI Oyen. |
| **Status** | `Pass` |

---

## Bagian 5 — Modul Insight & PTN Insight

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN (`ai.oyentembusptn.app`) |
| **Modul Pengujian** | Insight & PTN Insight (`TC-053 s.d. TC-122`) |
| **Cakupan Sub-Fitur** | Performa Saya & Oyen Insight (Rekomendasi Topik, Ringkasan, Peta Penguasaan, Laporan Mingguan, Grafik Tryout, Prediksi Skor), Jurnal Soal & Bookmark, Riwayat Aktivitas, Leaderboard & Liga, serta PTN Insight (Tes Minat Bakat, Kampus Impian, Campus Predictor, SNBP & Rapor) |
| **Pendekatan Pengujian** | Manual Black Box Testing (Functional, UI, Navigation & Exploratory) |
| **Total Test Case** | **70 Test Case** (`52 Positive` \| `2 UI Testing` \| `14 Functional Testing` \| `2 Navigation Testing`) — Prioritas: `41 Medium` \| `29 High` |
| **Progres Eksekusi** | **69 Pass** \| **1 Not Run** |
| **Status Dokumen** | Consolidated Single-File Documentation |

---

## 5.1 Ringkasan Daftar Test Case (Test Suite Matrix)

| TC ID | Sub-Modul | Fitur | Skenario Pengujian | Tipe | Prioritas | Status | Last Executed | Tester | Defect Ref |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-053` | Insight | Performa – Rekomendasi Topik | Memeriksa tampilan rekomendasi topik berdasarkan performa user. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-054` | Insight | Navigasi Latih Topik Ini | Memastikan tombol Latih Topik Ini membuka drill sesuai topik rekomendasi. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-055` | Insight | Navigasi Bahas dengan Tutor Oyen | Memastikan tombol Bahas dengan Tutor Oyen membuka halaman Tutor Oyen AI. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-056` | Insight | Performa – Ringkasan Performa | Memastikan ringkasan performa ditampilkan pada halaman Performa. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-057` | Insight | Performa – Filter Rentang Waktu | Memastikan user dapat memilih rentang waktu 7 hari, 30 hari, dan Semua pada Ringkasan Performa. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-058` | Insight | Performa – Grafik Akurasi Interaktif | Memastikan titik pada grafik akurasi dapat dipilih untuk melihat persentase pada waktu tertentu. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-059` | Insight | Performa – Peta Penguasaan Materi | Memeriksa tampilan peta penguasaan materi pada subtes dengan data yang belum cukup dan subtes yang sudah memiliki data. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-060` | Insight | Performa – Detail Unit Subtes | Memastikan kartu subtes membuka halaman unit yang sesuai. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-061` | Insight | Performa – Lihat Materi dari Peta Penguasaan | Memastikan tombol Lihat Materi membuka materi sesuai topik yang dipilih. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-062` | Insight | Performa – Latihan Soal dari Peta Penguasaan | Memastikan tombol Latihan Soal membuka drill sesuai topik. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-063` | Insight | Performa – Topik yang Perlu Diperkuat | Memeriksa informasi topik yang perlu diperkuat pada halaman Performa Saya. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-064` | Oyen Insight | Topik yang Perlu Diperkuat – Lihat Materi | Memastikan tombol Lihat Materi membuka materi sesuai topik pada kartu. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-065` | Oyen Insight | Topik yang Perlu Diperkuat – Latihan Soal | Memastikan tombol Latihan Soal membuka latihan untuk topik yang dipilih. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-066` | Oyen Insight | Filter 7 Hari, 30 Hari, dan Semua | Memastikan pengguna dapat mengganti periode dan memeriksa tampilan data penguasaan pada setiap periode. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-067` | Oyen Insight | Mulai Latihan | Memastikan tombol Mulai Latihan mengarahkan pengguna ke halaman Exercise. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-068` | Oyen Insight | Free Account – Insight Preview | Memastikan akun Free menampilkan pratinjau Oyen Insight dengan bagian temuan yang terkunci. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-069` | Oyen Insight | Yang Kamu Dapat di Oyen Insight | Memastikan informasi manfaat Oyen Insight dan tombol akses Premium ditampilkan pada akun Free. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-070` | Oyen Insight | Buka Oyen Insight – Premium Access | Memastikan tombol Buka Oyen Insight mengarahkan akun Free ke halaman Premium. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-071` | Performa Saya | Laporan Mingguan Oyen | Memastikan laporan mingguan menampilkan ringkasan aktivitas belajar dan rekomendasi topik minggu depan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-072` | Performa Saya | Topik untuk Minggu Depan – Buka | Memastikan tombol Buka mengarahkan pengguna ke unit dan subtest yang sesuai dengan rekomendasi. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-073` | Performa Saya | Grafik Perkembangan dari Tryout | Memastikan grafik perkembangan tryout dan pilihan kategori subtest ditampilkan meskipun pengguna belum memiliki riwayat tryout. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-074` | Performa Saya | Grafik Perkembangan dari Tryout | Memastikan grafik perkembangan menampilkan data hasil tryout setelah pengguna menyelesaikan tryout. | Positive | Medium | `Not Run` | `-` | `-` | - |
| `TC-075` | Performa Saya | Prediksi Skor UTBK – Strategi Kampus | Memastikan tombol Strategi Kampus mengarahkan pengguna ke halaman PTN Insight. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-076` | Performa Saya | Jurnal Soal | Memastikan tombol Jurnal Soal mengarahkan pengguna ke halaman Jurnal Soal. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-077` | Jurnal Soal | Kategori Riwayat Pengerjaan Soal | Memastikan halaman Jurnal Soal menampilkan kategori soal berdasarkan status pengerjaan. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-078` | Jurnal Soal | Markbook / Tandai Soal | Memastikan pengguna dapat menandai soal dan jumlah pada kategori Ditandai bertambah. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-079` | Jurnal Soal | Hapus Markbook / Batal Tandai Soal | Memastikan pengguna dapat menghapus tanda pada soal dan jumlah kategori Ditandai berkurang. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-080` | Insight | Riwayat – Kategori Aktivitas | Memastikan halaman Riwayat menampilkan seluruh kategori aktivitas yang tersedia. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-081` | Insight | Riwayat – Filter Periode | Memastikan halaman Riwayat menyediakan pilihan filter berdasarkan periode waktu. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-082` | Insight | Riwayat – Clash | Memastikan kategori Clash menampilkan informasi ketika pengguna belum memiliki riwayat pertandingan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-083` | Insight | Riwayat – Main Clash | Memastikan tombol Main Clash mengarahkan pengguna ke halaman Clash. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-084` | Insight | Riwayat – Pawplay | Memastikan kategori Pawplay menampilkan informasi ketika pengguna belum memiliki riwayat sesi Pawplay. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-085` | Insight | Riwayat – Mulai Pawplay | Memastikan tombol Mulai Pawplay mengarahkan pengguna ke halaman Pawplay. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-086` | Insight | Riwayat – Mini Tryout | Memastikan kategori Mini Tryout menampilkan informasi ketika pengguna belum memiliki riwayat pengerjaan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-087` | Insight | Riwayat – Kerjakan Mini Tryout | Memastikan tombol Kerjakan Mini Tryout mengarahkan pengguna ke halaman Mini Tryout pada menu Exercise. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-088` | Insight | Riwayat – Tryout | Memastikan kategori Tryout menampilkan informasi ketika pengguna belum memiliki riwayat pengerjaan tryout. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-089` | Insight | Riwayat – Lihat Tryout | Memastikan tombol Lihat Tryout mengarahkan pengguna ke halaman TO Akbar. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-090` | Insight | Leaderboard – Ringkasan Liga Minggu Ini | Memastikan halaman Insight menampilkan ringkasan liga dan XP pengguna selama minggu berjalan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-091` | Insight | Leaderboard – Buka Liga | Memastikan tombol Buka Liga mengarahkan pengguna ke halaman Leaderboard. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-092` | Insight | Leaderboard – Informasi Liga | Memastikan halaman Leaderboard menampilkan informasi liga, level, XP, peringkat, dan waktu berakhirnya liga. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-093` | Insight | Leaderboard – Top 50 Liga | Memastikan halaman Leaderboard menampilkan daftar pemain berdasarkan peringkat, level, dan XP. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-094` | Insight | Leaderboard – Tingkatan Liga | Memastikan tombol Tingkatan Liga mengarahkan pengguna ke halaman informasi tingkatan liga. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-095` | Insight | Leaderboard – Daftar Tingkatan Liga | Memastikan halaman Tingkatan Liga menampilkan seluruh tingkatan liga yang tersedia. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-096` | Insight | Leaderboard – Status Tingkatan Liga | Memastikan tingkatan liga yang belum dapat diakses ditampilkan dengan status terkunci. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-097` | Insight | Leaderboard – Informasi Promosi dan Degradasi Liga | Memastikan halaman Tingkatan Liga menampilkan informasi mengenai ketentuan kenaikan dan penurunan liga. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-098` | Insight | Leaderboard – Global | Memastikan kategori Global menampilkan pilihan akses Premium dan akses gratis untuk melihat liga. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-099` | Insight | Leaderboard – Global Premium Access | Memastikan tombol Buka dengan Premium mengarahkan pengguna ke halaman Premium. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-100` | Insight | Leaderboard – Global Free Access | Memastikan tombol Lihat Liga, Gratis mengarahkan pengguna ke halaman liga. | Positive | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-101` | Insight | Leaderboard – Sekolah | Memastikan kategori Sekolah menampilkan pilihan akses Premium dan akses gratis. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-102` | Insight | Leaderboard – Clash | Memastikan halaman Leaderboard Clash menampilkan peringkat duel Clash dan informasi aturan peringkat. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-103` | Insight | Leaderboard – Tryout | Memastikan kategori Tryout menampilkan pilihan akses Premium dan akses gratis. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-104` | Insight | Leaderboard – Pawplay | Memastikan kategori Pawplay menampilkan pilihan akses Premium dan akses gratis. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-105` | Insight | PTN Insight | Memastikan halaman PTN Insight menampilkan tiga kategori utama dan fitur Tes Minat Bakat. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-106` | Insight | PTN Insight – Tes Minat Bakat | Memastikan tombol Mulai pada fitur Tes Minat Bakat mengarahkan pengguna ke halaman informasi sebelum tes dimulai. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-107` | Insight | PTN Insight – Tes Minat Bakat | Memastikan pengguna dapat mengerjakan pertanyaan Tes Minat Bakat dan berpindah soal melalui pilihan jawaban maupun tombol navigasi. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-108` | Insight | PTN Insight – Hasil Tes Minat Bakat | Memastikan sistem menampilkan hasil Tes Minat Bakat setelah seluruh pertanyaan selesai dijawab. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-109` | Insight | PTN Insight – Bagikan Hasil Tes Minat Bakat | Memastikan fitur Bagikan Hasil dapat digunakan untuk membagikan hasil Tes Minat Bakat. | Functional Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-110` | Insight | PTN Insight – Ulangi Tes Minat Bakat | Memastikan pengguna dapat mengulangi Tes Minat Bakat melalui tombol Ulangi Tes. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-111` | Insight | PTN Insight – Gambaran Minat dan Rekomendasi Bidang Studi | Memastikan hasil Tes Minat Bakat menampilkan gambaran minat pengguna beserta rekomendasi bidang studi yang sesuai. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-112` | Insight | PTN Insight – Simpan Rekomendasi Jurusan | Memastikan rekomendasi jurusan dari hasil Tes Minat Bakat dapat disimpan ke Tujuan Kampus. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-113` | Insight | PTN Insight – Kategori Jurusan | Memastikan kategori Jurusan menampilkan rekomendasi jurusan setelah pengguna menyelesaikan Tes Minat Bakat. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-114` | Insight | PTN Insight – Status Tes Minat Bakat | Memastikan label tombol Tes Minat Bakat berubah setelah pengguna menyelesaikan tes. | Functional Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-115` | Insight | PTN Insight – Kampus Impian | Memastikan pengguna dapat menambahkan pilihan kampus impian beserta jurusan dan target skor. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-116` | Insight | PTN Insight – Hapus Pilihan Kampus | Memastikan pengguna dapat menghapus pilihan kampus impian yang telah ditambahkan. | Functional Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-117` | Insight | PTN Insight – Form Kampus Impian | Memastikan form penambahan kampus impian menyediakan tombol Batal dan Simpan serta tombol Batal dapat membatalkan aksi penambahan pilihan. | Functional Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-118` | Insight | PTN Insight – Oyen Campus Predictor | Memastikan tombol Oyen Campus Predictor mengarahkan pengguna ke halaman Campus Predictor. | Navigation Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-119` | Insight | PTN Insight – SNBP | Memastikan kategori SNBP menyediakan form pengisian prestasi dengan pilihan kategori dan tingkat prestasi. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-120` | Insight | PTN Insight – Isi Nilai Rapor | Memastikan tombol Isi Nilai Rapor mengarahkan pengguna ke halaman Rapor SNBP. | Navigation Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-121` | Insight | PTN Insight – Rapor SNBP | Memastikan pengguna dapat menambahkan mata pelajaran, mengisi nilai rapor, dan menghapus mata pelajaran pada halaman Rapor SNBP. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-122` | Insight | PTN Insight – Rekomendasi Persiapan SNBP | Memastikan sistem menampilkan rekomendasi persiapan SNBP berdasarkan nilai rapor yang telah diisi pengguna. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-153` | Insight | Bahas dengan Tutor Oyen – Free Account Restriction | Memastikan akun Free dialihkan ke halaman Premium ketika mencoba menggunakan fitur Bahas dengan Tutor Oyen. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |

---

## 5.2 Detail Test Case — Insight & PTN Insight

---

### TC-053 — Performa – Rekomendasi Topik

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-053` |
| **Modul / Fitur** | Insight — Performa – Rekomendasi Topik |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memeriksa tampilan rekomendasi topik berdasarkan performa user. |
| **Preconditions** | User sudah login dan memiliki riwayat pengerjaan soal. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight.<br>2. Pilih tab Performa.<br>3. Amati keterangan rekomendasi topik di bagian atas. |
| **Expected Result** | Sistem menampilkan akurasi, mata pelajaran yang perlu diperkuat, dan rekomendasi topik berikutnya sesuai performa user. |
| **Actual Result** | Keterangan menampilkan akurasi 63%, menyebut Literasi Bahasa Inggris sebagai bagian yang perlu diperkuat, dan merekomendasikan Connectors. Tersedia pilihan **Latih Topik Ini** dan **Bahas dengan Tutor Oyen**. |
| **Evidence** | - |
| **Notes** | Tampilan sudah teramati pada satu akun. Kesesuaian rekomendasi dengan riwayat akun lain belum diuji. |
| **Status** | `Pass` |

---

### TC-054 — Navigasi Latih Topik Ini

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-054` |
| **Modul / Fitur** | Insight — Navigasi Latih Topik Ini |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Latih Topik Ini membuka drill sesuai topik rekomendasi. |
| **Preconditions** | User berada di Insight → Performa dan rekomendasi topik tersedia. |
| **Test Data** | Literasi Bahasa Inggris (LBE) – Connectors. |
| **Test Steps** | 1. Klik **Latih Topik Ini** pada bagian rekomendasi.<br>2. Periksa halaman dan topik yang terbuka. |
| **Expected Result** | Sistem membuka halaman drill sesuai topik yang direkomendasikan. |
| **Actual Result** | User diarahkan ke halaman drill LBE yang menampilkan soal beserta jawaban untuk topik Connectors. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-055 — Navigasi Bahas dengan Tutor Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-055` |
| **Modul / Fitur** | Insight — Navigasi Bahas dengan Tutor Oyen |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Bahas dengan Tutor Oyen membuka halaman Tutor Oyen AI. |
| **Preconditions** | User berada di Insight → Performa dan rekomendasi topik tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Klik **Bahas dengan Tutor Oyen**.<br>2. Amati halaman yang terbuka. |
| **Expected Result** | Sistem mengarahkan user ke halaman Tutor Oyen AI. |
| **Actual Result** | Setelah tombol diklik, user diarahkan ke halaman Tutor Oyen AI. |
| **Evidence** | - |
| **Notes** | TC ini belum mencakup apakah topik Connectors otomatis terbawa ke chat. |
| **Status** | `Pass` |

---

### TC-056 — Performa – Ringkasan Performa

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-056` |
| **Modul / Fitur** | Insight — Performa – Ringkasan Performa |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan ringkasan performa ditampilkan pada halaman Performa. |
| **Preconditions** | - User sudah login dan memiliki riwayat pengerjaan soal. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight → Performa.<br>2. Scroll ke bagian Ringkasan Performa.<br>3. Amati informasi yang ditampilkan. |
| **Expected Result** | Ringkasan menampilkan akurasi, jumlah soal dikerjakan, rata-rata waktu per soal, penguasaan materi, dan grafik akurasi. |
| **Actual Result** | Pada akun yang diuji, ringkasan menampilkan akurasi 63%, 118 soal dikerjakan, rata-rata 9 detik per soal, dan penguasaan materi 53%, beserta grafik akurasi. |
| **Evidence** | - |
| **Notes** | Angka merupakan data akun saat pengujian, bukan nilai tetap untuk semua user. |
| **Status** | `Pass` |

---

### TC-057 — Performa – Filter Rentang Waktu

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-057` |
| **Modul / Fitur** | Insight — Performa – Filter Rentang Waktu |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat memilih rentang waktu 7 hari, 30 hari, dan Semua pada Ringkasan Performa. |
| **Preconditions** | - User sudah berada di bagian Ringkasan Performa.<br>- User memiliki riwayat pengerjaan soal. |
| **Test Data** | 7 hari, 30 hari, Semua. |
| **Test Steps** | 1. Pilih **7 hari** dan amati ringkasan serta grafik.<br>2. Pilih **30 hari** dan amati perubahan tampilan.<br>3. Pilih **Semua** dan amati perubahan tampilan. |
| **Expected Result** | Pilihan aktif berubah sesuai filter yang dipilih. Ringkasan dan grafik menampilkan data sesuai rentang waktu tersebut. |
| **Actual Result** | Ketiga pilihan dapat dipilih. Pada 7 hari dan 30 hari, grafik menampilkan akurasi per hari latihan. Pada Semua, grafik menampilkan akurasi per minggu. Angka ringkasan yang terlihat pada rekaman tetap sama. |
| **Evidence** | - |
| **Notes** | PASS untuk interaksi filter dan perubahan tampilan grafik. Ketepatan perhitungan data setiap rentang belum diverifikasi. |
| **Status** | `Pass` |

---

### TC-058 — Performa – Grafik Akurasi Interaktif

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-058` |
| **Modul / Fitur** | Insight — Performa – Grafik Akurasi Interaktif |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan titik pada grafik akurasi dapat dipilih untuk melihat persentase pada waktu tertentu. |
| **Preconditions** | - User berada di Ringkasan Performa.<br>- Grafik akurasi memiliki titik data. |
| **Test Data** | - |
| **Test Steps** | 1. Amati grafik akurasi.<br>2. Pilih salah satu titik pada grafik.<br>3. Amati persentase yang muncul.<br>4. Pilih titik lainnya. |
| **Expected Result** | Persentase akurasi muncul pada titik yang dipilih dan berubah sesuai titik data yang dipilih. |
| **Actual Result** | Pada rekaman, label persentase terlihat pada titik grafik yang aktif, termasuk 54% pada 24 Desember dan 64% pada 17 Desember di tampilan Semua. |
| **Evidence** | - |
| **Notes** | Nilai persentase mengikuti data akun dan rentang waktu yang dipilih. |
| **Status** | `Pass` |

---

### TC-059 — Performa – Peta Penguasaan Materi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-059` |
| **Modul / Fitur** | Insight — Performa – Peta Penguasaan Materi |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memeriksa tampilan peta penguasaan materi pada subtes dengan data yang belum cukup dan subtes yang sudah memiliki data. |
| **Preconditions** | User sudah login dan berada di Insight → Performa. |
| **Test Data** | - |
| **Test Steps** | 1. Scroll ke bagian Peta Penguasaan Materi.<br>2. Amati kartu subtes yang belum memiliki cukup data.<br>3. Amati kartu Pengetahuan Kuantitatif yang sudah menampilkan persentase penguasaan.<br>4. Buka detail kartu subtes. |
| **Expected Result** | Kartu menampilkan informasi penguasaan sesuai data yang tersedia. Jika data belum cukup, sistem menampilkan keterangannya. |
| **Actual Result** | Beberapa subtes menampilkan keterangan belum cukup soal atau belum ada data. Pengetahuan Kuantitatif menampilkan penguasaan 67%. Detail kartu juga memuat kompetensi terkuat, terlemah, dan rata-rata waktu jika datanya tersedia. |
| **Evidence** | - |
| **Notes** | Persentase mengikuti data akun saat pengujian. |
| **Status** | `Pass` |

---

### TC-060 — Performa – Detail Unit Subtes

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-060` |
| **Modul / Fitur** | Insight — Performa – Detail Unit Subtes |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kartu subtes membuka halaman unit yang sesuai. |
| **Preconditions** | User berada di Peta Penguasaan Materi. |
| **Test Data** | - |
| **Test Steps** | 1. Klik kartu Penalaran Umum.<br>2. Periksa judul halaman dan daftar topik.<br>3. Kembali ke Performa Saya.<br>4. Klik kartu Pengetahuan Kuantitatif.<br>5. Periksa judul halaman dan daftar topik. |
| **Expected Result** | Sistem membuka halaman unit sesuai subtes yang dipilih dan menampilkan topik terkait. |
| **Actual Result** | Penalaran Umum membuka Unit PU dengan topik “Semua, sebagian, tidak ada”. Pengetahuan Kuantitatif membuka Unit PK dengan topik “Sifat bilangan, FPB & KPK”. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-061 — Performa – Lihat Materi dari Peta Penguasaan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-061` |
| **Modul / Fitur** | Insight — Performa – Lihat Materi dari Peta Penguasaan |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Lihat Materi membuka materi sesuai topik yang dipilih. |
| **Preconditions** | User berada di halaman Unit PU atau Unit PK. |
| **Test Data** | - |
| **Test Steps** | 1. Pilih topik pada halaman unit.<br>2. Klik **Lihat Materi**.<br>3. Periksa judul dan isi materi. |
| **Expected Result** | Materi yang terbuka sesuai dengan topik yang dipilih. |
| **Actual Result** | Pada rekaman, halaman materi menampilkan topik “Semua, sebagian, tidak ada” dan “Sifat bilangan, FPB & KPK”, beserta penjelasan masing-masing. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-062 — Performa – Latihan Soal dari Peta Penguasaan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-062` |
| **Modul / Fitur** | Insight — Performa – Latihan Soal dari Peta Penguasaan |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Latihan Soal membuka drill sesuai topik. |
| **Preconditions** | User berada di halaman unit subtes. |
| **Test Data** | - |
| **Test Steps** | 1. Pilih topik “Semua, sebagian, tidak ada”.<br>2. Klik **Latihan Soal**.<br>3. Periksa judul drill dan soal yang ditampilkan. |
| **Expected Result** | Sistem membuka drill PU dengan soal sesuai topik yang dipilih. |
| **Actual Result** | Halaman Drill PU terbuka dan menampilkan soal dengan pilihan jawaban. |
| **Evidence** | - |
| **Notes** | Belum mencakup pengiriman jawaban atau hasil latihan. |
| **Status** | `Pass` |

---

### TC-063 — Performa – Topik yang Perlu Diperkuat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-063` |
| **Modul / Fitur** | Insight — Performa – Topik yang Perlu Diperkuat |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memeriksa informasi topik yang perlu diperkuat pada halaman Performa Saya. |
| **Preconditions** | User memiliki riwayat pengerjaan soal. |
| **Test Data** | - |
| **Test Steps** | 1. Buka Insight → Performa.<br>2. Scroll ke bagian **Topik yang perlu diperkuat**.<br>3. Amati informasi dan tombol pada kartu topik. |
| **Expected Result** | Sistem menampilkan topik yang perlu diperkuat beserta informasi penguasaan dan pilihan untuk membuka materi atau latihan. |
| **Actual Result** | Kartu “Sifat bilangan, FPB & KPK” menampilkan informasi penguasaan, jumlah soal yang dikerjakan, akurasi, serta tombol **Lihat Materi** dan **Latihan Soal**. |
| **Evidence** | - |
| **Notes** | TC ini mencakup tampilan kartu, bukan navigasi kedua tombol dari bagian ini. |
| **Status** | `Pass` |

---

### TC-064 — Membuka Materi dari Topik yang Perlu Diperkuat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-064` |
| **Modul / Fitur** | Oyen Insight — Topik yang Perlu Diperkuat – Lihat Materi |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Lihat Materi membuka materi sesuai topik pada kartu. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Kartu Topik yang Perlu Diperkuat tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Oyen Insight.<br>2. Catat judul topik pada salah satu kartu Topik yang Perlu Diperkuat.<br>3. Klik **Lihat Materi**.<br>4. Cocokkan judul materi yang terbuka dengan judul topik pada kartu. |
| **Expected Result** | Halaman materi terbuka dan judulnya sesuai dengan topik yang dipilih. |
| **Actual Result** | Tombol Lihat Materi membuka materi dengan judul topik yang sesuai dengan kartu. |
| **Evidence** | - |
| **Notes** | Pengujian dilakukan melalui kartu Topik yang Perlu Diperkuat, bukan melalui kartu Peta Penguasaan Materi. |
| **Status** | `Pass` |

---

### TC-065 — Membuka Latihan dari Topik yang Perlu Diperkuat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-065` |
| **Modul / Fitur** | Oyen Insight — Topik yang Perlu Diperkuat – Latihan Soal |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Latihan Soal membuka latihan untuk topik yang dipilih. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Kartu Topik yang Perlu Diperkuat tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Oyen Insight.<br>2. Pilih salah satu kartu Topik yang Perlu Diperkuat.<br>3. Klik **Latihan Soal**.<br>4. Periksa judul topik pada halaman tujuan. |
| **Expected Result** | Halaman latihan terbuka untuk topik yang sesuai dengan kartu. |
| **Actual Result** | Tombol Latihan Soal mengarah ke halaman latihan dengan topik yang sesuai. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-066 — Mengganti Filter Periode Peta Penguasaan Materi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-066` |
| **Modul / Fitur** | Oyen Insight — Filter 7 Hari, 30 Hari, dan Semua |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat mengganti periode dan memeriksa tampilan data penguasaan pada setiap periode. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Riwayat pengerjaan soal tersedia.<br>- Riwayat yang tersedia belum mencakup lebih dari 30 hari. |
| **Test Data** | - |
| **Test Steps** | 1. Buka bagian Peta Penguasaan Materi.<br>2. Pilih filter **7 Hari** dan catat data yang tampil.<br>3. Ganti ke **30 Hari**, lalu ke **Semua**.<br>4. Bandingkan data penguasaan pada ketiga pilihan. |
| **Expected Result** | Filter dapat dipilih dan data ditampilkan sesuai periode yang dipilih. Nilai dapat tetap sama jika data yang masuk ke setiap periode memang sama. |
| **Actual Result** | Ketiga filter dapat dipilih. Data penguasaan yang tampil tidak berubah. |
| **Evidence** | - |
| **Notes** | Belum dapat memastikan perbedaan perhitungan antarperiode karena riwayat belum lebih dari 30 hari. Uji ulang saat tersedia data yang lebih lama. |
| **Status** | `Pass` |

---

### TC-067 — Membuka Exercise dari Rencana Oyen Insight

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-067` |
| **Modul / Fitur** | Oyen Insight — Mulai Latihan |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Mulai Latihan mengarahkan pengguna ke halaman Exercise. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Halaman Oyen Insight menampilkan tombol Mulai Latihan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Oyen Insight.<br>2. Cari tombol **Mulai Latihan**.<br>3. Klik tombol tersebut.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Exercise untuk melanjutkan latihan. |
| **Actual Result** | Setelah tombol Mulai Latihan diklik, aplikasi berpindah ke halaman Exercise. |
| **Evidence** | - |
| **Notes** | Hasil ini memverifikasi navigasi ke Exercise, belum memverifikasi kesesuaian soal dengan rekomendasi mingguan. |
| **Status** | `Pass` |

---

### TC-068 — Tampilan Pratinjau Oyen Insight pada Akun Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-068` |
| **Modul / Fitur** | Oyen Insight — Free Account – Insight Preview |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan akun Free menampilkan pratinjau Oyen Insight dengan bagian temuan yang terkunci. |
| **Preconditions** | - Pengguna login dengan akun Free.<br>- Riwayat jawaban tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka Oyen Insight menggunakan akun Free.<br>2. Periksa bubble chat dari Oyen.<br>3. Periksa bagian **Contoh Temuan**.<br>4. Periksa status akses pada setiap kategori temuan. |
| **Expected Result** | Pratinjau menampilkan ringkasan awal dan kategori temuan, sedangkan detail yang khusus Premium tetap terkunci. |
| **Actual Result** | Bubble chat menampilkan “Oyen sudah membaca 118 jawabanmu dan menemukan beberapa hal penting.” Di bagian Contoh Temuan, seluruh kategori berikut terkunci:<br>- Kekuatan yang Oyen temukan.<br>- Area yang perlu diperbaiki.<br>- Kesalahan berulang.<br>- Langkah di rencana belajar. |
| **Evidence** | - |
| **Notes** | Jumlah 118 merupakan data pada akun yang diuji, bukan angka tetap yang harus muncul pada semua akun Free. |
| **Status** | `Pass` |

---

### TC-069 — Tampilan Informasi Manfaat Oyen Insight pada Akun Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-069` |
| **Modul / Fitur** | Oyen Insight — Yang Kamu Dapat di Oyen Insight |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan informasi manfaat Oyen Insight dan tombol akses Premium ditampilkan pada akun Free. |
| **Preconditions** | - Pengguna login dengan akun Free.<br>- Halaman pratinjau Oyen Insight terbuka. |
| **Test Data** | - |
| **Test Steps** | 1. Gulir halaman ke bawah bagian Contoh Temuan.<br>2. Cari bagian **Yang Kamu Dapat di Oyen Insight**.<br>3. Periksa informasi dan tombol yang tersedia. |
| **Expected Result** | Bagian manfaat Oyen Insight dan tombol Buka Oyen Insight ditampilkan. |
| **Actual Result** | Bagian Yang Kamu Dapat di Oyen Insight tampil di bawah Contoh Temuan, disertai tombol Buka Oyen Insight. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-070 — Navigasi ke Halaman Premium dari Oyen Insight

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-070` |
| **Modul / Fitur** | Oyen Insight — Buka Oyen Insight – Premium Access |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Buka Oyen Insight mengarahkan akun Free ke halaman Premium. |
| **Preconditions** | - Pengguna login dengan akun Free.<br>- Tombol Buka Oyen Insight tersedia pada halaman pratinjau. |
| **Test Data** | - |
| **Test Steps** | 1. Buka Oyen Insight menggunakan akun Free.<br>2. Gulir ke bagian Yang Kamu Dapat di Oyen Insight.<br>3. Klik **Buka Oyen Insight**.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Premium untuk melihat pilihan akses berlangganan. |
| **Actual Result** | Setelah tombol Buka Oyen Insight diklik, aplikasi berpindah ke halaman Premium. |
| **Evidence** | - |
| **Notes** | Pengujian hanya mencakup navigasi ke halaman Premium, bukan proses pembelian atau aktivasi. |
| **Status** | `Pass` |

---

### TC-071 — Tampilan Laporan Mingguan Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-071` |
| **Modul / Fitur** | Performa Saya — Laporan Mingguan Oyen |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan laporan mingguan menampilkan ringkasan aktivitas belajar dan rekomendasi topik minggu depan. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Riwayat aktivitas belajar tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Gulir ke bagian paling bawah halaman.<br>3. Periksa bubble chat dari Oyen pada kolom Laporan Mingguan Oyen.<br>4. Periksa informasi soal baru, hari aktif, akurasi, dan XP.<br>5. Periksa bagian Topik untuk Minggu Depan. |
| **Expected Result** | Laporan mingguan menampilkan bubble chat Oyen, ringkasan aktivitas belajar, serta rekomendasi topik untuk minggu depan. |
| **Actual Result** | Kolom Laporan Mingguan Oyen tampil di bagian bawah halaman Performa Saya. Terdapat bubble chat Oyen, informasi soal baru, hari aktif, akurasi, dan XP. Di bawahnya terdapat tiga rekomendasi topik untuk minggu depan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-072 — Membuka Unit dari Rekomendasi Topik Minggu Depan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-072` |
| **Modul / Fitur** | Performa Saya — Topik untuk Minggu Depan – Buka |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Buka mengarahkan pengguna ke unit dan subtest yang sesuai dengan rekomendasi. |
| **Preconditions** | - Pengguna login dengan akun Premium.<br>- Bagian Topik untuk Minggu Depan menampilkan rekomendasi. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Gulir ke kolom Laporan Mingguan Oyen.<br>3. Catat nama topik dan subtest pada salah satu rekomendasi.<br>4. Klik **Buka** pada rekomendasi tersebut.<br>5. Cocokkan unit dan subtest pada halaman tujuan dengan rekomendasi.<br>6. Ulangi untuk rekomendasi lainnya. |
| **Expected Result** | Tombol Buka mengarahkan pengguna ke unit dengan subtest yang sesuai dengan topik rekomendasi yang dipilih. |
| **Actual Result** | Setelah tombol Buka diklik, aplikasi berpindah ke halaman unit dengan subtest yang sesuai dengan rekomendasi. |
| **Evidence** | - |
| **Notes** | Terdapat tiga rekomendasi topik. Jika baru satu tombol yang diuji, catat rekomendasi lainnya sebagai belum diuji. |
| **Status** | `Pass` |

---

### TC-073 — Tampilan Grafik Perkembangan dari Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-073` |
| **Modul / Fitur** | Performa Saya — Grafik Perkembangan dari Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan grafik perkembangan tryout dan pilihan kategori subtest ditampilkan meskipun pengguna belum memiliki riwayat tryout. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna belum pernah mengerjakan tryout. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Cari bagian Grafik Perkembangan dari Tryout.<br>3. Periksa pilihan kategori subtest yang tersedia, seperti PU, PK, dan PM.<br>4. Periksa area grafik pada setiap kategori.<br>5. Pastikan tampilan grafik sesuai dengan kondisi akun yang belum memiliki riwayat tryout. |
| **Expected Result** | Pilihan kategori subtest tetap ditampilkan dan area grafik menunjukkan kondisi belum tersedia data karena pengguna belum pernah mengerjakan tryout. |
| **Actual Result** | Bagian Grafik Perkembangan dari Tryout menampilkan beberapa pilihan kategori berdasarkan subtest, seperti PU, PK, PM, dan lainnya. Namun, grafik belum menampilkan data karena pengguna belum pernah mengerjakan tryout. |
| **Evidence** | - |
| **Notes** | Pengujian ini hanya memverifikasi tampilan ketika belum ada data tryout. Perlu pengujian ulang setelah pengguna mengerjakan tryout untuk memastikan grafik perkembangan terisi dengan benar. |
| **Status** | `Pass` |

---

### TC-074 — Menampilkan Grafik Perkembangan Setelah Mengerjakan Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-074` |
| **Modul / Fitur** | Performa Saya — Grafik Perkembangan dari Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan grafik perkembangan menampilkan data hasil tryout setelah pengguna menyelesaikan tryout. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna telah menyelesaikan minimal satu tryout.<br>- Data hasil tryout berhasil tersimpan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Cari bagian Grafik Perkembangan dari Tryout.<br>3. Pilih salah satu kategori subtest, seperti PU, PK, atau PM.<br>4. Periksa apakah grafik menampilkan data hasil tryout.<br>5. Pilih kategori subtest lainnya dan periksa tampilan grafik.<br>6. Jika tersedia lebih dari satu riwayat tryout, periksa apakah grafik menunjukkan perkembangan nilai dari setiap tryout. |
| **Expected Result** | Grafik menampilkan data hasil tryout sesuai kategori subtest yang dipilih. Jika terdapat beberapa riwayat tryout, grafik menunjukkan perkembangan nilai berdasarkan riwayat tersebut. |
| **Actual Result** | Belum dilakukan pengujian karena pengguna belum pernah mengerjakan tryout. |
| **Evidence** | Belum tersedia. |
| **Notes** | Pengujian dilakukan setelah pengguna menyelesaikan tryout dan memiliki data hasil yang tersimpan. |
| **Status** | `Not Run` |

---

### TC-075 — Navigasi Tombol Strategi Kampus ke PTN Insight

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-075` |
| **Modul / Fitur** | Performa Saya — Prediksi Skor UTBK – Strategi Kampus |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Strategi Kampus mengarahkan pengguna ke halaman PTN Insight. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Performa Saya dapat diakses.<br>- Kolom Prediksi Skor UTBK ditampilkan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Cari kolom Prediksi Skor UTBK.<br>3. Perhatikan tombol **Strategi Kampus** di bawah kolom prediksi skor.<br>4. Klik tombol Strategi Kampus.<br>5. Periksa halaman tujuan yang terbuka. |
| **Expected Result** | Pengguna diarahkan ke halaman PTN Insight yang menampilkan bagian pengisian kampus SNBP dan jurusan. |
| **Actual Result** | Setelah tombol Strategi Kampus diklik, aplikasi berpindah ke halaman PTN Insight yang menampilkan bagian pengisian kampus SNBP dan jurusan. |
| **Evidence** | - |
| **Notes** | Pengujian ini hanya mencakup navigasi menuju PTN Insight. Pengujian pengisian kampus SNBP dan jurusan akan dibuat terpisah. |
| **Status** | `Pass` |

---

### TC-076 — Navigasi ke Halaman Jurnal Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-076` |
| **Modul / Fitur** | Performa Saya — Jurnal Soal |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Jurnal Soal mengarahkan pengguna ke halaman Jurnal Soal. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Performa Saya dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Performa Saya.<br>2. Cari fitur Jurnal Soal yang berada di atas bagian Oyen Insight.<br>3. Klik fitur Jurnal Soal.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman dengan judul Jurnal Soal. |
| **Actual Result** | Setelah fitur Jurnal Soal diklik, aplikasi berpindah ke halaman dengan judul Jurnal Soal. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-077 — Tampilan Kategori pada Halaman Jurnal Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-077` |
| **Modul / Fitur** | Jurnal Soal — Kategori Riwayat Pengerjaan Soal |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan halaman Jurnal Soal menampilkan kategori soal berdasarkan status pengerjaan. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna memiliki riwayat pengerjaan soal. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Jurnal Soal.<br>2. Periksa seluruh kategori yang tersedia.<br>3. Catat jumlah soal pada masing-masing kategori.<br>4. Klik kategori Semua, Salah, Benar, Ditandai, dan Dilewati secara bergantian.<br>5. Periksa apakah daftar soal yang ditampilkan sesuai dengan kategori yang dipilih. |
| **Expected Result** | Halaman menampilkan lima kategori, yaitu Semua, Salah, Benar, Ditandai, dan Dilewati. Setiap kategori menampilkan jumlah serta daftar soal yang sesuai dengan status pengerjaannya. |
| **Actual Result** | Halaman Jurnal Soal menampilkan kategori Semua, Salah, Benar, Ditandai, dan Dilewati. Setiap kategori memiliki jumlah soal dan menampilkan soal yang pernah dikerjakan sesuai kategorinya. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-078 — Menandai Soal pada Jurnal Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-078` |
| **Modul / Fitur** | Jurnal Soal — Markbook / Tandai Soal |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat menandai soal dan jumlah pada kategori Ditandai bertambah. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Terdapat soal pada halaman Jurnal Soal.<br>- Jumlah soal pada kategori Ditandai sudah diketahui. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Jurnal Soal.<br>2. Catat jumlah soal pada kategori Ditandai.<br>3. Pilih salah satu soal.<br>4. Klik tombol Markbook pada bagian samping soal.<br>5. Periksa kembali jumlah soal pada kategori Ditandai.<br>6. Buka kategori Ditandai dan pastikan soal yang dipilih muncul. |
| **Expected Result** | Soal berhasil ditandai, jumlah pada kategori Ditandai bertambah satu, dan soal muncul dalam daftar Ditandai. |
| **Actual Result** | Setelah tombol Markbook diklik, jumlah soal pada kategori Ditandai bertambah dan soal masuk ke dalam kategori tersebut. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-079 — Menghapus Tanda pada Soal di Jurnal Soal

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-079` |
| **Modul / Fitur** | Jurnal Soal — Hapus Markbook / Batal Tandai Soal |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat menghapus tanda pada soal dan jumlah kategori Ditandai berkurang. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Terdapat minimal satu soal pada kategori Ditandai. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Jurnal Soal.<br>2. Catat jumlah soal pada kategori Ditandai.<br>3. Pilih soal yang sebelumnya sudah ditandai.<br>4. Klik kembali tombol Markbook untuk menghapus tanda.<br>5. Periksa jumlah soal pada kategori Ditandai.<br>6. Buka kategori Ditandai dan pastikan soal tersebut sudah tidak muncul. |
| **Expected Result** | Tanda pada soal berhasil dihapus, jumlah kategori Ditandai berkurang satu, dan soal tidak lagi muncul pada daftar Ditandai. |
| **Actual Result** | Setelah tanda pada soal dihapus, jumlah soal pada kategori Ditandai berkurang dan soal tidak lagi termasuk dalam kategori tersebut. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-080 — Tampilan Kategori pada Halaman Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-080` |
| **Modul / Fitur** | Insight — Riwayat – Kategori Aktivitas |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Riwayat menampilkan seluruh kategori aktivitas yang tersedia. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Insight dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight.<br>2. Pilih fitur Riwayat.<br>3. Periksa kategori aktivitas yang tersedia.<br>4. Pastikan terdapat kategori Clash, Pawplay, Mini Tryout, dan Tryout. |
| **Expected Result** | Halaman Riwayat menampilkan empat kategori aktivitas, yaitu Clash, Pawplay, Mini Tryout, dan Tryout. |
| **Actual Result** | Halaman Riwayat menampilkan empat kategori utama, yaitu Clash, Pawplay, Mini Tryout, dan Tryout. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-081 — Tampilan Filter Periode pada Halaman Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-081` |
| **Modul / Fitur** | Insight — Riwayat – Filter Periode |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Riwayat menyediakan pilihan filter berdasarkan periode waktu. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Riwayat dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Periksa pilihan filter periode yang tersedia.<br>3. Pilih masing-masing filter secara bergantian.<br>4. Pastikan setiap pilihan dapat dipilih. |
| **Expected Result** | Halaman Riwayat menyediakan lima pilihan periode, yaitu 7 Hari, 30 Hari, 3 Bulan, 6 Bulan, dan Semua. |
| **Actual Result** | Kelima pilihan periode tersedia dan dapat dipilih. |
| **Evidence** | - |
| **Notes** | Pengujian ini memverifikasi tampilan dan pemilihan filter, belum memverifikasi penyaringan data berdasarkan periode karena belum terdapat riwayat aktivitas. |
| **Status** | `Pass` |

---

### TC-082 — Tampilan Empty State Kategori Clash

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-082` |
| **Modul / Fitur** | Insight — Riwayat – Clash |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Clash menampilkan informasi ketika pengguna belum memiliki riwayat pertandingan. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna belum pernah mengikuti pertandingan Clash. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Clash.<br>3. Periksa informasi yang ditampilkan.<br>4. Periksa tombol Main Clash. |
| **Expected Result** | Halaman menampilkan informasi bahwa belum ada pertandingan Clash serta tombol Main Clash untuk memulai aktivitas. |
| **Actual Result** | Halaman menampilkan tulisan "Belum ada pertandingan Clash" dan tombol Main Clash. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-083 — Navigasi Tombol Main Clash dari Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-083` |
| **Modul / Fitur** | Insight — Riwayat – Main Clash |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Main Clash mengarahkan pengguna ke halaman Clash. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Kategori Clash menampilkan tombol Main Clash. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Clash.<br>3. Klik tombol Main Clash.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Clash. |
| **Actual Result** | Setelah tombol Main Clash diklik, aplikasi berpindah ke halaman Clash. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-084 — Tampilan Empty State Kategori Pawplay

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-084` |
| **Modul / Fitur** | Insight — Riwayat – Pawplay |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Pawplay menampilkan informasi ketika pengguna belum memiliki riwayat sesi Pawplay. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna belum pernah mengikuti sesi Pawplay. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Pawplay.<br>3. Periksa informasi yang ditampilkan.<br>4. Periksa tombol Mulai Pawplay. |
| **Expected Result** | Halaman menampilkan informasi bahwa belum ada sesi Pawplay serta tombol Mulai Pawplay. |
| **Actual Result** | Halaman menampilkan tulisan "Belum ada sesi Pawplay" dan tombol Mulai Pawplay. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-085 — Navigasi Tombol Mulai Pawplay dari Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-085` |
| **Modul / Fitur** | Insight — Riwayat – Mulai Pawplay |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Mulai Pawplay mengarahkan pengguna ke halaman Pawplay. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Kategori Pawplay menampilkan tombol Mulai Pawplay. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Pawplay.<br>3. Klik tombol Mulai Pawplay.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Pawplay. |
| **Actual Result** | Setelah tombol Mulai Pawplay diklik, aplikasi berpindah ke halaman Pawplay. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-086 — Tampilan Empty State Kategori Mini Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-086` |
| **Modul / Fitur** | Insight — Riwayat – Mini Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Mini Tryout menampilkan informasi ketika pengguna belum memiliki riwayat pengerjaan. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna belum pernah mengerjakan Mini Tryout. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Mini Tryout.<br>3. Periksa informasi yang ditampilkan.<br>4. Periksa tombol Kerjakan Mini Tryout. |
| **Expected Result** | Halaman menampilkan informasi bahwa belum ada Mini Tryout serta tombol Kerjakan Mini Tryout. |
| **Actual Result** | Halaman menampilkan informasi bahwa belum ada Mini Tryout dan tombol Kerjakan Mini Tryout. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-087 — Navigasi Tombol Kerjakan Mini Tryout dari Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-087` |
| **Modul / Fitur** | Insight — Riwayat – Kerjakan Mini Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Kerjakan Mini Tryout mengarahkan pengguna ke halaman Mini Tryout pada menu Exercise. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Kategori Mini Tryout menampilkan tombol Kerjakan Mini Tryout. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Mini Tryout.<br>3. Klik tombol Kerjakan Mini Tryout.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Mini Tryout pada menu Exercise. |
| **Actual Result** | Setelah tombol Kerjakan Mini Tryout diklik, aplikasi berpindah ke halaman Mini Tryout di menu Exercise. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-088 — Tampilan Empty State Kategori Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-088` |
| **Modul / Fitur** | Insight — Riwayat – Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Tryout menampilkan informasi ketika pengguna belum memiliki riwayat pengerjaan tryout. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna belum pernah mengerjakan tryout. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Tryout.<br>3. Periksa informasi yang ditampilkan.<br>4. Periksa tombol Lihat Tryout. |
| **Expected Result** | Halaman menampilkan informasi bahwa belum ada riwayat Tryout serta tombol Lihat Tryout. |
| **Actual Result** | Halaman menampilkan informasi bahwa belum ada Tryout dan tombol Lihat Tryout. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-089 — Navigasi Tombol Lihat Tryout dari Riwayat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-089` |
| **Modul / Fitur** | Insight — Riwayat – Lihat Tryout |
| **Account Type** | Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Lihat Tryout mengarahkan pengguna ke halaman TO Akbar. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Kategori Tryout menampilkan tombol Lihat Tryout. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Riwayat.<br>2. Pilih kategori Tryout.<br>3. Klik tombol Lihat Tryout.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman TO Akbar. |
| **Actual Result** | Setelah tombol Lihat Tryout diklik, aplikasi berpindah ke halaman TO Akbar. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-090 — Tampilan Ringkasan Liga Minggu Ini

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-090` |
| **Modul / Fitur** | Insight — Leaderboard – Ringkasan Liga Minggu Ini |
| **Account Type** | Free / Premium |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Insight menampilkan ringkasan liga dan XP pengguna selama minggu berjalan. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna memiliki data XP. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight.<br>2. Periksa kolom Liga Minggu Ini.<br>3. Periksa nama liga yang ditampilkan.<br>4. Periksa jumlah XP minggu ini.<br>5. Periksa tombol Buka Liga. |
| **Expected Result** | Kolom menampilkan informasi Liga Minggu Ini, nama liga pengguna, jumlah XP minggu ini, dan tombol Buka Liga. |
| **Actual Result** | Kolom menampilkan keterangan Liga Minggu Ini, Liga Kuarsa, jumlah 174 XP minggu ini, dan tombol Buka Liga. |
| **Evidence** | - |
| **Notes** | Jumlah XP dapat berbeda pada setiap akun. |
| **Status** | `Pass` |

---

### TC-091 — Navigasi Tombol Buka Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-091` |
| **Modul / Fitur** | Insight — Leaderboard – Buka Liga |
| **Account Type** | Free / Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Buka Liga mengarahkan pengguna ke halaman Leaderboard. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Kolom Liga Minggu Ini ditampilkan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight.<br>2. Cari kolom Liga Minggu Ini.<br>3. Klik tombol Buka Liga.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Leaderboard yang menampilkan informasi liga dan peringkat pemain. |
| **Actual Result** | Setelah tombol Buka Liga diklik, aplikasi berpindah ke halaman Leaderboard. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-092 — Tampilan Informasi Liga pada Leaderboard

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-092` |
| **Modul / Fitur** | Insight — Leaderboard – Informasi Liga |
| **Account Type** | Free / Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan halaman Leaderboard menampilkan informasi liga, level, XP, peringkat, dan waktu berakhirnya liga. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Periksa nama liga yang sedang diikuti.<br>3. Periksa informasi waktu berakhirnya liga.<br>4. Periksa keterangan level pengguna.<br>5. Periksa informasi XP, level, dan peringkat pengguna. |
| **Expected Result** | Halaman menampilkan nama liga, waktu berakhir, level pengguna, jumlah XP, dan peringkat pengguna. |
| **Actual Result** | Halaman menampilkan Liga Kuarsa dengan keterangan berakhir dalam 2 hari 7 jam, serta informasi level, XP, dan peringkat pengguna. |
| **Evidence** | - |
| **Notes** | Waktu berakhir, XP, level, dan peringkat dapat berubah sesuai kondisi akun dan periode liga. |
| **Status** | `Pass` |

---

### TC-093 — Tampilan Daftar Peringkat Pemain Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-093` |
| **Modul / Fitur** | Insight — Leaderboard – Top 50 Liga |
| **Account Type** | Free / Premium |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan halaman Leaderboard menampilkan daftar pemain berdasarkan peringkat, level, dan XP. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Periksa bagian Top 50 Liga Kuarsa.<br>3. Periksa jumlah pemain dan pemain aktif.<br>4. Periksa tampilan podium peringkat 1, 2, dan 3.<br>5. Periksa daftar pemain pada peringkat berikutnya.<br>6. Cocokkan informasi nama, level, dan XP yang ditampilkan. |
| **Expected Result** | Leaderboard menampilkan daftar pemain beserta peringkat, nama, level, dan XP. Tiga pemain teratas ditampilkan pada podium, sedangkan pemain berikutnya ditampilkan dalam daftar peringkat. |
| **Actual Result** | Bagian Top 50 Liga Kuarsa menampilkan keterangan 8 pemain dan 8 aktif. Peringkat 1, 2, dan 3 ditampilkan pada podium, sedangkan peringkat 4 dan seterusnya ditampilkan dalam daftar dengan informasi nama, level, dan XP. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-094 — Navigasi ke Halaman Tingkatan Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-094` |
| **Modul / Fitur** | Insight — Leaderboard – Tingkatan Liga |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Tingkatan Liga mengarahkan pengguna ke halaman informasi tingkatan liga. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Gulir ke bagian Tingkatan Liga.<br>3. Klik bagian Tingkatan Liga.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Tingkatan Liga yang menampilkan informasi tingkatan liga. |
| **Actual Result** | Setelah bagian Tingkatan Liga diklik, aplikasi berpindah ke halaman Tingkatan Liga. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-095 — Tampilan Daftar Tingkatan Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-095` |
| **Modul / Fitur** | Insight — Leaderboard – Daftar Tingkatan Liga |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Tingkatan Liga menampilkan seluruh tingkatan liga yang tersedia. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Tingkatan Liga dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Tingkatan Liga.<br>2. Periksa daftar tingkatan yang tersedia.<br>3. Pastikan seluruh nama tingkatan ditampilkan. |
| **Expected Result** | Halaman menampilkan enam tingkatan liga, yaitu Kuarsa, Topaz, Safir, Zamrud, Rubi, dan Berlian. |
| **Actual Result** | Halaman menampilkan enam tingkatan liga, yaitu Kuarsa, Topaz, Safir, Zamrud, Rubi, dan Berlian. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-096 — Tampilan Status Terkunci pada Tingkatan Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-096` |
| **Modul / Fitur** | Insight — Leaderboard – Status Tingkatan Liga |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tingkatan liga yang belum dapat diakses ditampilkan dengan status terkunci. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Pengguna berada pada halaman Tingkatan Liga. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Tingkatan Liga.<br>2. Periksa status setiap tingkatan.<br>3. Perhatikan tingkatan Topaz, Safir, Zamrud, Rubi, dan Berlian.<br>4. Periksa apakah tingkatan tersebut menampilkan tanda terkunci. |
| **Expected Result** | Tingkatan yang belum dapat diakses ditampilkan dengan status terkunci, sedangkan tingkatan yang sedang diikuti pengguna ditampilkan sebagai tingkatan aktif. |
| **Actual Result** | Liga Kuarsa merupakan tingkatan yang sedang digunakan, sedangkan Topaz, Safir, Zamrud, Rubi, dan Berlian masih terkunci. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-097 — Tampilan Informasi Cara Naik dan Turun Liga

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-097` |
| **Modul / Fitur** | Insight — Leaderboard – Informasi Promosi dan Degradasi Liga |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Tingkatan Liga menampilkan informasi mengenai ketentuan kenaikan dan penurunan liga. |
| **Preconditions** | - Pengguna sudah login ke aplikasi.<br>- Halaman Tingkatan Liga dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Tingkatan Liga.<br>2. Cari bagian informasi cara naik dan turun liga.<br>3. Periksa keterangan yang tersedia. |
| **Expected Result** | Halaman menampilkan informasi mengenai ketentuan kenaikan dan penurunan tingkatan liga. |
| **Actual Result** | Terdapat kolom informasi mengenai cara naik dan turun liga. |
| **Evidence** | - |
| **Notes** | Pengujian ini hanya memverifikasi tampilan informasi, belum menguji perubahan tingkatan liga setelah periode liga berakhir. |
| **Status** | `Pass` |

---

### TC-098 — Tampilan Pilihan Akses Leaderboard Global

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-098` |
| **Modul / Fitur** | Insight — Leaderboard – Global |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Global menampilkan pilihan akses Premium dan akses gratis untuk melihat liga. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Global.<br>3. Periksa pilihan akses yang ditampilkan.<br>4. Pastikan terdapat tombol Buka dengan Premium dan Lihat Liga, Gratis. |
| **Expected Result** | Kategori Global menampilkan pilihan untuk membuka fitur dengan Premium dan pilihan gratis untuk melihat liga. |
| **Actual Result** | Kategori Global menampilkan tombol Buka dengan Premium dan Lihat Liga, Gratis. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-099 — Navigasi Tombol Buka dengan Premium pada Leaderboard Global

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-099` |
| **Modul / Fitur** | Insight — Leaderboard – Global Premium Access |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Buka dengan Premium mengarahkan pengguna ke halaman Premium. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Kategori Global menampilkan tombol Buka dengan Premium. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Global.<br>3. Klik tombol Buka dengan Premium.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman Premium. |
| **Actual Result** | Setelah tombol Buka dengan Premium diklik, aplikasi berpindah ke halaman Premium. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-100 — Navigasi Tombol Lihat Liga, Gratis pada Leaderboard Global

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-100` |
| **Modul / Fitur** | Insight — Leaderboard – Global Free Access |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `High` |
| **Test Scenario** | Memastikan tombol Lihat Liga, Gratis mengarahkan pengguna ke halaman liga. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Kategori Global menampilkan tombol Lihat Liga, Gratis. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Global.<br>3. Klik tombol Lihat Liga, Gratis.<br>4. Periksa halaman tujuan. |
| **Expected Result** | Pengguna diarahkan ke halaman liga seperti halaman Leaderboard Liga Kuarsa. |
| **Actual Result** | Setelah tombol Lihat Liga, Gratis diklik, aplikasi berpindah ke halaman liga yang menampilkan informasi Liga Kuarsa. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-101 — Tampilan Pilihan Akses Leaderboard Sekolah

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-101` |
| **Modul / Fitur** | Insight — Leaderboard – Sekolah |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Sekolah menampilkan pilihan akses Premium dan akses gratis. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Sekolah.<br>3. Periksa pilihan akses yang ditampilkan.<br>4. Pastikan terdapat tombol Buka dengan Premium dan Lihat Liga, Gratis. |
| **Expected Result** | Kategori Sekolah menampilkan pilihan Buka dengan Premium dan Lihat Liga, Gratis. |
| **Actual Result** | Kategori Sekolah menampilkan kedua pilihan akses tersebut. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-102 — Tampilan Leaderboard Clash

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-102` |
| **Modul / Fitur** | Insight — Leaderboard – Clash |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Leaderboard Clash menampilkan peringkat duel Clash dan informasi aturan peringkat. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Clash.<br>3. Periksa daftar peringkat duel Clash.<br>4. Periksa bagian Aturan Peringkat di bawah daftar peringkat. |
| **Expected Result** | Halaman Leaderboard Clash menampilkan daftar peringkat berdasarkan duel Clash serta bagian informasi Aturan Peringkat. |
| **Actual Result** | Halaman Leaderboard Clash menampilkan peringkat dari duel Clash. Pada bagian bawah halaman terdapat informasi Aturan Peringkat. Tidak terdapat keterangan "Clash Segera Hadir". |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-103 — Tampilan Pilihan Akses Leaderboard Tryout

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-103` |
| **Modul / Fitur** | Insight — Leaderboard – Tryout |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Tryout menampilkan pilihan akses Premium dan akses gratis. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Tryout.<br>3. Periksa pilihan akses yang ditampilkan.<br>4. Pastikan terdapat tombol Buka dengan Premium dan Lihat Liga, Gratis. |
| **Expected Result** | Kategori Tryout menampilkan pilihan Buka dengan Premium dan Lihat Liga, Gratis. |
| **Actual Result** | Kategori Tryout menampilkan kedua pilihan akses tersebut. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-104 — Tampilan Pilihan Akses Leaderboard Pawplay

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-104` |
| **Modul / Fitur** | Insight — Leaderboard – Pawplay |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan kategori Pawplay menampilkan pilihan akses Premium dan akses gratis. |
| **Preconditions** | - Pengguna sudah login dengan akun Free.<br>- Halaman Leaderboard dapat diakses. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Leaderboard.<br>2. Pilih kategori Pawplay.<br>3. Periksa pilihan akses yang ditampilkan.<br>4. Pastikan terdapat tombol Buka dengan Premium dan Lihat Liga, Gratis. |
| **Expected Result** | Kategori Pawplay menampilkan pilihan Buka dengan Premium dan Lihat Liga, Gratis. |
| **Actual Result** | Kategori Pawplay menampilkan kedua pilihan akses tersebut. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-105 — Menampilkan Kategori pada Halaman PTN Insight

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-105` |
| **Modul / Fitur** | Insight — PTN Insight |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman PTN Insight menampilkan tiga kategori utama dan fitur Tes Minat Bakat. |
| **Preconditions** | Pengguna berada di halaman Insight. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Insight.<br>Pilih kategori PTN.<br>Perhatikan kategori dan fitur yang tersedia. |
| **Expected Result** | Halaman PTN Insight berhasil ditampilkan.<br>Terdapat tiga kategori, yaitu Kampus, SNBP, dan Jurusan.<br>Terdapat fitur Tes Minat Bakat. |
| **Actual Result** | Halaman PTN Insight berhasil ditampilkan dengan tiga kategori, yaitu Kampus, SNBP, dan Jurusan. Selain itu, tersedia fitur Tes Minat Bakat. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-106 — Menampilkan Informasi Sebelum Memulai Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-106` |
| **Modul / Fitur** | Insight — PTN Insight – Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan tombol Mulai pada fitur Tes Minat Bakat mengarahkan pengguna ke halaman informasi sebelum tes dimulai. |
| **Preconditions** | Pengguna berada di halaman PTN Insight. |
| **Test Data** | - |
| **Test Steps** | Buka kategori PTN.<br>Cari fitur Tes Minat Bakat.<br>Klik tombol Mulai.<br>Perhatikan informasi yang ditampilkan. |
| **Expected Result** | Pengguna diarahkan ke halaman Tes Minat Bakat.<br>Halaman menampilkan informasi bahwa tes terdiri dari 30 pertanyaan.<br>Halaman menampilkan estimasi waktu pengerjaan sekitar 5 menit.<br>Terdapat tombol Mulai Tes. |
| **Actual Result** | Setelah tombol Mulai diklik, pengguna diarahkan ke halaman Tes Minat Bakat. Halaman tersebut menampilkan keterangan 30 pertanyaan, estimasi waktu sekitar 5 menit, dan tombol Mulai Tes. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-107 — Memulai dan Menjawab Pertanyaan Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-107` |
| **Modul / Fitur** | Insight — PTN Insight – Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan pengguna dapat mengerjakan pertanyaan Tes Minat Bakat dan berpindah soal melalui pilihan jawaban maupun tombol navigasi. |
| **Preconditions** | Pengguna berada di halaman informasi Tes Minat Bakat.<br>Tes belum dimulai. |
| **Test Data** | - |
| **Test Steps** | Klik tombol Mulai Tes.<br>Perhatikan tampilan halaman soal.<br>Periksa jumlah pertanyaan yang tersedia.<br>Perhatikan jumlah pilihan jawaban pada salah satu pertanyaan.<br>Pilih salah satu jawaban.<br>Amati apakah sistem langsung berpindah ke pertanyaan berikutnya.<br>Periksa tombol Sebelum dan Selanjutnya.<br>Lanjutkan pengisian hingga seluruh pertanyaan selesai dijawab. |
| **Expected Result** | Pengguna diarahkan ke halaman pengerjaan tes.<br>Terdapat 30 pertanyaan.<br>Setiap pertanyaan menyediakan lima pilihan jawaban.<br>Terdapat tombol Sebelum dan Selanjutnya untuk navigasi antarpertanyaan.<br>Ketika pengguna memilih jawaban, sistem langsung berpindah ke pertanyaan berikutnya tanpa perlu menekan tombol Selanjutnya. |
| **Actual Result** | Halaman pengerjaan tes menampilkan 30 pertanyaan dengan lima pilihan jawaban pada setiap pertanyaan. Tersedia tombol Sebelum dan Selanjutnya. Ketika salah satu jawaban dipilih, sistem langsung berpindah ke pertanyaan berikutnya tanpa perlu menekan tombol Selanjutnya. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-108 — Menampilkan Hasil Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-108` |
| **Modul / Fitur** | Insight — PTN Insight – Hasil Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan sistem menampilkan hasil Tes Minat Bakat setelah seluruh pertanyaan selesai dijawab. |
| **Preconditions** | Pengguna telah menjawab seluruh 30 pertanyaan Tes Minat Bakat. |
| **Test Data** | - |
| **Test Steps** | Selesaikan seluruh pertanyaan Tes Minat Bakat.<br>Perhatikan halaman yang ditampilkan setelah pertanyaan terakhir dijawab.<br>Periksa informasi hasil tes yang ditampilkan. |
| **Expected Result** | Sistem menampilkan halaman hasil Tes Minat Bakat.<br>Hasil tes menampilkan informasi atau gambaran minat pengguna berdasarkan jawaban yang telah diberikan. |
| **Actual Result** | Setelah seluruh pertanyaan selesai dijawab, sistem menampilkan halaman hasil Tes Minat Bakat dengan berbagai keterangan mengenai minat pengguna berdasarkan jawaban yang telah diberikan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-109 — Menggunakan Fitur Bagikan Hasil Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-109` |
| **Modul / Fitur** | Insight — PTN Insight – Bagikan Hasil Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Medium` |
| **Test Scenario** | Memastikan fitur Bagikan Hasil dapat digunakan untuk membagikan hasil Tes Minat Bakat. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat.<br>Halaman hasil tes sedang ditampilkan. |
| **Test Data** | - |
| **Test Steps** | Buka halaman hasil Tes Minat Bakat.<br>Klik tombol Bagikan Hasil.<br>Perhatikan respons sistem setelah tombol ditekan. |
| **Expected Result** | Sistem menjalankan fungsi Bagikan Hasil.<br>Pengguna dapat melanjutkan proses pembagian hasil tes. |
| **Actual Result** | Tombol Bagikan Hasil berhasil digunakan dan fungsi berbagi hasil tes berjalan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-110 — Mengulangi Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-110` |
| **Modul / Fitur** | Insight — PTN Insight – Ulangi Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan pengguna dapat mengulangi Tes Minat Bakat melalui tombol Ulangi Tes. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat.<br>Halaman hasil tes sedang ditampilkan. |
| **Test Data** | - |
| **Test Steps** | Buka halaman hasil Tes Minat Bakat.<br>Klik tombol Ulangi Tes.<br>Perhatikan halaman yang ditampilkan setelah tombol ditekan. |
| **Expected Result** | Sistem menjalankan fungsi pengulangan tes.<br>Pengguna dapat kembali mengerjakan Tes Minat Bakat. |
| **Actual Result** | Tombol Ulangi Tes berhasil digunakan dan pengguna dapat mengulang Tes Minat Bakat. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-111 — Menampilkan Gambaran Minat dan Rekomendasi Bidang Studi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-111` |
| **Modul / Fitur** | Insight — PTN Insight – Gambaran Minat dan Rekomendasi Bidang Studi |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan hasil Tes Minat Bakat menampilkan gambaran minat pengguna beserta rekomendasi bidang studi yang sesuai. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat. |
| **Test Data** | - |
| **Test Steps** | Buka halaman hasil Tes Minat Bakat.<br>Cari bagian Gambaran Minatku.<br>Perhatikan informasi minat yang ditampilkan.<br>Cari bagian rekomendasi bidang studi.<br>Perhatikan bidang studi yang direkomendasikan. |
| **Expected Result** | Sistem menampilkan bagian Gambaran Minatku.<br>Sistem menampilkan rekomendasi bidang studi yang sesuai dengan hasil Tes Minat Bakat. |
| **Actual Result** | Halaman hasil tes menampilkan bagian Gambaran Minatku dan beberapa rekomendasi bidang studi yang sesuai dengan hasil tes. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-112 — Menyimpan Rekomendasi Jurusan dari Hasil Tes Minat Bakat

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-112` |
| **Modul / Fitur** | Insight — PTN Insight – Simpan Rekomendasi Jurusan |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan rekomendasi jurusan dari hasil Tes Minat Bakat dapat disimpan ke Tujuan Kampus. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat.<br>Halaman hasil tes menampilkan rekomendasi jurusan. |
| **Test Data** | - |
| **Test Steps** | Buka halaman hasil Tes Minat Bakat.<br>Cari bagian rekomendasi jurusan.<br>Pilih salah satu rekomendasi jurusan.<br>Klik tombol Simpan.<br>Periksa apakah jurusan berhasil tersimpan pada Tujuan Kampus. |
| **Expected Result** | Sistem menjalankan fungsi penyimpanan jurusan.<br>Jurusan yang dipilih berhasil ditambahkan ke Tujuan Kampus. |
| **Actual Result** | Rekomendasi jurusan yang dipilih berhasil disimpan ke Tujuan Kampus. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-113 — Menampilkan Rekomendasi Jurusan pada Kategori Jurusan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-113` |
| **Modul / Fitur** | Insight — PTN Insight – Kategori Jurusan |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan kategori Jurusan menampilkan rekomendasi jurusan setelah pengguna menyelesaikan Tes Minat Bakat. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat. |
| **Test Data** | - |
| **Test Steps** | Buka halaman PTN Insight.<br>Pilih kategori Jurusan.<br>Perhatikan daftar rekomendasi jurusan yang ditampilkan. |
| **Expected Result** | Kategori Jurusan menampilkan rekomendasi jurusan berdasarkan hasil Tes Minat Bakat yang telah diselesaikan. |
| **Actual Result** | Setelah Tes Minat Bakat selesai dikerjakan, kategori Jurusan menampilkan seluruh rekomendasi jurusan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-114 — Perubahan Tombol Mulai Menjadi Buka Setelah Tes Minat Bakat Selesai

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-114` |
| **Modul / Fitur** | Insight — PTN Insight – Status Tes Minat Bakat |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Medium` |
| **Test Scenario** | Memastikan label tombol Tes Minat Bakat berubah setelah pengguna menyelesaikan tes. |
| **Preconditions** | Pengguna telah menyelesaikan Tes Minat Bakat. |
| **Test Data** | - |
| **Test Steps** | Buka kembali halaman PTN Insight.<br>Perhatikan fitur Tes Minat Bakat.<br>Periksa label tombol yang tersedia. |
| **Expected Result** | Tombol Mulai berubah menjadi Buka setelah Tes Minat Bakat selesai dikerjakan. |
| **Actual Result** | Setelah Tes Minat Bakat selesai dikerjakan, tombol Mulai berubah menjadi Buka. |
| **Evidence** | - |
| **Notes** | Fungsi tombol Buka belum dicatat secara terpisah. |
| **Status** | `Pass` |

---

### TC-115 — Menambahkan Tujuan Kampus

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-115` |
| **Modul / Fitur** | Insight — PTN Insight – Kampus Impian |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan pengguna dapat menambahkan pilihan kampus impian beserta jurusan dan target skor. |
| **Preconditions** | Pengguna berada di halaman PTN Insight.<br>Pengguna membuka kategori Kampus. |
| **Test Data** | - |
| **Test Steps** | Buka kategori Kampus.<br>Cari bagian Kampus Impian.<br>Klik tombol Tambah Pilihan.<br>Perhatikan kolom pencarian PTN dan kolom pencarian jurusan.<br>Pilih PTN dan jurusan yang diinginkan.<br>Perhatikan bagian target skor.<br>Naikkan atau turunkan target skor.<br>Klik tombol Simpan. |
| **Expected Result** | Sistem menampilkan kolom pencarian PTN dan jurusan.<br>Pengguna dapat memilih PTN dan jurusan.<br>Pengguna dapat mengatur target skor.<br>Pilihan kampus dapat disimpan. |
| **Actual Result** | Ketika tombol Tambah Pilihan diklik, sistem menampilkan kolom cari PTN dan cari jurusan. Setelah PTN dan jurusan dipilih, tersedia target skor yang dapat dinaikkan atau diturunkan. Tersedia tombol Simpan untuk menyimpan pilihan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-116 — Menghapus Pilihan Kampus Impian

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-116` |
| **Modul / Fitur** | Insight — PTN Insight – Hapus Pilihan Kampus |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat menghapus pilihan kampus impian yang telah ditambahkan. |
| **Preconditions** | Pengguna telah memiliki pilihan kampus impian. |
| **Test Data** | - |
| **Test Steps** | Buka kategori Kampus.<br>Cari pilihan kampus impian yang telah ditambahkan.<br>Klik tombol Delete pada pilihan tersebut.<br>Perhatikan perubahan pada daftar pilihan kampus. |
| **Expected Result** | Sistem menjalankan fungsi penghapusan.<br>Pilihan kampus yang dihapus tidak lagi ditampilkan pada daftar. |
| **Actual Result** | Pada pilihan kampus impian tersedia tombol Delete untuk menghapus pilihan yang telah ditambahkan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-117 — Menampilkan Tombol Batal dan Simpan pada Form Kampus Impian

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-117` |
| **Modul / Fitur** | Insight — PTN Insight – Form Kampus Impian |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Medium` |
| **Test Scenario** | Memastikan form penambahan kampus impian menyediakan tombol Batal dan Simpan serta tombol Batal dapat membatalkan aksi penambahan pilihan. |
| **Preconditions** | - Pengguna berada di halaman kategori Kampus.<br>- Form Tambah Pilihan sedang dibuka. |
| **Test Data** | - |
| **Test Steps** | 1. Klik tombol Tambah Pilihan.<br>2. Perhatikan bagian bawah form.<br>3. Klik tombol Batal.<br>4. Perhatikan respons sistem setelah tombol ditekan. |
| **Expected Result** | - Form menyediakan tombol Batal dan Simpan.<br>- Tombol Batal dapat membatalkan aksi penambahan pilihan kampus. |
| **Actual Result** | Pada form penambahan kampus impian tersedia tombol Batal dan Simpan. Ketika tombol Batal diklik, aksi penambahan pilihan berhasil dibatalkan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-118 — Navigasi ke Halaman Oyen Campus Predictor

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-118` |
| **Modul / Fitur** | Insight — PTN Insight – Oyen Campus Predictor |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `High` |
| **Test Scenario** | Memastikan tombol Oyen Campus Predictor mengarahkan pengguna ke halaman Campus Predictor. |
| **Preconditions** | - Pengguna berada di halaman PTN Insight.<br>- Pengguna membuka kategori Kampus. |
| **Test Data** | - |
| **Test Steps** | 1. Buka kategori Kampus.<br>2. Cari tombol Oyen Campus Predictor.<br>3. Klik tombol tersebut.<br>4. Perhatikan halaman yang ditampilkan. |
| **Expected Result** | - Pengguna diarahkan ke halaman Campus Predictor.<br>- Halaman menampilkan fitur atau informasi yang tersedia pada Campus Predictor. |
| **Actual Result** | Setelah tombol Oyen Campus Predictor diklik, pengguna diarahkan ke halaman Campus Predictor. Pada halaman tersebut tersedia bagian Rencana Belajar Personal. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-119 — Menampilkan Form Pengisian Prestasi pada Kategori SNBP

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-119` |
| **Modul / Fitur** | Insight — PTN Insight – SNBP |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan kategori SNBP menyediakan form pengisian prestasi dengan pilihan kategori dan tingkat prestasi. |
| **Preconditions** | - Pengguna berada di halaman PTN Insight. |
| **Test Data** | - |
| **Test Steps** | 1. Buka kategori SNBP.<br>2. Cari bagian pengisian prestasi.<br>3. Perhatikan kolom yang tersedia.<br>4. Periksa pilihan kategori prestasi.<br>5. Periksa pilihan tingkat prestasi.<br>6. Perhatikan tombol Tambah Prestasi. |
| **Expected Result** | - Kategori SNBP menampilkan bagian pengisian prestasi.<br>- Tersedia kolom untuk mengisi informasi prestasi.<br>- Terdapat kategori Akademik dan Non Akademik.<br>- Terdapat pilihan tingkat Sekolah, Kota/Kabupaten, Provinsi, Nasional, dan Internasional.<br>- Tersedia tombol Tambah Prestasi. |
| **Actual Result** | Pada kategori SNBP tersedia kolom pengisian prestasi yang dapat diisi dengan mengetik. Terdapat kategori Akademik dan Non Akademik serta pilihan tingkat Sekolah, Kota/Kabupaten, Provinsi, Nasional, dan Internasional. Tersedia juga tombol Tambah Prestasi. |
| **Evidence** | - |
| **Notes** | Fungsi penyimpanan dan penambahan beberapa prestasi belum dicatat secara terpisah. |
| **Status** | `Pass` |

---

### TC-120 — Navigasi ke Halaman Rapor SNBP

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-120` |
| **Modul / Fitur** | Insight — PTN Insight – Isi Nilai Rapor |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `High` |
| **Test Scenario** | Memastikan tombol Isi Nilai Rapor mengarahkan pengguna ke halaman Rapor SNBP. |
| **Preconditions** | - Pengguna berada di halaman PTN Insight.<br>- Pengguna membuka kategori SNBP. |
| **Test Data** | - |
| **Test Steps** | 1. Buka kategori SNBP.<br>2. Cari tombol Isi Nilai Rapor.<br>3. Klik tombol tersebut.<br>4. Perhatikan halaman yang ditampilkan. |
| **Expected Result** | - Pengguna diarahkan ke halaman Rapor SNBP.<br>- Halaman menyediakan fitur untuk mengisi nilai rapor. |
| **Actual Result** | Setelah tombol Isi Nilai Rapor diklik, pengguna diarahkan ke halaman Rapor SNBP yang menyediakan fitur pengisian mata pelajaran dan nilai rapor. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-121 — Mengelola Mata Pelajaran dan Nilai Rapor SNBP

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-121` |
| **Modul / Fitur** | Insight — PTN Insight – Rapor SNBP |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan pengguna dapat menambahkan mata pelajaran, mengisi nilai rapor, dan menghapus mata pelajaran pada halaman Rapor SNBP. |
| **Preconditions** | - Pengguna berada di halaman Rapor SNBP. |
| **Test Data** | - |
| **Test Steps** | 1. Perhatikan kolom pengisian mata pelajaran.<br>2. Perhatikan kolom nilai rapor yang tersedia untuk setiap semester.<br>3. Pilih atau isi mata pelajaran.<br>4. Masukkan nilai rapor pada kolom semester yang tersedia.<br>5. Klik tombol Tambah Mapel.<br>6. Perhatikan apakah baris mata pelajaran baru ditambahkan.<br>7. Klik tombol Delete pada salah satu mata pelajaran.<br>8. Perhatikan perubahan pada daftar mata pelajaran. |
| **Expected Result** | - Pengguna dapat mengisi mata pelajaran.<br>- Pengguna dapat mengisi nilai rapor pada semester yang tersedia.<br>- Tombol Tambah Mapel menambahkan baris mata pelajaran baru.<br>- Tombol Delete menghapus mata pelajaran yang dipilih. |
| **Actual Result** | Pada halaman Rapor SNBP tersedia kolom pengisian mata pelajaran dan nilai rapor untuk semester yang tersedia. Tersedia tombol Tambah Mapel untuk menambahkan mata pelajaran dan tombol Delete untuk menghapus mata pelajaran. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-122 — Menampilkan Rekomendasi Persiapan SNBP Berdasarkan Nilai Rapor

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-122` |
| **Modul / Fitur** | Insight — PTN Insight – Rekomendasi Persiapan SNBP |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan sistem menampilkan rekomendasi persiapan SNBP berdasarkan nilai rapor yang telah diisi pengguna. |
| **Preconditions** | - Pengguna telah mengisi seluruh nilai rapor yang diperlukan pada halaman Rapor SNBP. |
| **Test Data** | - |
| **Test Steps** | 1. Isi nilai rapor pada seluruh mata pelajaran dan semester yang tersedia.<br>2. Selesaikan pengisian nilai rapor.<br>3. Kembali ke kategori SNBP pada halaman PTN Insight.<br>4. Perhatikan bagian rekomendasi persiapan SNBP. |
| **Expected Result** | - Sistem menampilkan rekomendasi persiapan SNBP setelah nilai rapor diisi.<br>- Rekomendasi yang ditampilkan menyesuaikan nilai rapor yang dimasukkan pengguna. |
| **Actual Result** | Setelah seluruh nilai rapor diisi, kategori SNBP menampilkan rekomendasi persiapan berdasarkan nilai yang telah dimasukkan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |


---

### TC-153 — Pengalihan ke Halaman Premium pada Akun Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-153` |
| **Modul / Fitur** | Insight — Bahas dengan Tutor Oyen – Free Account Restriction |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan akun Free dialihkan ke halaman Premium ketika mencoba menggunakan fitur Bahas dengan Tutor Oyen. |
| **Preconditions** | - User sudah login menggunakan akun Free.<br>- User berada di halaman Insight → Performa.<br>- Data performa belajar tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Insight → Performa.<br>2. Klik tombol **Bahas dengan Tutor Oyen**.<br>3. Amati halaman yang pertama kali ditampilkan.<br>4. Amati perubahan halaman setelahnya. |
| **Expected Result** | - Sistem mengarahkan user ke halaman AI terlebih dahulu.<br>- Sistem kemudian secara otomatis mengalihkan user ke halaman Premium.<br>- User tidak dapat melanjutkan percakapan dengan AI Oyen menggunakan akun Free. |
| **Actual Result** | - Setelah tombol Bahas dengan Tutor Oyen diklik, user pertama kali diarahkan ke halaman AI.<br>- Halaman kemudian secara otomatis berpindah ke halaman Premium. |
| **Evidence** | - |
| **Notes** | Fitur Bahas dengan Tutor Oyen memerlukan akses Premium. |
| **Status** | `Pass` |

---

## Bagian 6 — Modul Lainnya

| Atribut | Detail |
| :--- | :--- |
| **Produk** | Oyen Tembus PTN (`ai.oyentembusptn.app`) |
| **Modul Pengujian** | Lainnya (`TC-123 s.d. TC-139`) |
| **Cakupan Sub-Fitur** | Profil Saya & Koleksi/Pemasangan Badge, Streak, Liga & Leaderboard, XP, Tutor Oyen, serta Mini Games (Cerdas Cermat vs Oyen, Kategori Andalan/Bahasa/Angka Logika, & Batas Kesempatan Akun Free) |
| **Pendekatan Pengujian** | Manual Black Box Testing (Functional, UI, Navigation & Exploratory) |
| **Total Test Case** | **17 Test Case** (`10 UI Testing` \| `4 Navigation Testing` \| `3 Functional Testing`) — Prioritas: `15 Medium` \| `1 Low` \| `1 High` |
| **Progres Eksekusi** | **17 Pass** |
| **Status Dokumen** | Consolidated Single-File Documentation |

---

## 6.1 Ringkasan Daftar Test Case (Test Suite Matrix)

| TC ID | Sub-Modul | Fitur | Skenario Pengujian | Tipe | Prioritas | Status | Last Executed | Tester | Defect Ref |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `TC-123` | Lainnya | Profil Saya | Memastikan halaman Lainnya menampilkan informasi profil pengguna berupa nama, level, dan tempat pemasangan badge. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-124` | Lainnya | Profil Saya – Koleksi Badge | Memastikan tempat pemasangan badge mengarahkan pengguna ke halaman Koleksi Badge. | Navigation Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-125` | Lainnya | Profil Saya – Pemasangan Badge | Memastikan pengguna dapat memasang badge yang telah diperoleh melalui halaman Koleksi Badge. | Functional Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-126` | Lainnya | Streak | Memastikan halaman Lainnya menampilkan informasi streak dan tujuh kategori hari dalam satu minggu. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-127` | Lainnya | Liga dan XP | Memastikan halaman Lainnya menampilkan informasi Liga dan XP di bawah bagian streak. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-128` | Lainnya | Liga – Leaderboard | Memastikan kolom Liga mengarahkan pengguna ke halaman Leaderboard. | Navigation Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-129` | Lainnya | XP | Memastikan respons aplikasi ketika pengguna menekan kolom XP pada halaman Lainnya. | Functional Testing | Low | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-130` | Lainnya | Tutor Oyen dan Mini Games | Memastikan halaman Lainnya menampilkan kolom Tutor Oyen dan Mini Games di bawah bagian Liga dan XP. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-131` | Lainnya | Tutor Oyen | Memastikan kolom Tutor Oyen mengarahkan pengguna ke halaman room chat dengan Oyen. | Navigation Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-132` | Lainnya | Mini Games | Memastikan kolom Mini Games mengarahkan pengguna ke halaman Mini Games. | Navigation Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-133` | Lainnya | Mini Games – Cerdas Cermat vs Oyen | Memastikan halaman Mini Games menampilkan fitur Cerdas Cermat vs Oyen beserta tombol Tantang Oyen. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-134` | Lainnya | Mini Games – Kategori Permainan | Memastikan halaman Mini Games menampilkan seluruh kategori permainan yang tersedia. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-135` | Lainnya | Mini Games – Kategori Andalan | Memastikan kategori Andalan menampilkan daftar permainan yang tersedia. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-136` | Lainnya | Mini Games – Kategori Bahasa | Memastikan kategori Bahasa menampilkan daftar permainan yang tersedia. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-137` | Lainnya | Mini Games – Kategori Angka Logika | Memastikan kategori Angka Logika menampilkan daftar permainan yang tersedia. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-138` | Lainnya | Mini Games – Informasi Permainan | Memastikan setiap permainan pada halaman Mini Games memiliki keterangan mengenai subtes atau aktivitas yang dilakukan. | UI Testing | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-139` | Lainnya | Mini Games – Batas Kesempatan Akun Free | Memastikan akun Free memiliki batas kesempatan bermain Mini Games sebanyak satu kali per hari pada setiap permainan. | Functional Testing | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-140` | Lainnya | Notes Navigation | Memastikan fitur Catatan pada bagian Alat Belajar dan Info mengarahkan user ke halaman Catatan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-141` | Lainnya | Notes Empty State | Memastikan halaman Catatan menampilkan keterangan ketika user belum memiliki catatan yang tersimpan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-142` | Lainnya | Create Note Navigation | Memastikan tombol Catatan Baru mengarahkan user ke halaman pembuatan catatan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-143` | Lainnya | Empty Note Validation | Memastikan sistem menolak penyimpanan catatan ketika kolom judul dan isi sama-sama kosong. | Negative | High | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-144` | Lainnya | Create Note with Title Only | Memastikan user dapat menyimpan catatan hanya dengan mengisi kolom judul tanpa mengisi kolom isi. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-145` | Lainnya | Create Note with Content Only | Memastikan user dapat menyimpan catatan hanya dengan mengisi kolom isi tanpa mengisi kolom judul. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-146` | Lainnya | Create Note with Title and Content | Memastikan user dapat menyimpan catatan ketika kolom judul dan isi sama-sama diisi. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-147` | Lainnya | Note Content Character Limit – Valid Input | Memastikan sistem dapat menerima dan menyimpan isi catatan dengan jumlah karakter kurang dari 4.000 karakter. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-148` | Lainnya | Note Content Character Limit – Invalid Input | Memastikan sistem membatasi isi catatan agar tidak melebihi 4.000 karakter. | Negative | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-149` | Lainnya | Automatic Note Title | Memastikan sistem membuat judul catatan secara otomatis berdasarkan kata-kata awal isi catatan ketika kolom judul dikosongkan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-150` | Lainnya | Notes List and Search | Memastikan catatan yang sudah dibuat ditampilkan pada halaman Catatan dan dapat dicari menggunakan kata kunci. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-154` | Lainnya | Catatan | Memastikan pengguna dapat membatalkan proses penghapusan catatan melalui popup konfirmasi. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |
| `TC-155` | Lainnya | Catatan | Memastikan catatan berhasil dihapus setelah pengguna mengonfirmasi penghapusan. | Positive | Medium | `Pass` | `2026-12-28` | QA Manual | - |

---

## 6.2 Detail Test Case — Lainnya

---

### TC-123 — Menampilkan Informasi Profil pada Halaman Lainnya

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-123` |
| **Modul / Fitur** | Lainnya — Profil Saya |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Lainnya menampilkan informasi profil pengguna berupa nama, level, dan tempat pemasangan badge. |
| **Preconditions** | Pengguna telah masuk ke dalam aplikasi.<br>Pengguna membuka halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Perhatikan bagian Profil Saya.<br>Periksa nama dan level pengguna.<br>Perhatikan tempat pemasangan badge di samping profil. |
| **Expected Result** | Bagian Profil Saya menampilkan nama pengguna.<br>Informasi level pengguna ditampilkan.<br>Tersedia tempat untuk memasang badge. |
| **Actual Result** | Pada bagian atas halaman Lainnya ditampilkan Profil Saya yang berisi nama dan level pengguna. Di samping kanan profil terdapat tempat untuk memasang badge. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-124 — Navigasi ke Halaman Koleksi Badge

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-124` |
| **Modul / Fitur** | Lainnya — Profil Saya – Koleksi Badge |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `Medium` |
| **Test Scenario** | Memastikan tempat pemasangan badge mengarahkan pengguna ke halaman Koleksi Badge. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Klik tempat pemasangan badge di samping profil.<br>Perhatikan halaman yang ditampilkan. |
| **Expected Result** | Pengguna diarahkan ke halaman Koleksi Badge.<br>Halaman menampilkan koleksi badge yang dimiliki pengguna. |
| **Actual Result** | Ketika tempat pemasangan badge diklik, pengguna diarahkan ke halaman Koleksi Badge yang menampilkan badge yang telah diperoleh. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-125 — Memasang Badge yang Telah Diperoleh

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-125` |
| **Modul / Fitur** | Lainnya — Profil Saya – Pemasangan Badge |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat memasang badge yang telah diperoleh melalui halaman Koleksi Badge. |
| **Preconditions** | Pengguna telah memperoleh badge.<br>Pengguna berada di halaman Koleksi Badge. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Koleksi Badge.<br>Pilih salah satu badge yang telah diperoleh.<br>Lakukan aksi pemasangan badge.<br>Perhatikan perubahan pada badge yang dipasang. |
| **Expected Result** | Pengguna dapat memilih badge yang telah diperoleh.<br>Badge yang dipilih berhasil dipasang pada profil pengguna. |
| **Actual Result** | Pengguna dapat memasang badge yang telah diperoleh melalui halaman Koleksi Badge. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-126 — Menampilkan Informasi Streak pada Halaman Lainnya

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-126` |
| **Modul / Fitur** | Lainnya — Streak |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Lainnya menampilkan informasi streak dan tujuh kategori hari dalam satu minggu. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Perhatikan bagian informasi streak di bawah profil.<br>Periksa jumlah kategori hari yang ditampilkan.<br>Perhatikan urutan nama hari. |
| **Expected Result** | Bagian streak ditampilkan di bawah profil pengguna.<br>Terdapat tujuh kategori hari dalam satu minggu.<br>Urutan hari ditampilkan sebagai S, S, R, K, J, S, M. |
| **Actual Result** | Pada bagian bawah profil terdapat informasi streak dengan tujuh kategori hari, yaitu S, S, R, K, J, S, dan M. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-127 — Menampilkan Informasi Liga dan XP

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-127` |
| **Modul / Fitur** | Lainnya — Liga dan XP |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Lainnya menampilkan informasi Liga dan XP di bawah bagian streak. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Perhatikan bagian di bawah informasi streak.<br>Periksa dua kolom yang tersedia. |
| **Expected Result** | Terdapat kolom Liga.<br>Terdapat kolom XP. |
| **Actual Result** | Di bawah bagian streak terdapat dua kolom, yaitu Liga dan XP. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-128 — Navigasi dari Kolom Liga ke Halaman Leaderboard

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-128` |
| **Modul / Fitur** | Lainnya — Liga – Leaderboard |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `Medium` |
| **Test Scenario** | Memastikan kolom Liga mengarahkan pengguna ke halaman Leaderboard. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Klik kolom Liga.<br>Perhatikan halaman yang ditampilkan. |
| **Expected Result** | Pengguna diarahkan ke halaman Leaderboard.<br>Halaman menampilkan informasi liga dan peringkat pengguna. |
| **Actual Result** | Setelah kolom Liga diklik, pengguna diarahkan ke halaman Leaderboard yang sebelumnya tersedia pada halaman Insight. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-129 — Menguji Respons Kolom XP

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-129` |
| **Modul / Fitur** | Lainnya — XP |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Functional Testing` \| `Low` |
| **Test Scenario** | Memastikan respons aplikasi ketika pengguna menekan kolom XP pada halaman Lainnya. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Klik kolom XP.<br>Perhatikan respons aplikasi setelah kolom ditekan. |
| **Expected Result** | Sistem memberikan respons sesuai fungsi yang tersedia pada kolom XP. |
| **Actual Result** | Ketika kolom XP diklik, tidak terjadi perubahan halaman maupun respons lainnya. |
| **Evidence** | - |
| **Notes** | Belum diketahui apakah kolom XP memang tidak memiliki fungsi navigasi atau interaksi. |
| **Status** | `Pass` |

---

### TC-130 — Menampilkan Kolom Tutor Oyen dan Mini Games

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-130` |
| **Modul / Fitur** | Lainnya — Tutor Oyen dan Mini Games |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Lainnya menampilkan kolom Tutor Oyen dan Mini Games di bawah bagian Liga dan XP. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Perhatikan bagian di bawah kolom Liga dan XP.<br>Periksa kolom yang tersedia. |
| **Expected Result** | Terdapat kolom Tutor Oyen.<br>Terdapat kolom Mini Games. |
| **Actual Result** | Di bawah kolom Liga dan XP terdapat dua kolom, yaitu Tutor Oyen dan Mini Games. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-131 — Navigasi ke Room Chat Tutor Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-131` |
| **Modul / Fitur** | Lainnya — Tutor Oyen |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `Medium` |
| **Test Scenario** | Memastikan kolom Tutor Oyen mengarahkan pengguna ke halaman room chat dengan Oyen. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Klik kolom Tutor Oyen.<br>Perhatikan halaman yang ditampilkan. |
| **Expected Result** | Pengguna diarahkan ke halaman room chat Tutor Oyen.<br>Halaman percakapan dengan Oyen berhasil ditampilkan. |
| **Actual Result** | Setelah kolom Tutor Oyen diklik, pengguna diarahkan ke halaman room chat dengan Oyen. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-132 — Navigasi ke Halaman Mini Games

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-132` |
| **Modul / Fitur** | Lainnya — Mini Games |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `Navigation Testing` \| `Medium` |
| **Test Scenario** | Memastikan kolom Mini Games mengarahkan pengguna ke halaman Mini Games. |
| **Preconditions** | Pengguna berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Lainnya.<br>Klik kolom Mini Games.<br>Perhatikan halaman yang ditampilkan. |
| **Expected Result** | Pengguna diarahkan ke halaman Mini Games.<br>Halaman menampilkan daftar permainan yang tersedia. |
| **Actual Result** | Setelah kolom Mini Games diklik, pengguna diarahkan ke halaman Mini Games yang berisi beberapa pilihan permainan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-133 — Menampilkan Fitur Cerdas Cermat vs Oyen

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-133` |
| **Modul / Fitur** | Lainnya — Mini Games – Cerdas Cermat vs Oyen |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Mini Games menampilkan fitur Cerdas Cermat vs Oyen beserta tombol Tantang Oyen. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Perhatikan bagian Cerdas Cermat vs Oyen.<br>Periksa keterangan permainan.<br>Perhatikan tombol Tantang Oyen. |
| **Expected Result** | Fitur Cerdas Cermat vs Oyen ditampilkan.<br>Terdapat keterangan mengenai permainan.<br>Tersedia tombol Tantang Oyen. |
| **Actual Result** | Pada halaman Mini Games terdapat fitur Cerdas Cermat vs Oyen dengan tombol Tantang Oyen untuk memulai permainan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-134 — Menampilkan Kategori Permainan Mini Games

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-134` |
| **Modul / Fitur** | Lainnya — Mini Games – Kategori Permainan |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan halaman Mini Games menampilkan seluruh kategori permainan yang tersedia. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Perhatikan daftar kategori permainan.<br>Periksa nama permainan pada setiap kategori. |
| **Expected Result** | Terdapat kategori Andalan.<br>Terdapat kategori Bahasa.<br>Terdapat kategori Angka Logika.<br>Setiap kategori menampilkan daftar permainan yang tersedia. |
| **Actual Result** | Halaman Mini Games menampilkan tiga kategori permainan, yaitu Andalan, Bahasa, dan Angka Logika. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-135 — Menampilkan Daftar Permainan Kategori Andalan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-135` |
| **Modul / Fitur** | Lainnya — Mini Games – Kategori Andalan |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan kategori Andalan menampilkan daftar permainan yang tersedia. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Cari kategori Andalan.<br>Periksa seluruh permainan yang ditampilkan. |
| **Expected Result** | Kategori Andalan menampilkan permainan:<br>Basket Oyen.<br>Warung Oyen.<br>Campus Run.<br>Kamus Raksasa. |
| **Actual Result** | Kategori Andalan menampilkan empat permainan, yaitu Basket Oyen, Warung Oyen, Campus Run, dan Kamus Raksasa. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-136 — Menampilkan Daftar Permainan Kategori Bahasa

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-136` |
| **Modul / Fitur** | Lainnya — Mini Games – Kategori Bahasa |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan kategori Bahasa menampilkan daftar permainan yang tersedia. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Cari kategori Bahasa.<br>Periksa seluruh permainan yang ditampilkan. |
| **Expected Result** | Kategori Bahasa menampilkan permainan:<br>Baku atau Bukan.<br>Efektif atau Boros.<br>Pasang Sinonim.<br>Tangkap Ikan.<br>Jembatan Konektor.<br>Detektif Teks. |
| **Actual Result** | Kategori Bahasa menampilkan enam permainan, yaitu Baku atau Bukan, Efektif atau Boros, Pasang Sinonim, Tangkap Ikan, Jembatan Konektor, dan Detektif Teks. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-137 — Menampilkan Daftar Permainan Kategori Angka Logika

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-137` |
| **Modul / Fitur** | Lainnya — Mini Games – Kategori Angka Logika |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan kategori Angka Logika menampilkan daftar permainan yang tersedia. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Cari kategori Angka Logika.<br>Periksa seluruh permainan yang ditampilkan. |
| **Expected Result** | Kategori Angka Logika menampilkan permainan:<br>Deret Detektif.<br>Venn Kuantor.<br>Hitung Kilat.<br>Tebak Kurva.<br>Dadu dan Kartu. |
| **Actual Result** | Kategori Angka Logika menampilkan lima permainan, yaitu Deret Detektif, Venn Kuantor, Hitung Kilat, Tebak Kurva, serta Dadu dan Kartu. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-138 — Menampilkan Keterangan pada Setiap Permainan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-138` |
| **Modul / Fitur** | Lainnya — Mini Games – Informasi Permainan |
| **Account Type** | Akun yang diuji |
| **Tipe / Prioritas** | `UI Testing` \| `Medium` |
| **Test Scenario** | Memastikan setiap permainan pada halaman Mini Games memiliki keterangan mengenai subtes atau aktivitas yang dilakukan. |
| **Preconditions** | Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games.<br>Periksa permainan pada kategori Andalan.<br>Periksa permainan pada kategori Bahasa.<br>Periksa permainan pada kategori Angka Logika.<br>Amati keterangan yang ditampilkan pada masing-masing permainan. |
| **Expected Result** | Setiap permainan menampilkan keterangan mengenai subtes atau aktivitas permainan. |
| **Actual Result** | Setiap permainan pada kategori Andalan, Bahasa, dan Angka Logika memiliki keterangan mengenai subtesnya. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-139 — Menampilkan Batas Kesempatan Bermain Mini Games pada Akun Free

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-139` |
| **Modul / Fitur** | Lainnya — Mini Games – Batas Kesempatan Akun Free |
| **Account Type** | Free |
| **Tipe / Prioritas** | `Functional Testing` \| `High` |
| **Test Scenario** | Memastikan akun Free memiliki batas kesempatan bermain Mini Games sebanyak satu kali per hari pada setiap permainan. |
| **Preconditions** | Pengguna menggunakan akun Free.<br>Pengguna berada di halaman Mini Games. |
| **Test Data** | - |
| **Test Steps** | Buka halaman Mini Games menggunakan akun Free.<br>Perhatikan informasi kesempatan bermain pada permainan yang tersedia.<br>Periksa batas kesempatan bermain yang ditampilkan. |
| **Expected Result** | Sistem menampilkan informasi batas kesempatan bermain untuk akun Free.<br>Setiap permainan memiliki kesempatan bermain sesuai ketentuan akun Free. |
| **Actual Result** | Pada akun Free, setiap permainan memiliki kesempatan bermain satu kali per hari. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-140 — Navigasi ke Halaman Catatan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-140` |
| **Modul / Fitur** | Lainnya — Notes Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan fitur Catatan pada bagian Alat Belajar dan Info mengarahkan user ke halaman Catatan. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Lainnya. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Lainnya.<br>2. Temukan bagian Alat Belajar dan Info.<br>3. Klik fitur **Catatan**.<br>4. Amati halaman yang ditampilkan. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Catatan. |
| **Actual Result** | - Setelah fitur Catatan diklik, user berhasil diarahkan ke halaman Catatan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-141 — Tampilan Empty State pada Halaman Catatan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-141` |
| **Modul / Fitur** | Lainnya — Notes Empty State |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan halaman Catatan menampilkan keterangan ketika user belum memiliki catatan yang tersimpan. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Catatan.<br>- User belum memiliki catatan yang tersimpan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Catatan.<br>2. Pastikan belum ada catatan yang tersimpan.<br>3. Amati tampilan halaman. |
| **Expected Result** | - Sistem menampilkan keterangan **Belum ada catatan**.<br>- Tersedia pilihan **Catatan Baru** pada bagian atas halaman. |
| **Actual Result** | - Halaman Catatan menampilkan keterangan Belum ada catatan.<br>- Tersedia pilihan Catatan Baru pada bagian atas halaman. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-142 — Navigasi ke Halaman Catatan Baru

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-142` |
| **Modul / Fitur** | Lainnya — Create Note Navigation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan tombol Catatan Baru mengarahkan user ke halaman pembuatan catatan. |
| **Preconditions** | - User sudah login.<br>- User berada di halaman Catatan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Catatan.<br>2. Klik tombol **Catatan Baru** pada bagian atas halaman.<br>3. Amati halaman yang ditampilkan.<br>4. Identifikasi kolom input yang tersedia. |
| **Expected Result** | - Sistem mengarahkan user ke halaman Catatan Baru.<br>- Halaman menampilkan dua kolom input, yaitu:<br>  - **Judul (boleh kosong)**.<br>  - **Tulis apa yang mau kamu ingat**. |
| **Actual Result** | - Setelah tombol Catatan Baru diklik, user berhasil diarahkan ke halaman Catatan Baru.<br>- Halaman menampilkan kolom Judul (boleh kosong) dan Tulis apa yang mau kamu ingat. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-143 — Validasi Penyimpanan Catatan dengan Kedua Kolom Kosong

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-143` |
| **Modul / Fitur** | Lainnya — Empty Note Validation |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Negative` \| `High` |
| **Test Scenario** | Memastikan sistem menolak penyimpanan catatan ketika kolom judul dan isi sama-sama kosong. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom Judul dan Tulis apa yang mau kamu ingat dalam keadaan kosong. |
| **Test Data** | - |
| **Test Steps** | 1. Biarkan kolom **Judul** kosong.<br>2. Biarkan kolom **Tulis apa yang mau kamu ingat** kosong.<br>3. Klik tombol **Simpan**.<br>4. Amati pesan yang ditampilkan oleh sistem. |
| **Expected Result** | - Sistem tidak menyimpan catatan.<br>- Sistem menampilkan pesan validasi **Tulis judul atau isi catatan dulu.** |
| **Actual Result** | - Sistem tidak menyimpan catatan ketika kedua kolom kosong.<br>- Sistem menampilkan pesan **Tulis judul atau isi catatan dulu.** |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-144 — Menyimpan Catatan dengan Judul Saja

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-144` |
| **Modul / Fitur** | Lainnya — Create Note with Title Only |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat menyimpan catatan hanya dengan mengisi kolom judul tanpa mengisi kolom isi. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom Judul dan isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Isi kolom **Judul** dengan teks.<br>2. Biarkan kolom **Tulis apa yang mau kamu ingat** kosong.<br>3. Klik tombol **Simpan**.<br>4. Amati hasil penyimpanan. |
| **Expected Result** | - Sistem menerima dan menyimpan catatan meskipun kolom isi kosong.<br>- Judul catatan tersimpan sesuai dengan teks yang dimasukkan. |
| **Actual Result** | - Catatan berhasil disimpan meskipun hanya kolom Judul yang diisi. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-145 — Menyimpan Catatan dengan Isi Saja

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-145` |
| **Modul / Fitur** | Lainnya — Create Note with Content Only |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat menyimpan catatan hanya dengan mengisi kolom isi tanpa mengisi kolom judul. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom Judul dan isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Biarkan kolom **Judul** kosong.<br>2. Isi kolom **Tulis apa yang mau kamu ingat** dengan teks.<br>3. Klik tombol **Simpan**.<br>4. Amati hasil penyimpanan. |
| **Expected Result** | - Sistem menerima dan menyimpan catatan meskipun kolom judul kosong.<br>- Judul catatan secara otomatis mengikuti kata-kata awal dari isi catatan. |
| **Actual Result** | - Catatan berhasil disimpan meskipun hanya kolom isi yang diisi.<br>- Judul catatan otomatis mengikuti kata-kata awal dari isi catatan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-146 — Menyimpan Catatan dengan Judul dan Isi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-146` |
| **Modul / Fitur** | Lainnya — Create Note with Title and Content |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan user dapat menyimpan catatan ketika kolom judul dan isi sama-sama diisi. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom Judul dan isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Isi kolom **Judul** dengan judul catatan.<br>2. Isi kolom **Tulis apa yang mau kamu ingat** dengan isi catatan.<br>3. Klik tombol **Simpan**.<br>4. Amati hasil penyimpanan. |
| **Expected Result** | - Sistem menerima dan menyimpan catatan.<br>- Judul dan isi catatan tersimpan sesuai dengan data yang dimasukkan oleh user. |
| **Actual Result** | - Catatan berhasil disimpan dengan judul dan isi sesuai dengan data yang dimasukkan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-147 — Menyimpan Catatan dengan Isi Kurang dari 4.000 Karakter

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-147` |
| **Modul / Fitur** | Lainnya — Note Content Character Limit – Valid Input |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan sistem dapat menerima dan menyimpan isi catatan dengan jumlah karakter kurang dari 4.000 karakter. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Isi kolom **Tulis apa yang mau kamu ingat** dengan teks kurang dari 4.000 karakter.<br>2. Klik tombol **Simpan**.<br>3. Amati hasil penyimpanan catatan. |
| **Expected Result** | - Sistem menerima input dengan jumlah karakter kurang dari 4.000.<br>- Catatan berhasil disimpan dengan isi sesuai teks yang dimasukkan. |
| **Actual Result** | - Catatan berhasil disimpan dengan isi kurang dari 4.000 karakter. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-148 — Validasi Isi Catatan Melebihi 4.000 Karakter

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-148` |
| **Modul / Fitur** | Lainnya — Note Content Character Limit – Invalid Input |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Negative` \| `Medium` |
| **Test Scenario** | Memastikan sistem membatasi isi catatan agar tidak melebihi 4.000 karakter. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Isi kolom **Tulis apa yang mau kamu ingat** dengan teks sebanyak 4.000 karakter.<br>2. Coba tambahkan karakter hingga jumlah input melebihi 4.000 karakter.<br>3. Amati respons sistem.<br>4. Klik tombol **Simpan**.<br>5. Periksa isi catatan yang tersimpan. |
| **Expected Result** | - Sistem membatasi input maksimal 4.000 karakter.<br>- Karakter ke-4.001 dan seterusnya tidak dapat dimasukkan.<br>- Catatan yang disimpan tidak melebihi 4.000 karakter. |
| **Actual Result** | - Kolom isi catatan membatasi jumlah karakter maksimal sebanyak 4.000 karakter. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-149 — Pembuatan Judul Otomatis Berdasarkan Isi Catatan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-149` |
| **Modul / Fitur** | Lainnya — Automatic Note Title |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan sistem membuat judul catatan secara otomatis berdasarkan kata-kata awal isi catatan ketika kolom judul dikosongkan. |
| **Preconditions** | - User sudah berada di halaman Catatan Baru.<br>- Kolom Judul dan isi catatan tersedia. |
| **Test Data** | - |
| **Test Steps** | 1. Biarkan kolom **Judul** kosong.<br>2. Isi kolom **Tulis apa yang mau kamu ingat** dengan sebuah kalimat.<br>3. Klik tombol **Simpan**.<br>4. Kembali ke halaman Catatan.<br>5. Amati judul catatan yang berhasil dibuat. |
| **Expected Result** | - Sistem berhasil menyimpan catatan meskipun kolom judul kosong.<br>- Sistem secara otomatis membuat judul berdasarkan kata-kata awal dari isi catatan. |
| **Actual Result** | - Catatan berhasil disimpan.<br>- Judul catatan secara otomatis mengikuti kata-kata awal dari isi catatan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-150 — Menampilkan dan Mencari Catatan

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-150` |
| **Modul / Fitur** | Lainnya — Notes List and Search |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan catatan yang sudah dibuat ditampilkan pada halaman Catatan dan dapat dicari menggunakan kata kunci. |
| **Preconditions** | - User sudah memiliki beberapa catatan yang tersimpan.<br>- User berada di halaman Catatan. |
| **Test Data** | - |
| **Test Steps** | 1. Buka halaman Catatan.<br>2. Amati daftar catatan yang ditampilkan.<br>3. Identifikasi kolom pencarian catatan.<br>4. Klik kolom pencarian.<br>5. Masukkan kata kunci yang terdapat pada salah satu catatan.<br>6. Amati hasil pencarian.<br>7. Coba lakukan pencarian menggunakan kata kunci yang berbeda. |
| **Expected Result** | - Sistem menampilkan daftar catatan yang sudah dibuat.<br>- Kolom pencarian dapat menerima input teks.<br>- Sistem menampilkan catatan yang sesuai dengan kata kunci pencarian. |
| **Actual Result** | - Catatan yang sudah dibuat berhasil ditampilkan pada halaman Catatan.<br>- Kolom pencarian dapat digunakan untuk memasukkan kata kunci.<br>- Sistem berhasil mencari dan menampilkan catatan yang sesuai dengan kata kunci. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-154 — Membatalkan Penghapusan Catatan melalui Popup Konfirmasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-154` |
| **Modul / Fitur** | Lainnya — Catatan |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan pengguna dapat membatalkan proses penghapusan catatan melalui popup konfirmasi. |
| **Preconditions** | - Pengguna berada di halaman Catatan.<br>- Minimal terdapat satu catatan yang sudah dibuat. |
| **Test Data** | - |
| **Test Steps** | 1. Buka salah satu catatan.<br>2. Gulir halaman hingga menemukan opsi **Hapus Catatan**.<br>3. Ketuk **Hapus Catatan**.<br>4. Pada popup konfirmasi, ketuk **Batal**. |
| **Expected Result** | - Popup konfirmasi tertutup.<br>- Proses penghapusan dibatalkan.<br>- Catatan tetap tersimpan dan masih tersedia pada daftar catatan. |
| **Actual Result** | Popup konfirmasi tertutup setelah tombol **Batal** ditekan. Catatan tetap tersimpan dan tidak terhapus. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

### TC-155 — Menghapus Catatan setelah Konfirmasi

| Field | Detail |
| :--- | :--- |
| **Test Case ID** | `TC-155` |
| **Modul / Fitur** | Lainnya — Catatan |
| **Account Type** | Belum dipastikan |
| **Tipe / Prioritas** | `Positive` \| `Medium` |
| **Test Scenario** | Memastikan catatan berhasil dihapus setelah pengguna mengonfirmasi penghapusan. |
| **Preconditions** | - Pengguna berada di halaman Catatan.<br>- Minimal terdapat satu catatan yang sudah dibuat. |
| **Test Data** | - |
| **Test Steps** | 1. Buka salah satu catatan.<br>2. Gulir halaman hingga menemukan opsi **Hapus Catatan**.<br>3. Ketuk **Hapus Catatan**.<br>4. Pada popup konfirmasi, ketuk **Hapus**. |
| **Expected Result** | - Catatan berhasil dihapus.<br>- Catatan tidak lagi muncul pada daftar catatan.<br>- Catatan yang dihapus tidak dapat dibuka kembali dari daftar. |
| **Actual Result** | Catatan berhasil dihapus setelah tombol **Hapus** ditekan dan tidak lagi muncul pada daftar catatan. |
| **Evidence** | - |
| **Notes** | - |
| **Status** | `Pass` |

---

## Bagian 7 — Defect Traceability, Release Governance & Non-Functional Checklist

Bagian ini melengkapi tata kelola rilis tingkat produk (*product-level governance*) untuk seluruh **6 modul (324 Test Case)** pada build **`v1.0.0` (`versionCode=7`, commit `287bbc8`)**.

---

## 7.1 Matriks Traceability TC ↔ Defect / Bug ID (Seluruh 12 TC `Fail` & Temuan Live Kritis)

| Defect ID | TC ID | Modul / Fitur | Ringkasan Defect | Severity | Device / OS | Build | Status Tiket | Target Retest |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| `DEF-OB-01` | `TC-SGN-04` | Onboarding (Personal Info) | Input asal sekolah tidak valid/simbol lolos melalui fallback `Pakai "..."` | `Critical` | Realme 5 Pro / Android 11 (MCP) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `BUG-05` / `BUG-30` | `TC-SGN-05`, `TC-SGN-20` | Onboarding (Personal Info) | Field wajib Asal Sekolah & Tahun Lulus dapat dilewati (*Lewati dulu*) & pilihan tahun lulus terbatas | `High` | Redmi Note 12 Pro (Android 14) / MCP | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P1 |
| `DEF-OB-02` | `TC-SGN-09` | Onboarding (Target University) | Nama universitas & jurusan fiktif lolos via custom input `Pakai "..."` | `Critical` | Realme 5 Pro / MCP | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `DEF-OB-03` | `TC-SGN-10` | Onboarding (Target University) | *Mismatch* jurusan–kampus (`ITB — Kedokteran`) & jurusan tidak otomatis ter-reset saat ganti kampus | `Critical` | Realme 5 Pro / MCP | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `DEF-OB-04` | `TC-SGN-15` | Onboarding (Rencana Belajar) | Rencana pembelajaran belum membedakan secara tepat antar jenis ujian (`TKA`, `SNBT`, `Mandiri`, `Kedinasan`) | `High` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P1 |
| `DEF-OB-05` | `TC-SGN-25` | Onboarding (Target & Exam) | Duplikasi PTN Pilihan 1 = Pilihan 2 via `Pakai "..."` & ujian utama (`UTBK-SNBT`) bisa di-unselect | `Critical` | Realme 5 Pro / MCP | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `DEF-OB-06` | `TC-SGN-26` | Onboarding (Data Sync) | Jumlah hari belajar (`4 hari`) tidak sinkron di layar Perkiraan Skor (*Senin–Jumat*), Beranda awal (*1/3*), & pasca re-login (*1/5*) | `High` | Realme 5 Pro / MCP | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P1 |
| `DEF-HP-01` | `TC-036` | Homepage / Learning Path | Video Playback Mode *Ketuk per Langkah* tetap berjalan otomatis tanpa berhenti menunggu aksi user | `High` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P1 |
| `BUG-13` | `TC-EXC-16`, `TC-EXC-08` | Exercise (Clash) | Tautan `Challenge Friend` kedaluwarsa/rusak/room penuh gagal ditangani & gagal memuat soal | `High` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `DEF-EX-01` | `TC-EXC-18` | Exercise (Full TO & Clash) | Penolakan memulai ujian/match saat perangkat *offline* belum menampilkan guard error yang aman | `High` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P1 |
| `BUG-28` | `TC-PRM-10` | Premium (Subscription) | Kegagalan/pembatalan pembayaran atau putus koneksi saat bayar tidak tertangani bersih sesuai ekspektasi | `Critical` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `BUG-26` | `TC-PRM-29` | Premium (Account Lifecycle) | Akun dengan langganan Premium aktif masih dapat dihapus langsung tanpa blokir & arahan pembatalan Google Play | `Critical` | Redmi Note 12 Pro (Android 14) | `v1.0.0 (vc=7)` | `Open` | Sprint Fix P0 |
| `DEF-OB-07`–`09` | `TC-ONB-09`, `10`, `11` | Onboarding (Skill Scan Live) | Observasi live `mobile-mcp`: timer *leak* di balik modal (`00:54` → `00:26`), `00:00` *stall* tanpa *auto-advance*, & klaim *"5 menit"* vs `7 × 01:00` | `Critical` | Realme 5 Pro / MCP | `v1.0.0 (vc=7)` | `Logged (Pre-Retest)` | Sprint Fix P0 |

---

## 7.2 Evaluasi *Residual Risk* — Modul Exercise & Modul Premium

### A. Modul Exercise (75 Test Case: `4 Pass` · `2 Fail` · `2 Partial` · `12 Evidence Attached` · `55 Not Executed`)

| Risk ID | Area Risiko | Risk Score | Status Risiko Saat Ini | Status Kelayakan (*Go / No-Go*) |
| :---: | :--- | :---: | :--- | :---: |
| `RISK-EX-01` | Gating & Entitlement Free vs Premium (Bypass, Downgrade, Kuota) | `Critical (25)` | `TC-EXC-17` `Pass`; `TC-EXC-13` `Partial` (Learning Center/Mini TO/Full TO belum ada bukti); `TC-EXC-53`, `59`–`61` `Not Executed` | ❌ **NO-GO** |
| `RISK-EX-02` | Integritas Confidence Check & Kalibrasi Analisis Pasca-TO | `Critical (20)` | `TC-EXC-12` `Pass`; `TC-EXC-05` `Partial`; `TC-EXC-03` *Pending Video Triage*; `TC-EXC-52`, `62`–`63` `Not Executed` | ❌ **NO-GO** |
| `RISK-EX-03` | Timer *Server-Authoritative*, Pause/Resume & Penalti Skor TO | `Critical (25)` | `TC-EXC-15` `Pass`; `TC-EXC-06` *Pending Video Triage*; `TC-EXC-22`, `25`, `54`, `64`–`66` `Not Executed` | ❌ **NO-GO** |
| `RISK-EX-04` | Sinkronisasi Mastery Multi-Sumber Exercise ke Learning Path | `Critical (20)` | `TC-EXC-01`, `02`, `04`, `09` *Pending Video Triage*; `TC-EXC-51`, `67`–`68` `Not Executed` | ❌ **NO-GO** |
| `RISK-EX-05` | Isolasi Ledger Learning XP vs Battle Points (BP) & Anti-Farming | `Critical (25)` | `TC-EXC-08`, `10` *Pending Video Triage*; `TC-EXC-27`, `55`–`56`, `69`–`70`, `75` `Not Executed` | ❌ **NO-GO** |
| `RISK-EX-06` | Ketahanan Koneksi (*Offline/Timeout >10 dtk*), Interupsi OS & *Back Stack* | `Critical (20)` | `TC-EXC-16` (`BUG-13`) & `TC-EXC-18` **Fail**; `TC-EXC-58` (`BUG-24`), `71`–`74` `Not Executed` | ❌ **NO-GO** |

### B. Modul Premium (50 Test Case: `5 Pass` · `2 Fail` · `4 Partial` · `8 Evidence Attached` · `31 Not Executed`)

| Risk ID | Area Risiko | Risk Score | Status Risiko Saat Ini | Status Kelayakan (*Go / No-Go*) |
| :---: | :--- | :---: | :--- | :---: |
| `RISK-PR-01` | *Anti Double-Claim*, Transisi Tengah Malam/Timezone & Syarat *Daily Reward* | `Critical (25)` | `TC-PRM-26` *Pending Video Triage*; `TC-PRM-21`, `32`, `38`–`40` `Not Executed` | ❌ **NO-GO** |
| `RISK-PR-02` | Integritas *Ledger*, *Expiry*, Kuota Harian (`1x` vs `3x`) & *Atomic Paw Spin* | `Critical (25)` | `TC-PRM-03` `Pass`; `TC-PRM-14`, `24` `Partial`; `TC-PRM-04`, `12`, `20` *Pending Video Triage*; `TC-PRM-19`, `31`, `41`–`42` `Not Executed` | ❌ **NO-GO** |
| `RISK-PR-03` | Play Billing (`BUG-03`), Batal/Pending Payment, Sync App↔Web & Hapus Akun Aktif | `Critical (25)` | `TC-PRM-02` `Pass`; `TC-PRM-10` (`BUG-28`) & `TC-PRM-29` (`BUG-26`) **Fail**; `TC-PRM-09` `Not Executed` (butuh bukti negatif terpisah); `TC-PRM-30`, `37`, `43`–`45` `Not Executed` | ❌ **NO-GO** |
| `RISK-PR-04` | Konsistensi Matriks `Gratis vs Premium`, FUP AI & *Entitlement* | `High (16)` | `TC-PRM-01`, `08`, `17` `Pass`; `TC-PRM-07` `Partial`; `TC-PRM-11` *Pending Video Triage*; `TC-PRM-33`, `46`–`47` `Not Executed` | ⚠️ **Conditional** |
| `RISK-PR-05` | *Fallback* AI Support (`Navi`/`Tanya Oyen`), Kuota Tutor Gratis & *Back Stack* (`BUG-24`) | `High (16)` | `TC-PRM-16` `Partial`; `TC-PRM-05` *Pending Video Triage*; `TC-PRM-28`, `34`, `48`–`49` `Not Executed` | ⚠️ **Conditional** |
| `RISK-PR-06` | Persetujuan Publikasi (*Opt-In Consent*), Perlindungan PII & *Fallback Testimoni* | `Critical (20)` | Seksi Testimoni belum tampil di build live; `TC-PRM-22`, `36`, `50`–`51` `Not Executed` | ❌ **NO-GO** |
| `RISK-PR-07` | Ketahanan *FAQ* Saat *Offline*/*Timeout* & Akurasi Kebijakan Kritis | `Medium (12)` | `TC-PRM-06` *Pending Video Triage*; `TC-PRM-35`, `52` `Not Executed` | ⚠️ **Conditional** |

---

## 7.3 Product-Level Release Entry & Exit Criteria (Gabungan 6 Modul)

### Entry Criteria (Prasyarat Mulai Siklus Regression / Release Testing)
1. Build kandidat rilis (APK/AAB) tersedia dengan `versionName`, `versionCode`, dan *commit SHA* tercatat jelas.
2. Environment **Staging** aktif dengan akses *Mock Clock / QA Flag*, akun *Google Play Billing License Tester*, dan *seed data* (akun Free, akun Premium aktif, jadwal TO Akbar, serta data Tryout).
3. Seluruh **12 TC `Fail`** (terutama `Critical`: `DEF-OB-01..03`, `05`, `BUG-26`, `BUG-28`) telah memiliki status `Fixed / Ready for QA` pada tracker defect.

### Exit Criteria (Syarat Kelayakan *Go-Live* / *Release Sign-Off*)
1. **Zero Open Critical / Blocker Defects:** `0` TC berstatus `Fail` pada kategori `Critical (20–25)` di seluruh 6 modul (termasuk `BUG-01`, `BUG-03`, `BUG-26`, `BUG-28`, dan anomali timer Skill Scan `TC-ONB-09`–`10`).
2. **Zero Unreviewed Evidence Backlog:** Seluruh **21 TC `Evidence Attached` *(Pending Video Triage)*** dan **6 TC `Partial`** telah dituntaskan ke status definitif (`Pass` / `Fail` / `Waived`).
3. **Cakupan Eksekusi Minimal:** `100%` TC `Critical (P0)` telah dieksekusi dengan *Pass Rate* `100%`; `≥95%` TC `High (P1)` telah dieksekusi dengan *Pass Rate* `≥95%`.
4. **Regresi Modul Stabil Terjaga:** Modul **Homepage** (perbaikan `TC-036` + penutupan 3 `In Progress`), **Insight** (penutupan `TC-074`), dan **Lainnya** (`100% Pass`) tetap bersih tanpa regresi baru.
5. **Keputusan Rilis Saat Ini (`v1.0.0` / `versionCode=7`):** ❌ **NO-GO** *(masih terdapat `6` Critical Fail terbuka, `6` High Fail terbuka, `21` video pending triage, dan backlog `Critical P0` di Onboarding/Exercise/Premium).*

---

## 7.4 Known Issues & Release Waiver Register

Daftar temuan *non-blocker* atau divergensi dokumentasi/UI yang dapat dipertimbangkan untuk **Conditional Waiver** (wajib persetujuan tertulis *Product Manager* & *QA Lead* sebelum rilis):

| Waiver ID | Defect / TC Terkait | Deskripsi Isu | Severity | Mitigasi Sementara | Status Waiver | Approval Owner |
| :---: | :---: | :--- | :---: | :--- | :---: | :--- |
| `WVR-01` | `BUG-04` (`TC-EXC-30`, `TC-PRM-28`) | Inkonsistensi campuran bahasa Indonesia/Inggris (*mixed ID/EN copy*) pada sebagian label sub-fitur Exercise & Premium | `Medium` | Jadwalkan *copy audit pass* terpadu pada minor release `v1.0.1`; pastikan tidak ada istilah hukum/pembayaran yang ambigu | `Proposed` | PM & QA Lead |
| `WVR-02` | `DEF-OB-09` (`TC-ONB-11`) | Klaim durasi *"Hanya 5 menit"* pada interstitial Step 7 vs akumulasi timer aktual `7 × 01:00 = 7 menit` | `Medium` | Selaraskan copy interstitial menjadi *"Sekitar 5–7 menit"* atau sesuaikan timer per soal menjadi `45 detik` pada patch berikutnya | `Proposed` | PM & UX Writer |
| `WVR-03` | `TC-PRM-22`, `TC-PRM-36`, `TC-PRM-51` | Seksi *Testimoni Alumni PTN (v2)* belum ditayangkan pada build live tab `Premium` | `Low` | Pastikan seksi disembunyikan bersih oleh *feature flag* tanpa *empty box/broken placeholder* hingga konten alumni lulus moderasi & *opt-in consent* siap | `Proposed` | PM & Legal/Privacy |

---

## 7.5 Checklist Pengujian Non-Fungsional (Aksesibilitas, Lokalisasi, & Performa)

Untuk menutup celah pengujian non-fungsional di luar skenario fungsional utama, checklist berikut wajib diverifikasi pada setiap kandidat rilis:

| Kategori | ID Check | Kriteria Verifikasi Non-Fungsional | Target Toleransi | Status |
| :--- | :---: | :--- | :--- | :---: |
| **Lokalisasi (ID/EN)** | `NFR-LOC-01` | Konsistensi bahasa Indonesia pada seluruh tombol utama, pesan error jaringan, dialog konfirmasi, dan kebijakan billing (`BUG-04`) | `0` teks *placeholder* (`null`/`undefined`/`Lorem`) & `0` konflik label (`Tanya Oyen` vs `Navi`) | `Not Executed` |
| **Lokalisasi (Format)** | `NFR-LOC-02` | Format mata uang (`Rp`), zona waktu (`WIB`), tanggal jadwal UTBK/TO Akbar, dan pemisah angka konsisten di seluruh modul | `100%` konsisten format `id-ID` | `Not Executed` |
| **Aksesibilitas (Visual)** | `NFR-A11Y-01` | Rasio kontras teks & tombol CTA (*Primary*, *Disabled*, *Error*) serta keterbacaan pada *Font Size Scaling* Android `130%` (tanpa teks terpotong/overlap) | Kontras ≥`4.5:1` (WCAG AA); `0` tombol terpotong pada font `130%` | `Not Executed` |
| **Aksesibilitas (Screen Reader)** | `NFR-A11Y-02` | Seluruh ikon interaktif (*Profile*, *Streak*, *Notifikasi*, *Search*, *Back*, *Bookmark*, *Kirim AI*) memiliki `contentDescription` yang bermakna untuk Android *TalkBack* & area sentuh minimal | Touch target ≥`48 × 48 dp`; `0` *unlabeled button* pada layar inti | `Not Executed` |
| **Performa & Responsivitas** | `NFR-PERF-01` | *Cold start* ke Beranda, perpindahan antar tab (*Beranda / Latihan / Insight / Premium / Lainnya*), dan muat soal Tryout/Drill tanpa *ANR* atau *jank* berat | *Cold start* ≤`4 detik`; *API error/timeout guard* ≤`10 detik`; `0` *ANR*/*Fatal Crash* | `Not Executed` |
