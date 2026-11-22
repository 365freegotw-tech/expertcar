# SuperCar 模擬店家資料產生器

`--shop` 產生 30 位客戶、40 台車、100 張工單、150 種零件及 60 個維修項目的精簡模擬資料。資料日期覆蓋 2024–2026；DBF 以 CP950 寫入，MDB 由 Jackcess 4.0.5 建立。

```bash
python3 tools/synthetic-supercar/generate.py /path/to/synthetic --shop \
  --jdk /path/to/jdk-21 --jars /path/to/jars
```

預設模式保留原有大量資料產生流程：3,000 位客戶、3,500 台車、25,000 張工單、20,000 種零件、1,200 個維修項目。此模式供內部負載驗證使用。

```bash
python3 tools/synthetic-supercar/generate.py /path/to/synthetic \
  --seed 2502026 \
  --jdk /path/to/jdk-21 --jars /path/to/jars
```

預設模式可用 `--customers`、`--vehicles`、`--orders`、`--parts`、`--services` 調整份量。所需 JDK 與 jar 請依本機環境指定路徑；輸出檔不進版控。
