# Batch OCR pipeline for all projects except 03 and 15
# Usage: .\run_ocr_batch.ps1
# Each entry: video_id, name

$projects = @(
    @{ id = "dsK3lI_tTZw"; name = "01_CHANG_HONGQIAN" },
    @{ id = "yFhmjVGHAHE"; name = "02_DENG_QINWEN" },
    @{ id = "nPnH64C5yq0"; name = "04_DONG_ZHEKUN" },
    @{ id = "sgK9ZG3rAto"; name = "05_FENG_ZIYAO" },
    @{ id = "Mw_oJmesik0"; name = "06_GUO_XINYUE" },
    @{ id = "2Pvzx01ZguU"; name = "07_HE_RUIJIE" },
    @{ id = "zYwT8zov2HU"; name = "08_LI_JIACHENG" },
    @{ id = "DwDoO12pZ2U"; name = "09_LI_WENWEI" },
    @{ id = "7f4b6ZQbQCE"; name = "10_LI_ZHE" },
    @{ id = "HnuYXFHuS1Q"; name = "11_LIU_YE" },
    @{ id = "yba45An3emg"; name = "12_ZHANG_MENGLEI" },
    @{ id = "SyIymYdfbE4"; name = "13_CHEN_YU" },
    @{ id = "6m0PXQv835E"; name = "14_CHEN_ZE" },
    @{ id = "PSAdlhExkKY"; name = "16_HAN_YUXUAN" },
    @{ id = "0rRW2MBiaDY"; name = "17_LUO_LIUJIA" },
    @{ id = "5Tv_1WYnOBM"; name = "18_REN_SHUOBING" },
    @{ id = "iRiwuH5_BeU"; name = "19_WANG_HONGHAO" },
    @{ id = "__0YRpx9H8k"; name = "20_WANG_JIARUI" }
)

$total = $projects.Count
$i = 0

foreach ($p in $projects) {
    $i++
    Write-Host "[$i/$total] Processing $($p.name) ..." -ForegroundColor Cyan
    py cli/pipeline.py $p.id $p.name --no-sheets
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "  FAILED: $($p.name) (exit $LASTEXITCODE)"
    } else {
        Write-Host "  Done: $($p.name)" -ForegroundColor Green
    }
}

Write-Host "`nBatch complete. Check tmp/<name>/ocr_<name>.txt for results." -ForegroundColor Yellow
