**English** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

# E-commerce Growth | Free Shipping Economics

A Japanese e-commerce case study and interactive toolkit for evaluating free shipping, sales growth and order contribution.

**Commerce & Data — Case 01 | Web release V3.0**

**Keywords:** E-commerce · CRM · LTV · Customer Acquisition · Customer Retention · Marketing Analytics · AOV · Growth Strategy · Free Shipping · Python

## Explore the toolkit

- [Case study](index.html): Japanese consumer e-commerce, membership incentives and shipping economics.
- [Basic calculator](calculator.html): shipping cost recovery threshold, order contribution and required order growth.
- [Advanced simulator](advanced.html): monthly before-and-after contribution, paid/free shipping breakdown, contribution waterfall and delivery cost sensitivity.
- [Python CLI](economics.py): standalone basic contribution model, using only the Python standard library.

Open `index.html` in a browser. The web interface supports Japanese, English and Simplified Chinese. No installation is required for the web calculators.

## Analytical framework

All monetary inputs should use the same currency and exclude tax. The model assumes one delivery per order and that all baseline orders pay shipping.

Let N = orders, A = average product order value, m = product gross margin, c = delivery cost per order, f = customer shipping fee and w = free shipping order share.

- Baseline contribution: `N × (A × m + f − c)`.
- Scenario contribution: `N × (A × m + f × (1 − w) − c)`, using scenario-specific inputs.
- Shipping cost recovery threshold: `ceil(c / m)`, for positive margin.
- Contribution at the free shipping threshold T: `T × m − c`.
- Basic required order growth: baseline unit contribution divided by scenario unit contribution, minus one, when scenario unit contribution is positive.

The Advanced simulator allows order volume, average order value and gross margin to change independently. Paid and free shipping groups share the same assumed post-campaign average order value and margin; the breakdown is an estimate, not observed segment-level performance.

The shipping threshold and free shipping share are independent assumptions. The model does not predict demand or identify an optimal threshold. Contribution excludes payment fees, packaging, marketing and other costs not explicitly modeled; it is not net profit.

## Python CLI

Requires Python 3.10 or later. No third-party packages required.

```sh
python economics.py --sales 240000 --orders 40 --margin 0.4 --cost 800 --fee 400 --waiver 0.5 --threshold 5000
python -m unittest discover -s tests -v
```

Expected baseline contribution: 80,000; scenario contribution: 72,000; minimum recovery threshold: 2,000; additional orders required: 5.

The CLI holds average order value and margin constant and rounds required additional orders up to whole orders. Its growth rate can therefore differ from the continuous percentage shown in the Basic web calculator. It is not the Advanced web calculator's execution engine. `examples/synthetic.csv` is an illustrative input dataset, not an automatically imported file.

## Data and limitations

The case study presents historical results in ranges. Contribution estimates depend on cost and margin assumptions. Historical comparisons do not establish causality.

Calculator defaults and Python examples are synthetic. Use hypothetical or appropriately authorized aggregate inputs. Do not submit customer records, confidential business data or credentials through GitHub Issues.

## CRM and customer growth

Membership incentives and customer purchasing behavior provide the business context for this case. Customer acquisition, customer retention and customer lifetime value (LTV) are relevant evaluation dimensions for longer-term CRM strategy. The current tools model order-level and monthly contribution, not acquisition cost, retention rates or LTV.

## Feedback

Suggestions and reproducible calculation issues are welcome through GitHub Issues. Please use synthetic examples only.
