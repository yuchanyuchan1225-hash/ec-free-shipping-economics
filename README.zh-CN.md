[English](README.md) | [日本語](README.ja.md) | **简体中文**

# E-commerce Growth | 电商包邮策略与利润分析

以日本电商市场为背景，分析包邮策略对销售增长及订单贡献利润的影响，并提供交互式情景模拟工具。

**Commerce & Data — Case 01 | Web release V3.0**

**Keywords:** E-commerce · CRM · LTV · Customer Acquisition · Customer Retention · Marketing Analytics · AOV · Growth Strategy · Free Shipping · Python

## 工具构成

- [经营案例](index.html)：日本消费品电商的会员激励与配送成本分析。
- [Basic计算器](calculator.html)：配送成本覆盖门槛、订单贡献利润及维持利润所需订单增长率。
- [Advanced模拟器](advanced.html)：策略前后月度贡献利润、付费配送与包邮损益拆分、利润瀑布图、配送成本及毛利率敏感性分析。
- [Python CLI](economics.py)：仅使用Python标准库的独立基础模型。

使用浏览器打开 `index.html`。网页工具支持日语、英语和简体中文，无需安装。

## 分析模型

统一采用同一币种、不含税金额、每单一次配送、基准期全部收取运费的假设。N为订单数，A为商品平均客单价，m为商品毛利率，c为单笔配送成本，f为顾客支付运费，w为包邮订单占比，T为包邮门槛。

- 策略前贡献利润：`N × (A × m + f − c)`
- 策略后贡献利润：`N × (A × m + f × (1 − w) − c)`（采用策略后参数）
- 配送成本覆盖门槛：`ceil(c / m)`（毛利率为正时）
- 包邮门槛处的订单贡献利润：`T × m − c`
- Basic所需订单增长率：策略前单笔贡献利润 ÷ 策略后单笔贡献利润 − 1（策略后单笔贡献利润为正时）。

Advanced允许独立调整订单量、平均客单价及毛利率。付费配送与包邮订单采用相同的策略后平均客单价及毛利率，因此分组结果属于估算，而非实际分组统计。

包邮门槛和包邮订单占比是独立假设。模型不预测需求，也不计算最优门槛。贡献利润不包含未明确建模的支付手续费、包装费、营销费用等，不等于净利润。

## CRM与顾客增长

会员激励与顾客购买行为是本案例的经营背景。顾客获取、顾客留存及顾客生命周期价值（LTV）是中长期CRM策略的评价维度。本工具仅模拟订单及月度贡献利润，尚未实现顾客获取成本、留存率或LTV计算功能。

## Python CLI

需要Python 3.10或以上版本，无需第三方依赖。

```sh
python economics.py --sales 240000 --orders 40 --margin 0.4 --cost 800 --fee 400 --waiver 0.5 --threshold 5000
python -m unittest discover -s tests -v
```

预期结果：策略前贡献利润80,000，策略后72,000，配送成本覆盖门槛2,000，所需新增订单5笔。

CLI固定客单价与毛利率，并将新增订单数向上取整，因此增长率可能与Basic网页连续百分比不同。CLI不是Advanced的执行引擎。`examples/synthetic.csv` 是模拟输入示例，不会被自动导入。

## 数据及局限

案例历史业绩采用区间展示，贡献利润估算依赖成本及毛利率假设。历史期间对比不能证明因果关系。计算器默认值及Python示例均为模拟数据。请使用假设数据或获得授权的汇总数据。

## 反馈

欢迎通过GitHub Issues提交改进建议或可复现的计算问题。请仅使用模拟数据，不要提交顾客记录、企业机密或认证信息。
