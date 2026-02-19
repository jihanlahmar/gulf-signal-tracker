# 🇲🇦→🇸🇦 Gulf Signal Tracker

> Automated daily Bullish/Bearish/Neutral signals for Morocco-Gulf strategic assets. Built for PIF, ADQ, NEOM, and Gulf family offices.

[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 🎯 What It Does

Tracks Morocco-Gulf investment risk signals:

| Signal | Assets | Source |
|--------|--------|--------|
| Equity Prices | TAQA (ADX) | yfinance |
| FX Rates | MAD/AED, MAD/SAR | ExchangeRate-API |
| Port Logistics | Tanger Med, Dakhla | NewsAPI |
| Commodity Risk | OCP phosphate | NewsAPI |

**Output:** Daily CSV with `BULLISH` / `BEARISH` / `NEUTRAL` signals + plain-English rationale.

---

## 📊 Sample Output
