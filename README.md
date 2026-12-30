# Manual Testing – Oyen Tembus PTN

## Deskripsi Project

Repository ini berisi dokumentasi hasil pengujian aplikasi **Oyen Tembus PTN** menggunakan metode Manual Testing. Pengujian dilakukan untuk memastikan fitur, navigasi, tampilan, dan fungsi aplikasi berjalan sesuai dengan hasil yang diharapkan.

Pengujian menggunakan pendekatan **Black Box Testing**, yaitu menguji aplikasi berdasarkan input dan output tanpa memeriksa atau mengubah kode sumber aplikasi.

## Tujuan Pengujian

1. Memastikan setiap fitur aplikasi berjalan sesuai fungsinya.
2. Memeriksa navigasi antarhalaman.
3. Mengidentifikasi kesalahan atau ketidaksesuaian pada aplikasi.
4. Memastikan respons aplikasi sesuai dengan tindakan pengguna.
5. Mendokumentasikan hasil pengujian berdasarkan bukti aktual.

## Informasi Pengujian

| Informasi | Keterangan |
|---|---|
| Application | Oyen Tembus PTN |
| Testing Method | Manual Testing |
| Testing Approach | Black Box Testing |
| Testing Type | Functional, UI, Navigation, dan lainnya sesuai kebutuhan |
| Device | Redmi Note 12 Pro |
| Operating System | Android 14 |
| Documentation Format | Markdown (`.md`) |

## Struktur Test Cases

Seluruh dokumentasi test case dari semua fitur dikonsolidasikan ke dalam **satu file tunggal**: [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md).

| Bagian | Rentang / Kode TC | Modul / Halaman | Jumlah TC | Lokasi |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `TC-LOG-01` – `TC-LOG-03`, `TC-SGN-02` – `TC-SGN-27`, `TC-ONB-01` – `TC-ONB-20` | Onboarding, Login & Sign Up | **44** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-1--modul-onboarding-login--sign-up) |
| 2 | `TC-EXC-01` – `TC-EXC-75` | Exercise | **75** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-2--modul-exercise) |
| 3 | `TC-PRM-01` – `TC-PRM-52` | Premium | **50** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-3--modul-premium) |
| 4 | `TC-001` – `TC-052`, `TC-151` – `TC-152` | Homepage & Learning Path | **54** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-4--modul-homepage--learning-path) |
| 5 | `TC-053` – `TC-122`, `TC-153` | Insight & PTN Insight | **71** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-5--modul-insight--ptn-insight) |
| 6 | `TC-123` – `TC-150`, `TC-154` – `TC-155` | Lainnya | **30** | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md#bagian-6--modul-lainnya) |

**Total dokumentasi: 436 ID Test Case numerik unik**, terdiri dari 155 ID di file master dan 281 ID di file Markdown terpisah (TC-156 sampai TC-436).

## Struktur Folder

```text
.
├── README.md
├── PRD_COMPLIANCE_REPORT_OYEN_TEMBUS_PTN.md
├── TEST_CASE_OYEN_TEMBUS_PTN.md   # Master file berisi 324 TC dari 6 modul
├── test-cases/
│   └── Lainnya/
│       └── Shared/                 # TC-156 sampai TC-436 (281 file)
├── evidence/
│   ├── TC-001-...                 # Evidence Homepage / Insight / Lainnya
│   ├── onboarding/                # Evidence TC-LOG & TC-SGN (14 file)
│   ├── onboarding_mcp/            # Evidence eksekusi live mobile-mcp Onboarding (73 file)
│   ├── exercise/                  # Evidence TC-EXC (18 file)
│   └── premium/                   # Evidence TC-PRM (21 file)
├── scripts/
│   ├── push_tc_to_trello.py       # Auto-sync TC ke Trello
│   └── validate_tc_master.py      # Validator otomatis jumlah TC, sinkronisasi status, anchor & evidence
```

## Format Test Case

Setiap test case memiliki informasi berikut:

- **TC ID:** Identitas unik test case.
- **Module:** Modul atau halaman yang diuji.
- **Feature:** Fitur yang menjadi objek pengujian.
- **Account Type:** Jenis akun yang digunakan.
- **Test Scenario:** Skenario pengujian.
- **Test Type:** Jenis pengujian.
- **Priority:** Tingkat prioritas pengujian.
- **Preconditions:** Kondisi awal sebelum pengujian.
- **Test Data:** Data yang digunakan jika diperlukan.
- **Test Steps:** Langkah-langkah pengujian.
- **Expected Result:** Hasil yang diharapkan.
- **Actual Result:** Hasil aktual berdasarkan pengujian.
- **Status:** Status hasil pengujian.
- **Evidence:** Bukti pengujian.
- **Notes:** Catatan tambahan.

## Test Status

| Status | Keterangan |
|---|---|
| PASS | Hasil aktual sesuai dengan hasil yang diharapkan. |
| FAIL | Hasil aktual tidak sesuai dengan hasil yang diharapkan. |
| BLOCKED | Pengujian tidak dapat dilanjutkan karena terdapat hambatan. |
| NOT RUN | Test case belum dijalankan atau fungsinya belum diuji. |

## Testing Guidelines

1. Pengujian dilakukan secara manual melalui aplikasi.
2. Setiap langkah pengujian dilakukan berdasarkan skenario yang telah ditentukan.
3. Actual Result harus ditulis berdasarkan hasil yang benar-benar diamati.
4. Status PASS atau FAIL ditentukan berdasarkan perbandingan Expected Result dan Actual Result.
5. Fitur yang belum diuji tidak boleh langsung dinyatakan PASS.
6. Pengujian dilakukan tanpa mengubah source code aplikasi.
7. Setiap temuan atau ketidaksesuaian dicatat untuk proses evaluasi lebih lanjut.

## Progress Pengujian

Pengujian masih berlangsung dan dokumentasi akan terus diperbarui seiring dengan bertambahnya halaman, fitur, dan skenario yang diuji.

**Current Progress:**
- Sebanyak **436 Test Case** dari seluruh dokumentasi (**Onboarding, Login & Sign Up** 44 TC, **Exercise** 75 TC, **Premium** 50 TC, **Homepage & Learning Path** 54 TC, **Insight & PTN Insight** 71 TC, dan **Lainnya** 30 TC) terdokumentasi dalam file master dan file Markdown terpisah.
- TC-156 sampai TC-436 (281 file) berada di folder `test-cases/Lainnya/Shared/`.
- Progres eksekusi saat ini: **170 Pass**, **12 Fail**, **6 Partial**, **21 Evidence Attached** *(Pending Video Triage)*, **3 In Progress**, dan **112 Not Executed / Not Run**.
- Beberapa test case masih memerlukan pengujian lanjutan dan konfirmasi status akhir.

## Auto-Sync GitHub → Trello (GitHub Actions)

Repository ini dilengkapi workflow [`.github/workflows/sync-trello.yml`](./.github/workflows/sync-trello.yml) dan skrip [`scripts/push_tc_to_trello.py`](./scripts/push_tc_to_trello.py) yang otomatis menyinkronkan seluruh Test Case di [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md) ke Trello setiap kali ada `git push` baru ke branch `main`.

Agar workflow berjalan otomatis, pastikan 3 **Repository Secrets** berikut sudah ditambahkan di **Settings → Secrets and variables → Actions**:
- `TRELLO_API_KEY`
- `TRELLO_TOKEN`
- `TRELLO_BOARD_ID`

---

**Project:** Oyen Tembus PTN  
**Testing Method:** Manual Black Box Testing  
**Documentation:** Markdown
