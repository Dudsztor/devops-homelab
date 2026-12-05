param(
    [string]$BaseUrl = "http://localhost:8000",
    [int]$TimeoutSec = 5
)

try {
    $health  = Invoke-RestMethod -Uri "$BaseUrl/health"  -TimeoutSec $TimeoutSec
    $version = Invoke-RestMethod -Uri "$BaseUrl/version" -TimeoutSec $TimeoutSec

    [pscustomobject]@{
        BaseUrl = $BaseUrl
        Status  = $health.status
        Version = $version.version
        Service = $version.name
        Checked = Get-Date -Format "s"
    }
}
catch {
    Write-Error "Application at $BaseUrl is not responding: $($_.Exception.Message)"
    exit 1
}
