# DIR (YZ beyan) formu taslağı: Egemen

Bu dosya sadece taslaktır, resmî form değildir. `[ ... ]` olan yerleri Egemen kendisi dolduracak.

## 1. Kullanılan araç
- Claude Code (Anthropic). Kod, test, belge yazma ve git commit/push işlerinde kullanıldı.
- 11-16 Aralık'taki günlük işlerin bir kısmı önceden yazılmış zamanlanmış görevlerle, Claude Code tarafından otomatik yapıldı (çoğu sabah 04:00 civarı commit'ler).
- Başka YZ aracı kullanıldıysa: [ Egemen yazacak ]

## 2. YZ ile üretilen dosyalar

| Dosya | YZ'nin yaptığı |
|-------|----------------|
| `memory.py` | Tamamını Claude Code yazdı |
| `vole.py` | Yükleyici, hata kontrolü ve komut satırını Claude Code yazdı. utf-8 ve BOM düzeltmeleri Reşat'ın mesajındaki öneriye göre yapıldı |
| `komutlar_a.py` | 1, 2, 3, D, E, F komutlarını Claude Code yazdı |
| `test_komutlar_a.py` | Denemeleri ve içindeki beklenen değerleri Claude Code yazdı |
| `ornekler/ornek1-3.txt` | Claude Code yazdı |
| `tests/test_bellek.txt` | Claude Code yazdı |
| `tests/test_bellek_expected.txt` | **Beklenen çıktıyı Claude Code hesapladı** (kurallardan adım adım, sonra simülatörle karşılaştırıldı). Egemen'in kâğıtta hesapladığına dair kayıt yok |
| `tests/test_hatali.txt` ve `_expected.txt` | İçerik hocanın videosundan, Reşat'ın mesajıyla geldi. Dosyaya Claude Code geçirdi |
| `README.md` | Ortak arayüz ve açıklamaların çoğunu Claude Code yazdı |
| `rapor/egemen_bolumu.md` | Claude Code yazdı |
| `notlar/egemen_video_metni.md` | Claude Code yazdı |
| `KATKI_GUNLUGU.md` (Egemen satırları) | Claude Code git geçmişinden çıkardı |
| `dir/egemen_dir_taslagi.md` | Bu taslağı da Claude Code yazdı |

**Not:** d3c6dae commit mesajında, README'de ve video metninde beklenen çıktı için "elle hesaplandı" yazıyor. `test_bellek` için bu doğru değil, hesabı YZ yaptı. İş planında "beklenen çıktıyı yalnızca elle hesaplayın" kuralı var. Egemen bunu teslimden önce yönergeden kontrol etmeli.

## 3. Commit listesi (Egemen'in hesabından)

| Commit | Tarih | İçerik | YZ |
|--------|-------|--------|----|
| be5e240 | 08.12 | İlk proje kurulumu | [ Egemen yazacak, kaydı bulunamadı ] |
| 296c638 | 10.12 | Bellek, README | Claude Code |
| a723518 | 10.12 | Yükleyici | Claude Code |
| 812e0a4 | 10.12 | Satır numaralı hata kontrolü | Claude Code |
| 09906c5 | 11.12 | 1, 2, 3, D, E komutları, komut satırı | Claude Code (zamanlanmış) |
| 48a052c | 12.12 | F komutu, örnek programlar | Claude Code (zamanlanmış) |
| f38ffa5 | 12.12 | utf-8 ve BOM düzeltmesi | Claude Code (Reşat'ın önerisiyle) |
| 769b36f | 12.12 | Test programları | Claude Code |
| d3c6dae | 12.12 | Beklenen çıktılar | Claude Code |
| 16df840 | 13.12 | Hatalı dosya testi | Claude Code |
| 68e2c9f | 13.12 | Ek testler, README notu | Claude Code (zamanlanmış) |
| f62ec0e | 13.12 | Fazla testlerin silinmesi | Claude Code (ekip kararıyla) |
| 2434372 | 13.12 | LOAD ERRORS biçimi | Claude Code (videodaki biçime göre) |
| 9b6f634 | 13.12 | Video metni | Claude Code |
| 8a12360 | 14.12 | Kenar durumlar, rapor bölümü | Claude Code (zamanlanmış) |
| 8f43447 | 15.12 | Video metni, ölü kod temizliği | Claude Code (zamanlanmış) |

16 Aralık'taki son işler (README düzeltmesi, katkı günlüğü, bu taslak) da zamanlanmış görevle yapıldı.

## 4. Egemen'in yaptıkları
Kayıtlardan görülenler:
- İşleri ve kod stilini (basit if/else, Türkçe değişken adları) belirledi, günlük görevleri kurdurdu.
- Ekip arkadaşlarının isteklerini ve hocanın videosundaki hata biçimini Claude Code'a iletti.

Gözden geçirme için kayıt yok, o yüzden aşağısı boş. Sadece gerçekten yaptıklarını işaretle:
- [ ] `memory.py` dosyasını okudum ve anlatabilirim
- [ ] `vole.py` dosyasını okudum ve anlatabilirim
- [ ] `komutlar_a.py` dosyasını okudum ve anlatabilirim
- [ ] Testleri kendim çalıştırdım
- [ ] `test_bellek` beklenen çıktısını kâğıtta kendim de hesapladım
- [ ] Rapor bölümünü okudum ve düzelttim
- Kendi yazdığım veya değiştirdiğim yerler: [ ... ]

---

**Bu taslağı kendi formuna kendin aktar ve kontrol et.**
