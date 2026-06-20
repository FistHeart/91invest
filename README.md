# 91 Investment Model (Precise Ticker Edition)

A code-driven global asset allocation model for AI automation agents (Claude Code, Cursor, etc.), targeting 500,000 CNY total capital in the 2026 macro environment.

## Macro Context (2026)

- Domestic interest rate: < 1.0%
- USD/CNY: < 6.8 (Strong CNY cycle)
- Fed Funds Rate: 3.5%–3.75% (Hawk Hold)

## Portfolio Structure

### Core Base (90% = 450,000 CNY)

**Slow Track — 3-Year DCA (31.5% = 157,500 CNY)**
| Ticker | Name | Weight of Total | Amount (CNY) | Exchange |
|--------|------|-----------------|--------------|----------|
| 159655 | S&P 500 ETF | 15.75% | 78,750 | SZSE |
| 159696 | Nasdaq 100 ETF | 15.75% | 78,750 | SZSE |

**Fast Track — 1-Year DCA (58.5% = 292,500 CNY)**
| Ticker | Name | Weight of Total | Amount (CNY) | Exchange | Role |
|--------|------|-----------------|--------------|----------|------|
| 159307 | High Dividend Low Vol 100 | 23.40% | 117,000 | SZSE | Domestic high-dividend core |
| 513260 | Hang Seng TECH ETF | 11.70% | 58,500 | SSE | HK tech elasticity |
| 513000 | Nikkei 225 ETF | 5.85% | 29,250 | SSE | Regional diversification |
| 518850 | Physical Gold ETF | 8.775% | 43,875 | SSE | Geopolitical hedge |
| BTC | Digital Gold BTC | 8.775% | 43,875 | CRYPTO | Asymmetric digital scarcity option |

### Satellite Quant Layer (10% = 50,000 CNY)

Alpha / Grid / Hedging strategies. Strict capital isolation. Hard stop-loss: 10%–15%.

## Execution Infrastructure

- Fee channel: 万一免五 (near-zero friction)
- BTC cold wallet threshold: $2,000

## Files

- `config/portfolio.json` — Machine-readable allocation config
- `scripts/monitor_portfolio.py` — Sentinel script for portfolio tracking & macro risk scanning
- `docs/README.md` — Full whitepaper (Chinese)
