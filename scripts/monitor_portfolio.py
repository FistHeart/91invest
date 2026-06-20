# -*- coding: utf-8 -*-
"""
91投资模型（2026自动化版本）资产监控与风控哨兵核心
"""
import json
import os

class PortfolioSentinel:
    def __init__(self, config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
        self.slow_assets = self.config['allocation']['core_global_base_90']['engines']['slow_track_3y']['assets']
        self.fast_assets = self.config['allocation']['core_global_base_90']['engines']['fast_track_1y']['assets']
        self.total_budget = self.config['total_budget_cny']

    def print_portfolio_manifest(self):
        """打印 Claude Code 可直接识别的清单"""
        print("\n=== 91投资模型精准标的跟踪清单 (总资金: {:,.0f} CNY) ===".format(self.total_budget))
        print("\n[慢线引擎 - 3年定投 | 占比: 31.5% | 金额: 157,500 CNY]")
        for asset in self.slow_assets:
            print("  - 代码: {} | 品名: {} | 占总资金比: {:.2f}% | 金额: {:,.0f} CNY".format(
                asset['ticker'], asset['name'],
                asset['total_portfolio_weight'] * 100,
                asset['amount_cny']))

        print("\n[快线引擎 - 1年定投 | 占比: 58.5% | 金额: 292,500 CNY]")
        for asset in self.fast_assets:
            print("  - 代码: {} | 品名: {} | 占总资金比: {:.3f}% | 金额: {:,.0f} CNY | 定位: {}".format(
                asset['ticker'], asset['name'],
                asset['total_portfolio_weight'] * 100,
                asset['amount_cny'],
                asset['role']))

        print("\n[卫星量化层 - 占比: 10% | 金额: 50,000 CNY]")

    def check_macro_redlines(self, current_usd_cny):
        """2026年宏观风控检查"""
        print("\n--- 2026 宏观风控红线动态扫描 ---")
        if current_usd_cny < 6.8:
            print("[WARNING] 人民币兑美元已冲破6.8（当前: {}）。强汇率周期下，禁止增配未锁汇的境外美元债基金，严防汇损！".format(current_usd_cny))
        else:
            print("[PASS] 汇率风险处于正常区间。")

if __name__ == "__main__":
    config_file = os.path.join(os.path.dirname(__file__), '../config/portfolio.json')
    sentinel = PortfolioSentinel(config_file)
    sentinel.print_portfolio_manifest()
    sentinel.check_macro_redlines(current_usd_cny=6.75)
