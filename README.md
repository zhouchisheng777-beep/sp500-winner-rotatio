# sp500-winner-rotatio
标普 500 年度涨幅冠军轮动策略 | 2016–2025 全额复投回测与 SPY 对照


仅在第一年投入 **10,000 美元**。每年最后一个交易日收盘清仓，下一年把全部卖出款作为本金。没有新增投入、提款或杠杆。亏损后按实际余额继续。

## 交易规则

1. 以上一年末标普 500 成分股为范围，选出上一完整自然年股价涨幅最高的股票。当年新纳入且有全年行情的股票按全年涨幅比较。
2. 当年第一个交易日按开盘价买入，最后一个交易日按收盘价卖出。即使连续两年选中同一家公司，也先卖出再买入。
3. 年末余额 = 年初余额 × 年末收盘价 ÷ 首日开盘价。逐年传递未取整的余额，仅在展示时四舍五入。
4. SPY 使用相同的初始资金与交易日，作为比较基准。

## 2016–2025 年历史回测

十年末资产 **1,814,636.55 美元**，净利润 **1,804,636.55 美元**，复合年化收益率 **68.22%**。SPY 同期末值为 33,661.08 美元。金额均为美元。

| 持有年 | 股票 | 上年涨幅 | 年初本金 | 当年收益率 | 年末余额 | SPY 年末余额 |
|---|---|---:|---:|---:|---:|---:|
| 2016 | NFLX | 134.38% | 10000.00 | 13.58% | 11357.80 | 11149.18 |
| 2017 | NVDA | 223.85% | 11357.80 | 85.34% | 21051.09 | 13221.08 |
| 2018 | NRG | 132.30% | 21051.09 | 38.61% | 29178.27 | 12336.51 |
| 2019 | AMD | 79.57% | 29178.27 | 154.64% | 74298.48 | 16142.09 |
| 2020 | AMD | 148.43% | 74298.48 | 95.71% | 145410.01 | 18653.65 |
| 2021 | TSLA | 743.44% | 145410.01 | 46.89% | 213585.73 | 23606.46 |
| 2022 | DVN | 178.62% | 213585.73 | 39.35% | 297636.12 | 18954.06 |
| 2023 | OXY | 117.28% | 297636.12 | -4.16% | 285262.49 | 23438.49 |
| 2024 | NVDA | 238.87% | 285262.49 | 172.70% | 777920.14 | 29093.59 |
| 2025 | PLTR | 340.48% | 777920.14 | 133.27% | 1814636.55 | 33661.08 |

2023 年 OXY 亏损后，2024 年用剩余的 285,262.49 美元买入 NVDA。结果高度依赖少数年份。年度数据不能反映持仓期间从高点到低点的最大回撤，历史结果不能保证未来表现。

## 本地复现

在仓库目录用 Python 3.9 或更高版本运行，只需标准库。

```sh
python backtest.py
python backtest.py --initial 5000
python -m unittest -v
```

[annual.csv](annual.csv) 已预先列出历年冠军和成交行情。程序复算这些交易，没有独立扫描每年全部成分股，也不连接券商。更新数据时须先核实历史成分股与排名，按相同列名追加完整年度。也可用 `--data` 指定另一份同格式文件。

- `signal_year` 是选股年，`prior_return_pct` 是该年价格涨幅的百分数，仅供核对。
- `buy_date/open` 和 `sell_date/close` 分别是次年首日开盘及末日收盘。每行按同一股数口径处理拆股。2024 年 NVDA 开盘价按 1 拆 10 从 492.44 折为 49.244。
- `low` 是年内最低价，`spy_open/spy_close` 是基准价格。允许碎股，忽略股息、手续费、滑点、税费及年末现金利息。

## 数据来源

- [TradeIntel 历年涨幅冠军](https://tradeintel.ca/research/buying-last-years-best-sp500-stock) 和 [年度成分股研究](https://cavandonohoe.github.io/annual_sp500_winner.html) 用于核对股票名单。本文使用自己的进出场时间计算收益。
- Macroaxis 年度行情　[NFLX](https://www.macroaxis.com/netflix-stock-price-history) · [NVDA](https://www.macroaxis.com/nvidia-stock-price-history) · [NRG](https://www.macroaxis.com/nrg-energy-stock-price-history) · [AMD](https://www.macroaxis.com/advanced-micro-devices-stock-price-history) · [TSLA](https://www.macroaxis.com/tesla-inc-stock-price-history) · [DVN](https://www.macroaxis.com/devon-energy-stock-price-history) · [OXY](https://www.macroaxis.com/occidental-petroleum-stock-price-history) · [PLTR](https://www.macroaxis.com/palantir-technologies-stock-price-history) · [SPY](https://www.macroaxis.com/market/SPY/SPDR-SP-500/stock-price-history)
- [早期历史日线](https://github.com/saeed349/Deep-Reinforcement-Learning-in-Trading/tree/03917ece161e269098fb0e84a9aac8956683bc7b/Data) 和 [2024 年 NVDA 拆股前价格](https://finbold.com/bitcoin-or-nvidia-what-was-the-better-investment-in-2024/) 用于核对开收盘价。
