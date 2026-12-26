# SOLIDWORKS MCP • Türkçe rehber

SOLIDWORKS’te açık bir parçanın malzemesini, hacmini ve kütlesini sohbet üzerinden sorgulayabilirsiniz. Örneğin iki revizyonu karşılaştırırken önce hangi konfigürasyonun açık olduğuna bakın. Ardından sonuçları SOLIDWORKS’ün **Kütle Özellikleri** penceresiyle karşılaştırın.

[Kurulum ve ilk bağlantı](KURULUM.md) · [Kaynak ve test kanıtları](KANIT.md) · [İngilizce özgün README](README.en.md) · [Araç kataloğu](docs/tools.md)

Bu depo, Soheil ve katkıda bulunanların [soheil-mp/solidworks-mcp](https://github.com/soheil-mp/solidworks-mcp) projesine Türkçe belgeler ekler. C# sunucusu, MCP istemcisinden aldığı çağrıları Windows’ta çalışan SOLIDWORKS’e COM API üzerinden iletir. Araç adları ve parametreleri özgün hâliyle korunmuştur.

**Sürüm 0.1.0, ön sürüm.** Kaynakta 15 grupta 161 araç tanımı bulunuyor. Geliştiriciler SOLIDWORKS 2025 SP1.2 üzerinde 425 canlı testin geçtiğini bildiriyor. Bu paketi hazırlarken araç adlarını ve test sayılarını kaynakta kontrol ettik. Windows’ta derleme veya canlı SOLIDWORKS testi yapmadık. Diğer sürümlerde uyumluluk belirsiz.

## İlk deneme

[Salt okunur bağlantıyı kurun](KURULUM.md), hassas bilgi içermeyen bir örnek parça açın ve istemciye şu isteği verin.

> Önce `sw_status` ve `doc_list` ile bağlantıyı ve açık belgeleri kontrol et. Yalnızca tek parça açıksa `model_info` ve `model_mass` ile malzeme, hacim (mm³) ve kütleyi (kg) getir. Malzeme eksikse belirt. Hiçbir dosyayı değiştirme veya kaydetme.

Açık eskiz varsa kütle sorgusu `SKETCH_STATE` hatası verebilir. Eskizden çıktıktan sonra tekrar deneyin. Birden fazla belge açıksa hedefi belge kimliğiyle belirtin.

## Hangi işte hangi araç kullanılır?

| İş | İlgili araçlar | Kontrol edilecek sonuç |
| --- | --- | --- |
| İki yüz arasındaki mesafeyi ölçmek | `face_list`, `model_measure` | Seçilen yüzler ve mm cinsinden mesafe |
| Bir profil çizip katı oluşturmak | `sketch_start`, `sketch_add`, `feature_extrude` | Parça hacmi ve unsur ağacı |
| Sac açınımı almak | `sheetmetal_export_flat` | DXF veya DWG dosyası, büküm çizgileri |
| Montajdan malzeme listesi çıkarmak | `asm_bom` | Kalemler, adetler ve hariç tutulan bileşenler |
| Teknik resmi incelemek ve dışa aktarmak | `drw_info`, `model_export` | Sayfalar, görünümler ve PDF |
| Analiz yapmak | `sim_static`, `sim_run` | Yükler, sınır koşulları ve sonuç birimleri. Uygun Simulation lisansı gerekir. |

İlk bağlantı yalnızca inceleme araçlarını açar. Modelleme, dışa aktarma ve analiz için ek araç grupları ve işlem yetkisi gerekir. [Araç kataloğunda](docs/tools.md) her çağrının parametreleri ve etkileri açıklanır.

## Çalışmaya başlamadan önce

- Tüm belgeleri kaydedin. Bir oturumda tek ajan çalıştırın. Ajan işlem yaparken aynı oturumda elle düzenleme yapmayın.
- Model sağlayıcısına dosya yolları, geometri, ekran görüntüleri ve özellikler aktarılabilir. İlk denemede yalnızca paylaşma izniniz olan örnek veri kullanın.
- Uzun oturumlarda yavaşlama ve teknik resimde ölçülendirme sorunları bildirilmiş. Geliştirici bir çizim testinde de çağrının takıldığını kaydetmiş. [Bilinen sorunlar](README.en.md#known-issues)

## Lisans ve atıf

Copyright (c) 2026 Soheil and the solidworks-mcp contributors. [MIT lisansı](LICENSE) ve [üçüncü taraf bildirimleri](THIRD-PARTY-NOTICES.md) korunmuştur. Türkçe rehberi ufukefekaya-tr hazırladı. Proje Dassault Systèmes ile bağlantılı değildir ve şirketin resmî desteğini taşımaz. SOLIDWORKS, Dassault Systèmes SolidWorks Corporation’ın ticari markasıdır.
