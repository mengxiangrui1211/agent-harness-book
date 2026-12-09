# 根据 scripts/chapters.json 生成章节与附录骨架文件（重复运行会跳过已存在的文件）
$ErrorActionPreference = "Stop"
$root = Join-Path (Split-Path -Parent $PSScriptRoot) "docs"
$data = Get-Content (Join-Path $PSScriptRoot "chapters.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Write-ChapterFile {
    param($path, $content)
    if (Test-Path $path) { Write-Host "SKIP (已存在) $path"; return }
    [System.IO.File]::WriteAllText($path, $content, $utf8)
    Write-Host "CREATE $path"
}

foreach ($ch in $data.chapters) {
    $dir = Join-Path $root $ch.part
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    $num = "{0:D2}" -f [int]$ch.num
    $file = Join-Path $dir ("{0}-{1}.md" -f $num, $ch.title)
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.AppendLine("---")
    [void]$sb.AppendLine("编号: $num")
    [void]$sb.AppendLine("篇: $($ch.part)")
    [void]$sb.AppendLine("标题: $($ch.title)")
    [void]$sb.AppendLine("状态: 未开始")
    [void]$sb.AppendLine("字数目标: $($ch.target_words)")
    [void]$sb.AppendLine("---")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("# 第 $($ch.num) 章　$($ch.title)")
    [void]$sb.AppendLine("")
    if ($ch.systems -and @($ch.systems).Count -gt 0) {
        [void]$sb.AppendLine("> **Harness 视角**：本章印证 $($ch.systems -join ' / ')。")
        [void]$sb.AppendLine("")
    }
    [void]$sb.AppendLine("## 本章小节")
    [void]$sb.AppendLine("")
    foreach ($s in $ch.sections) { [void]$sb.AppendLine("- [ ] $s") }
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("## 正文")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("（待写作）")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("## Harness 视角小结")
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("（本章对应八系统中的：待填）")
    Write-ChapterFile -path $file -content $sb.ToString()
}

$appendixDir = Join-Path $root "附录"
if (-not (Test-Path $appendixDir)) { New-Item -ItemType Directory -Path $appendixDir -Force | Out-Null }
foreach ($ap in $data.appendices) {
    $file = Join-Path $appendixDir ("{0}-{1}.md" -f $ap.id, $ap.title)
    $content = "---`n编号: 附录$($ap.id)`n篇: 附录`n标题: $($ap.title)`n状态: 未开始`n---`n`n# 附录$($ap.id)　$($ap.title)`n`n（待整理）`n"
    Write-ChapterFile -path $file -content $content
}

Write-Host "`n骨架生成完成。"
