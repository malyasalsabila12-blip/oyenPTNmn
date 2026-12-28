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

| Rentang TC | Modul / Halaman |
|---|---|
| TC-001 – TC-052 | Homepage |
| TC-053 – TC-104 | Insight |
| TC-105 – TC-122 | Insight – PTN |
| TC-123 – TC-139 | Lainnya |

**Total dokumentasi sementara: 139 Test Cases.**

## Struktur Folder

```text
test-cases/
├── homepage/
│   └── ...
├── insight/
│   └── shared/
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
- Beberapa test case masih memerlukan pengujian lanjutan.
- TC-140 dan seterusnya akan ditambahkan sesuai perkembangan pengujian.

---

**Project:** Oyen Tembus PTN  
**Testing Method:** Manual Black Box Testing  
**Documentation:** Markdown