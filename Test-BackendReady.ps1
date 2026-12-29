param(
    [Parameter(Mandatory = $true)][string]$ApiUrl,
    [Parameter(Mandatory = $true)][string[]]$Origins
)

Add-Type -AssemblyName System.Net.Http
$handler = [System.Net.Http.HttpClientHandler]::new()
$handler.UseProxy = $false
$client = [System.Net.Http.HttpClient]::new($handler)
$client.Timeout = [TimeSpan]::FromSeconds(8)
$lastError = ''
try {
    for ($attempt = 0; $attempt -lt 15; $attempt++) {
        $ready = $true
        foreach ($origin in $Origins) {
            $request = [System.Net.Http.HttpRequestMessage]::new('GET', "$ApiUrl/health")
            $null = $request.Headers.TryAddWithoutValidation('Origin', $origin)
            try {
                $response = $client.SendAsync($request).GetAwaiter().GetResult()
                try {
                    $allowed = $response.Headers.GetValues('Access-Control-Allow-Origin') -contains $origin
                    if (-not $response.IsSuccessStatusCode -or -not $allowed) {
                        $lastError = "HTTP $([int]$response.StatusCode), CORS origin $origin"
                        $ready = $false
                    }
                } finally { $response.Dispose() }
            } catch {
                $exception = $_.Exception
                while ($exception.InnerException) { $exception = $exception.InnerException }
                $lastError = "$ApiUrl/health (Origin $origin): $($exception.Message)"
                $ready = $false
            } finally { $request.Dispose() }
            if (-not $ready) { break }
        }
        if ($ready) {
            Write-Host "API and CORS ready at $ApiUrl"
            exit 0
        }
        Start-Sleep -Seconds 1
    }
    Write-Host "API readiness check failed: $lastError"
    exit 1
} finally {
    $client.Dispose()
    $handler.Dispose()
}
