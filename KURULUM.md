# Windows’ta kurulum ve ilk bağlantı

[README](README.md) · [Kaynak kontrolü](KANIT.md) · [Özgün kurulum betiği](tools/install.ps1)

## 1. Ortamı kontrol edin

Windows 10 veya 11 x64, lisanslı SOLIDWORKS masaüstü kurulumu, Git ve [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) gerekir. Proje [global.json](global.json) ile 10.0.100 veya uyumlu daha yeni bir 10.0 SDK seçer. Geliştiricinin canlı test ortamı SOLIDWORKS 2025 SP1.2’dir.

Özel depoya erişimi olan bir GitHub hesabıyla PowerShell’de çalışın. Parolayı veya erişim belirtecini komuta yazmayın.

```powershell
git --version
dotnet --list-sdks
git clone https://github.com/ufukefekaya-tr/SOLIDWORKS-MCP.git
Set-Location SOLIDWORKS-MCP
dotnet --version
```

Derleme, SOLIDWORKS kurulumunun `api\redist` dizinindeki COM başvuru dosyalarını kullanır. Kurulum farklı bir dizindeyse aşağıdaki yolu kendi kurulumunuza göre ayarlayın. [Derleme ayarları](Directory.Build.props)

```powershell
$env:SOLIDWORKS_DIR = 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS'
Test-Path (Join-Path $env:SOLIDWORKS_DIR 'api\redist\SolidWorks.Interop.sldworks.dll')
```

Sonuç `False` ise klasörü kontrol edin. Lisanslı kurulumdaki dosyalar gerekir.

## 2. Derleyin ve kataloğu doğrulayın

Aşağıdaki komutlar istemci ayarlarını değiştirmeden yeni bir yerel sürüm klasörü oluşturur. İlk derlemede NuGet bağımlılıkları indirilir.

```powershell
$out = Join-Path $env:LOCALAPPDATA ("solidworks-mcp\bin\tr-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
dotnet publish .\src\SolidWorksMcp.Server\SolidWorksMcp.Server.csproj -c Release -o $out
if ($LASTEXITCODE -ne 0) { throw 'Derleme başarısız.' }
$exe = Join-Path $out 'solidworks-mcp.exe'
& $exe --check-catalog
if ($LASTEXITCODE -ne 0) { throw 'Katalog denetimi başarısız.' }
$exe
```

Beklenen çıktı `CATALOG: 161 tools` ile başlayan satır ve `CATALOG: ok` sonucudur. Bu adım yalnızca araç tanımlarını denetler. SOLIDWORKS bağlantısını 4. adımda sınayacaksınız.

## 3. Bir MCP istemcisine bağlayın

İlk denemede [sunucunun salt okunur filtresini](src/SolidWorksMcp.Server/Hosting/Toolsets.cs) kullanın. Aşağıdaki iki yoldan birini seçin.

### Claude Desktop

Aynı PowerShell penceresinde çalıştırın. Komut gerçek dosya yoluyla geçerli bir JSON örneği üretir.

```powershell
@{
  mcpServers = @{
    'solidworks-tr' = @{
      command = $exe
      env = @{
        SWMCP_READ_ONLY = '1'
        SWMCP_TOOLSETS = 'session,documents,inspect'
        SWMCP_VBA = 'off'
      }
    }
  }
} | ConvertTo-Json -Depth 5
```

`%APPDATA%\Claude\claude_desktop_config.json` dosyasının yedeğini alın. Dosya yoksa çıktının tamamını kaydedin. Dosya varsa mevcut `mcpServers` nesnesine yalnızca `solidworks-tr` girdisini ekleyin. Aynı ad kullanılıyorsa yeni bir ad seçin. İstemciyi tamamen kapatıp yeniden açın.

### Claude Code

Aynı PowerShell penceresinde önce `claude mcp list` ile adın boşta olduğunu kontrol edin.

```powershell
claude mcp add --scope user --env SWMCP_READ_ONLY=1 --env "SWMCP_TOOLSETS=session,documents,inspect" --env SWMCP_VBA=off --transport stdio solidworks-tr -- "$exe"
claude mcp get solidworks-tr
```

[Claude Code MCP kılavuzu](https://code.claude.com/docs/en/mcp) ek seçenekleri açıklar. İstemciyi yeniden başlatın. Kaynak projenin [install.ps1](tools/install.ps1) betiği varsayılan olarak aynı adlı kullanıcı kaydını kaldırıp yeniden oluşturur. Bu rehberdeki adımları izlediyseniz betiği ayrıca çalıştırmayın. Yalnızca derleyip kayıt örneği almak isteyenler betiğin `-NoRegister` seçeneğini inceleyebilir.

## 4. Bağlantıyı sınayın

1. İşinizi kaydedin, diğer belgeleri kapatın ve SOLIDWORKS’ü açın. Paylaşabileceğiniz tek bir örnek parça açın.
2. İstemciden yalnızca `sw_help` çağrısını isteyin. Yardım dizini gelirse MCP iletişimi çalışıyor.
3. `sw_status` çağrısında SOLIDWORKS sürümünü ve açık belgeyi kontrol edin. `doc_list` ile doğru parçanın seçildiğini doğrulayın.
4. [Örnek sorguyu](README.md#ilk-deneme) deneyin. Kütle ve hacmi aynı konfigürasyonda, aynı birimlerle karşılaştırın. Salt okunur filtre açıkken `doc_save` gibi yazma araçları listede görünmemelidir.

## Sorun giderme ve kaldırma

| Belirti | Ne yapmalı? |
| --- | --- |
| SDK veya interop dosyası bulunamıyor | `dotnet --list-sdks` çıktısını ve 1. adımdaki yolu denetleyin. |
| Uygulama denetimi dosyayı engelliyor | Kurumunuzun uygulama onay sürecini kullanın. Güvenlik ilkesini kapatmayın. |
| `DIALOG_BLOCKING` ya da `TIMEOUT` | `sw_status` ve `dialog_list` ile bekleyen pencereyi ve önceki işlemin sonucunu inceleyin. Aynı değişikliği tekrar göndermeden önce durumu doğrulayın. |
| Uzun oturumda çizim veya ölçülendirme takılıyor | Çalışmanızı kaydedin. Önce MCP sunucusunu, gerekirse SOLIDWORKS’ü yeniden başlatın. |
| Liste 161’den kısa | Salt okunur mod ve grup seçimi listeyi daraltır. Bu rehberde beklenen davranıştır. |

Kaydı kaldırmak için Claude Code’da `claude mcp remove solidworks-tr -s user` kullanın veya Desktop’ta eklediğiniz girdiyi silin. İstemciyi kapatın. Yalnızca bu kurulumda oluşturduğunuz `tr-…` klasörünü kaldırın. Belge ve yedeklerinizi saklayın.

Model değişikliği yapacaksanız ayrı bir örnek dosya üzerinde çalışın. İzinleri yalnızca gerekli araç grupları için genişletin. `allowEdit:true` mevcut kullanıcı belgesini düzenlemeye, `overwrite:true` dosyanın üzerine yazmaya izin verir. VBA’yı kapalı tutun.
