# Kaynak ve test kanıtları

[Türkçe ana sayfa](README.md) · [Kurulum](KURULUM.md) · [Özgün README](README.en.md)

## Hangi sürüm incelendi?

- **Kaynak** · [soheil-mp/solidworks-mcp, main dalındaki seçili commit](https://github.com/soheil-mp/solidworks-mcp/commit/fd03a7f78eba1071eb5b60ce809811db99a8137e), 5 Kasım 2026.
- **Commit** · `fd03a7f78eba1071eb5b60ce809811db99a8137e`
- **Sürüm** · [0.1.0](Directory.Build.props), geliştiricinin [ön sürüm açıklaması](README.en.md).
- **Atıf** · Soheil ve solidworks-mcp katkıcıları. [MIT lisansı](LICENSE) ve [üçüncü taraf bildirimleri](THIRD-PARTY-NOTICES.md) aynen korunur. Türkçe belgeler ile kontrol betiğini ufukefekaya-tr ekledi. Özgün README’nin yalnızca dosya adı değişti.

## Sayıları nasıl kontrol ettik?

| İfade | Kontrol | Sonucun sınırı |
| --- | --- | --- |
| 15 grupta 161 araç | [C# araç tanımlarındaki](src/SolidWorksMcp.Server/Tools) 161 benzersiz adı [katalogdaki](docs/tools.md) 161 başlıkla karşılaştırdık. İki liste eşleşiyor. | İstemcinin gördüğü sayı filtrelere bağlı. Bir adın kaynakta bulunması çalışma garantisi vermez. |
| 425 canlı test | [Özgün tablodaki](README.en.md#live-test-status) 21 satırın toplamı 425. [Kaynakta](tests/SolidWorksMcp.LiveTests) 25 canlı test sınıfında 423 adet `[Fact]` ve bir `[Theory]` için iki [parametre örneği](tests/SolidWorksMcp.LiveTests/ExportLiveTests.cs#L126-L128) var. | 425 vakanın SOLIDWORKS 2025 SP1.2 üzerinde geçtiğini **kaynak geliştiriciler bildiriyor**. Buradaki sayım testlerin sonucunu ölçmez. |
| 17 simülasyon testi | [SimulationLiveTests.cs](tests/SolidWorksMcp.LiveTests/SimulationLiveTests.cs) içinde 17 adet `[Fact]` bulunuyor. | Bunlar 425’e dahildir. [Ek simülasyon testleri](tests/SolidWorksMcp.LiveTests/SimulationExtrasLiveTests.cs) ayrı sınıftadır. Analiz türüne uygun Simulation lisansı gerekir. |

Örneğin [konsol kiriş testi](tests/SolidWorksMcp.LiveTests/SimulationLiveTests.cs) 100 mm uzunluğunda, 10 × 10 mm kesitli bir kirişte uçtaki 100 N kuvvet için yaklaşık 0,2 mm yer değiştirmeyi referans alır. Bu değer testin teorik beklentisidir. Bu depoyu hazırlarken bir çözücü çalıştırmadık.

## Tekrar kontrol edin

Git geçmişiyle klonlanmış depo kökünde Python 3 ile çalıştırın. Ek Python paketi, ağ erişimi veya SOLIDWORKS gerekmez.

```powershell
python dogrula.py
python tools/check_repo.py
```

[dogrula.py](dogrula.py) önce seçili commit’teki 233 dosyayı yerel kopyalarla bayt bayt karşılaştırır. Sonra katalog ve test sayılarını denetler. Windows’ta satır sonları değiştirilmiş dosyalar farklı görünebilir. [Özgün depo denetimi](tools/check_repo.py) belirli dosya türleri ve yerel kullanıcı bilgileri için kontrol yapar.

Sayım yalnızca bu sürümün sınıf düzeni için yazıldı. `LiveTest(fx)` tabanlı ve adı `LiveTests` ile biten sınıfları kapsar. Çevrimdışı sınıflar ile elle çağrılan [bakım yardımcısı](tests/SolidWorksMcp.LiveTests/ProbeTests.cs) dışarıda kalır. Gerçek testler ayrı bir Windows oturumunda, [canlı test koşulları](tests/SolidWorksMcp.LiveTests/LiveFixture.cs) sağlandığında yürütülür.

Bu pakette Windows derlemesi, MCP bağlantı denemesi veya canlı CAD testi yapılmadı. Uzun oturumlarda yavaşlama, teknik resimde ölçülendirme sorunları ve bir çağrının takılması [geliştiricinin bilinen sorunlar listesinde](README.en.md#known-issues) yer alır.
