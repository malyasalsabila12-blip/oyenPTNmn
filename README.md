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

Dokumentasi test case disusun berdasarkan halaman atau modul aplikasi.

| Rentang / Kode TC | Modul / Halaman | Lokasi |
|---|---|---|
| TC-001 – TC-052 | Homepage | [`test-cases/Homepage/`](./test-cases/Homepage) |
| TC-053 – TC-104 | Insight | [`test-cases/Insight/`](./test-cases/Insight) |
| TC-105 – TC-122 | Insight – PTN | [`test-cases/Insight/`](./test-cases/Insight) |
| TC-123 – TC-139 | Lainnya | [`test-cases/Lainnya/`](./test-cases/Lainnya) |
| `TC-LOG-01` – `TC-LOG-02`, `TC-SGN-01` – `TC-SGN-19` (21 TC) | Onboarding, Login & Sign Up | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md) |
| `TC-EXC-01` – `TC-EXC-50` (50 TC) | Exercise | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md) |
| `TC-PRM-01` – `TC-PRM-27` (27 TC) | Premium | [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md) |

**Total dokumentasi sementara: 237 Test Cases** (`139 TC` pada folder `test-cases/` + `98 TC` pada [`TEST_CASE_OYEN_TEMBUS_PTN.md`](./TEST_CASE_OYEN_TEMBUS_PTN.md)).

## Struktur Folder

```text
.
├── README.md
├── TEST_CASE_OYEN_TEMBUS_PTN.md   # 98 TC (Onboarding/Login, Exercise & Premium)
├── evidence/
│   ├── TC-001-...                 # Evidence Homepage / Insight / Lainnya
│   ├── onboarding/                # Evidence TC-LOG & TC-SGN (14 file)
│   ├── exercise/                  # Evidence TC-EXC (18 file)
│   └── premium/                   # Evidence TC-PRM (21 file)
└── test-cases/
    ├── Homepage/
    │   └── ...
    ├── Insight/
    │   └── Shared/
    │       ├── TC-053.md
    │       ├── ...
    │       └── TC-122.md
    └── Lainnya/
        └── Shared/
            ├── TC-123.md
            ├── ...
            └── TC-150.md
```

Catatan: Struktur folder di atas merupakan gambaran pengelompokan dokumentasi. File yang belum diisi atau belum diuji tidak dianggap sebagai test case yang sudah selesai.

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
- TC-001 sampai TC-139 telah memiliki dokumentasi awal.
- `TEST_CASE_OYEN_TEMBUS_PTN.md` telah ditambahkan berisi 98 Test Case lintas modul **Onboarding, Login & Sign Up** (21 TC), **Exercise** (50 TC), dan **Premium** (27 TC) beserta 53 file evidence di `evidence/onboarding/`, `evidence/exercise/`, dan `evidence/premium/`.
- Beberapa test case masih memerlukan pengujian lanjutan.
- TC-140 dan seterusnya akan ditambahkan sesuai perkembangan pengujian.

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