# Warehouse Automation Sizing & ROI Calculator

Before a warehouse buys goods-to-person robots, someone has to answer a few basic questions: how many robots, how many workstations, what will it cost, and how long until it pays for itself? This tool gives a first-pass answer from a warehouse's order profile.

I work in warehouse automation as a field application engineer and I'm moving toward solutions engineering. I built this to practice the sizing and ROI work an SE does before a deal, starting from a spreadsheet model and turning it into a tested app.

> **All default values describe an illustrative example site.** They are not customer data, a quote, or vendor specifications. Replace them with a real site's numbers from discovery.

Status: in progress. The goods-to-person mode works; see [What's next](#whats-next).

---

## What it does

Takes a warehouse's order profile and operating assumptions and returns:

| Sizing | Finance |
|---|---|
| Peak totes per hour (robot work) | Upfront cost |
| Peak units per hour (picking work) | Annual labor savings |
| Workstations required | Payback period (years) |
| Robots required | ROI over a chosen period (%) |

The app shows a plain-language warning instead of a number when there is no payback (savings of zero or less) or when ROI can't be calculated (upfront cost of zero).

---

## How to run it

Requires **Python 3.13**.

```bash
git clone https://github.com/DJH333/warehouse-sizing-roi-calculator.git
cd warehouse-sizing-roi-calculator

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
python -m streamlit run app.py
```

The app opens at `http://localhost:8501`. Enter values in the sidebar; results update as you type.

### Run the tests

```bash
python -m pytest
```

11 tests cover every calculation against the worked example below, plus the no-payback (zero and negative savings) and zero-upfront-cost edge cases.

---

## The model

Goods-to-person: robots bring totes to picking workstations, and people pick the units. Robot work is counted in **lines** (one tote delivery per line); picking work is counted in **units**.

| Output | Formula |
|---|---|
| Peak totes/hr | orders/day × lines/order ÷ (hours/shift × shifts/day) × peak multiplier |
| Peak units/hr | orders/day × lines/order × units/line ÷ (hours/shift × shifts/day) × peak multiplier |
| Workstations | ceil(peak units/hr ÷ picks per workstation per hr) |
| Robots | ceil((peak totes/hr ÷ totes per trip) ÷ (3600 ÷ cycle time in s × utilization)) |
| Upfront cost | robots × robot cost + workstations × workstation cost + integration cost |
| Annual savings | (pickers − workstations × operators per workstation) × hours/shift × shifts/day × hourly wage × operating days/year |
| Payback | upfront cost ÷ annual savings (none if savings ≤ 0) |
| ROI | (ROI years × annual savings − upfront cost) ÷ upfront cost × 100 |

Workstations and robots are rounded **up**: sizing down means falling behind at peak.

### Worked example (default inputs)

8,000 orders/day · 2.5 lines/order · 1.5 units/line · peak multiplier 1.6 · 2 × 8-hour shifts · 300 days/year · 350 picks/hr per workstation · 4 totes/trip · 300 s cycle · 80% utilization · $40,000/robot · $60,000/workstation · $500,000 integration · 25 pickers · 1 operator/workstation · $28/hr · 3-year ROI period

| Result | Value |
|---|---|
| Peak totes / units per hour | 2,000 / 3,000 |
| Workstations / robots | 9 / 53 |
| Upfront cost | $3,160,000 |
| Annual savings | $2,150,400 |
| Payback | 1.47 years |
| 3-year ROI | 104.2% |

These numbers come from illustrative inputs, not a real site.

---

## Assumptions and sources

Every value is an **assumption**, not a vendor spec. Published case studies are preferred over vendor "up to" marketing figures.

| Assumption | Default | What published sources show |
|---|---|---|
| Peak system throughput | ~2,000 totes/hr (result) | ~1,100 totes/hr (Hai Robotics at WinIT) to 8,265 totes/hr (one large install); mid-size |
| Manual pick rate | 100 units/hr (context) | ~100 picks/hr is a commonly cited conventional-warehouse average |
| Picks per workstation | 350 units/hr | ~300/hr per port (AutoStore case study); systems designed for up to 600; vendors advertise up to 1,000 |
| Totes per trip | 4 | Standard case-handling robot retrieves up to 4 totes per trip (third-party catalog) |
| Robot cost | $40,000 | Likely **low**: third-party catalog lists ~$60,000+ per robot (not official pricing) |
| Workstation cost | $60,000 | Likely **low**: same catalog lists ~$120,000+ (not official pricing) |

Low equipment costs flatter payback and ROI, so treat the defaults as a best case. A realistic check is to rerun with roughly $40k–$80k per robot.

Sources:
- [Bastian Solutions: 3 Key Factors in Goods to Person Throughput Design](https://bastiansolutions.com/blog/3-key-factors-in-goods-to-person-throughput-design)
- [Case study: WinIT Corporation with Hai Robotics](https://www.casestudies.com/company/hai-robotics/case-study/winit-corporation-customer-case-study)
- [Robotics Tomorrow: Simplifying High-Density Warehouse Automation](https://www.roboticstomorrow.com/article/2026/09/simplifying-high-density-warehouse-automation/27042)
- [SupplyChainBrain: JD Logistics adds Hai Robotics ASRS](https://supplychainbrain.com/articles/37795-jd-logistics-adds-automation-robotics-to-its-fulfillment-facility)
- [Supply Chain 24/7: Goods To Person Order Fulfillment](https://www.supplychain247.com/paper/goods_to_person_order_fulfillment/packaging)
- [MMH: Doubling productivity at Outdoor Network (AutoStore)](https://www.mmh.com/article/doubling_productivity_at_outdoor_network/Daifuku)
- [SSI Schaefer: Advanced Pick Stations](https://ssi-schaefer.com/en-de/products/picking-handling/semi-automated-picking/advanced-pick-station-3624)
- [Mecalux: High-Performance Pick Station](https://mecalux.com/warehouse-automation/pick-station)
- [Robotomated: Hai Robotics catalog (third-party, unverified pricing)](https://robotomated.com/manufacturers/hai-robotics)

---

## Design decisions

- **The math is separate from the app.** All calculations live in `sizing/` and never import Streamlit. That keeps them easy to test with pytest, and it means a second mode (packing robots) or an API can reuse `finance.py` without touching the UI.
- **"No payback" is an answer, not an error.** If annual savings come out at zero or below, `payback_period` returns `None` and the app shows a warning instead of a number or a crash. A customer should be able to see "at these inputs, automation doesn't pay back." ROI works the same way when the upfront cost is $0.
- **Inputs have sensible limits.** Shifts, hours, cycle time, totes per trip and utilization can't be set to values that would divide by zero, utilization tops out at 100%, and the peak multiplier can't go below 1 (the busiest day can't be quieter than an average one).
- **One tote delivery per order line.** I don't model batching, where one tote visit serves several orders. That tends to overstate the robot count a little, which is the safer mistake for a first-pass sizing.
- **Results come with their inputs.** The "Inputs used" section on the results page means a screenshot never shows "53 robots" without the assumptions behind it.
- **Spreadsheet first.** I designed the formulas in `docs/sizing_design_worksheet.xlsx` with unit checks and a worked example before writing any code, and the tests check the code against that example.

---

## Limitations

This is a budgetary first pass, not a vendor simulation. Things it doesn't account for yet:

- **Batching / hit rate.** Real systems often serve several orders from one tote visit, which can cut the robot count noticeably.
- **Peak labor.** Savings only count regular pickers. Temps and overtime at peak aren't included, so savings may be understated.
- **Ongoing costs.** No maintenance, support, software or energy costs, so savings may be overstated.
- **Buying only.** No robots-as-a-service (monthly fee) option.
- **Storage.** Racking and storage system cost is folded into the integration cost.
- **Unverified costs.** Equipment prices come from public, third-party figures, not quotes.

---

## What's next

- A sensitivity view: what happens to robots, cost and payback at +30% volume, slower cycle times, or the high end of the cost range
- A packing-robot mode that reuses the same finance module
- Hit-rate and maintenance-cost inputs
- A mock discovery write-up for a fictional warehouse and a short demo
- Later, exposing the calculation as an API endpoint in a larger FastAPI project

---

## Project structure

```
app.py                   Streamlit app: inputs, results, warnings
sizing/
  goods_to_person.py     Throughput, workstation and robot-fleet calculations
  finance.py             Upfront cost, annual savings, payback, ROI
tests/
  test_goods_to_person.py
  test_finance.py
docs/
  sizing_design_worksheet.xlsx   The model designed and checked in a spreadsheet before coding
requirements.txt
```

Built with Python, Streamlit and pytest.

I designed the model and wrote the calculation code and tests myself. Parts of the Streamlit interface were written with help from an AI assistant (Claude), and I reviewed and tested everything.
