$mysqlBin = "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
$sqlFile = "C:\Users\LEON\PyCharmMiscProject\erp\seed_data.sql"

# Use --default-character-set to handle Chinese
& $mysqlBin -u root -p1234 --default-character-set=utf8mb4 erp_system -v < $sqlFile 2>&1 | Out-File -FilePath "C:\Users\LEON\PyCharmMiscProject\erp\seed_output.txt" -Encoding UTF8
Write-Output "Done. Check seed_output.txt for results."
