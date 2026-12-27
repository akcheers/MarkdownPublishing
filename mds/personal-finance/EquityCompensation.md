---
icon: coins
---

# How RSUs and ESOPs Work

<callout type="info" title="Context">
This note explains the shares and share options that employers give as part of pay: what they are, when they become yours, how to turn them into money, and how India taxes them. It covers companies listed in India, foreign parent companies and unlisted startups. Tax rules are those of the Income-tax Act, 2025, for a resident of India. Rates and limits that change are collected in Yearly figures at the end.
</callout>

## Why companies pay in equity

**Equity** means ownership of a company, divided into shares. An employer pays partly in equity for three reasons:

- **It saves cash.** A startup that cannot match a large company's salary can offer a share of its future value instead.
- **It keeps people.** The equity is released over several years, so leaving early means giving some of it up.
- **It aligns interests.** Employees gain when the company's value rises.

The cost to you is uncertainty. Salary has a known value when it is paid. Equity may be worth more or less than expected by the time you can sell it, and in an unlisted company there may be no buyer at all.

## Key terms

| Term | Meaning |
|---|---|
| **Grant** | The company's promise of a number of units, on stated conditions. A grant alone gives you no shares |
| **Vesting** | The point at which a unit becomes yours because you met its condition, usually time worked |
| **Cliff** | A first period in which nothing vests. If you leave before it ends, you receive nothing |
| **Exercise** | Using an option: paying the fixed price and receiving the share |
| **Strike price** (exercise price) | The fixed price per share that an option lets you pay |
| **Exercise window** | The period in which a vested option can be exercised before it expires |
| **Fair market value (FMV)** | What a share is worth on a given date: the market price if listed, a formal valuation if not |
| **Dilution** | The fall in your percentage of the company when it issues new shares |
| **Liquidity event** | An occasion on which unlisted shares can be sold, such as a buyback, an acquisition or an IPO |

## How RSUs work

A **Restricted Stock Unit (RSU)** is a promise to give you one share when a condition is met. You pay nothing for the share. "Restricted" refers to the period before vesting, when you cannot sell or transfer the unit and do not own a share.

At vesting, the unit converts into an actual share in your account. From then on you can hold it or sell it, and you receive any dividends and voting rights.

Because you pay nothing, an RSU has value as long as the share price is above zero. A fall in price makes the grant smaller, but does not wipe it out.

**Double-trigger RSUs** are common in unlisted companies. They need two conditions: time worked, and a liquidity event such as an IPO. The second condition exists because vesting creates a tax bill, and without a market you would have no way to sell shares to pay it.

## How ESOPs work

An **Employee Stock Option Plan (ESOP)** gives you options. An **option** is the right, but not the obligation, to buy a share at the strike price, whatever the share is worth at that time.

<flowchart direction="vertical" spacing="compact" title="Life of an employee stock option">
<node-1 title="Grant" icon="file-text" color="grey">Strike price is fixed. No tax.</node-1>
<node-2 title="Vesting" icon="calendar-check" color="blue">You may now exercise. No tax.</node-2>
<node-3 title="Exercise" icon="key-round" color="orange">You pay the strike price and own the share. Taxed as salary.</node-3>
<node-4 title="Sale" icon="banknote" color="green">You receive money. Taxed as capital gains.</node-4>

<arrows>
1 -> 2 -> 3 -> 4
</arrows>
</flowchart>

The value of an option is the gap between the share price and the strike price. With a strike of ₹100 and a share price of ₹300, exercising gains ₹200. With a share price of ₹80, exercising would mean paying ₹100 for something worth ₹80, so the option is **underwater** and you would leave it unused.

This makes options more sensitive to price than RSUs:

<chart type="line" title="Value of one unit before tax, option strike price ₹100" prefix="₹" x-title="Share price" curve="straight" dots="true">
| Share price | RSU | Option |
|---|---|---|
| ₹50 | 50 | 0 |
| ₹100 | 100 | 0 |
| ₹150 | 150 | 50 |
| ₹200 | 200 | 100 |
| ₹250 | 250 | 150 |
| ₹300 | 300 | 200 |
</chart>

If the price doubles from ₹150 to ₹300, the RSU doubles while the option quadruples. If it falls to ₹100, the RSU keeps two-thirds of its value while the option is worth nothing to exercise.

Two consequences follow:

- **The strike price matters as much as the number of options.** 1,000 options with a strike close to the current value are worth far less than 1,000 options with a strike of ₹1.
- **You hold a right, not a share, until you exercise.** Options carry no dividends or votes.

## RSU, ESOP and ESPP compared

An **Employee Stock Purchase Plan (ESPP)** is a third type. You buy shares with money deducted from your salary, usually at a discount to the market price. Some plans apply the discount to the lower of the prices at the start and end of the period, which raises the gain when the price has gone up.

| | RSU | ESOP | ESPP |
|---|---|---|---|
| **What you get** | A share at vesting | A right to buy at a fixed price | A share at a discount |
| **What you pay** | Nothing | The strike price | The discounted price |
| **If the price falls** | Worth less | May be worth nothing | The discount cushions the fall |
| **Your decision** | When to sell | When to exercise, then when to sell | Whether to join, then when to sell |
| **First tax** | At vesting | At exercise | At purchase, on the discount |
| **Usual employer** | Large listed companies | Startups and Indian companies | Large listed companies |

The label is not always exact. Many Indian companies offer "RSUs" that are legally options with a very low strike price, such as the share's face value of ₹1 or ₹10. You then have to exercise them, and they can expire if you do not. The scheme document shows which kind you have.

## Vesting schedules

A common schedule is four years with a one-year cliff: 25% vests after the first year, and the rest vests monthly or quarterly. Variations include:

- **Uneven vesting:** more units vest in later years, for example 10%, 20%, 30% and 40%. The headline grant overstates what you receive if you leave early.
- **Performance vesting:** units vest only if the company or the employee reaches a target.
- **Refresher grants:** new grants made in later years, each with its own schedule. Without them, your yearly pay falls when the first grant finishes vesting.

For options issued by an Indian company, the law requires at least one year between grant and vesting. A foreign parent's plan follows that country's rules, so its first vesting can come sooner.

**Vesting and expiry are separate.** Vested options that you do not exercise within the exercise window lapse, even while you are still employed.

## Turning equity into money

### Shares of a listed company

<steps>
<step title="Confirm that the shares are yours">RSU shares arrive in your account after vesting. Options must be exercised first. Indian shares go to a demat account (an electronic share account). Shares of a foreign parent usually go to an account with the broker chosen by the employer.</step>
<step title="Check whether you may trade">Employers often close trading for employees around financial results. Trading while you hold unpublished, price-sensitive information is illegal even when the window is open.</step>
<step title="Sell the shares">Place the order with the broker, and choose which lot to sell if it allows this. Each vesting date is a separate lot with its own cost and holding period.</step>
<step title="Move the money">For Indian shares, the money reaches your linked bank account. From a foreign broker, request a wire transfer to your Indian bank account, and compare the wire fee and the exchange rate margin.</step>
<step title="Save the records">Keep the sale confirmation and, for a foreign transfer, the bank's inward remittance advice.</step>
</steps>

Many plans also offer a **cashless exercise**: the broker exercises your options, sells the shares immediately, and pays you what is left after the strike price, tax and fees. It removes the need for cash up front, but you keep no shares.

### Shares of an unlisted company

Unlisted shares have no open market, so you usually wait for one of these:

| Route | How it works | What to check |
|---|---|---|
| **Company buyback** | The company buys back shares, or cancels vested options for cash | Who is eligible, and how much you may sell |
| **Secondary sale** | An investor buys shares from employees, often during a funding round | Whether the company must approve the buyer. Many can refuse, or have the first right to buy |
| **Acquisition** | The buyer pays cash, or swaps your units for its own | What happens to unvested units, and how much investors are paid first |
| **IPO** | The shares become tradable on an exchange | Whether a lock-in applies |

An IPO in India normally locks in shares held by earlier investors for some months. Shares allotted to employees under an ESOP scheme are exempt if the company made the required disclosures, although the scheme itself can impose a lock-in. IPOs abroad usually involve a contractual lock-up that does cover employees.

There is no guarantee that any of these will happen. Until one does, treat unlisted equity as a possible gain, not as savings.

## How they are taxed in India

There are two separate taxes, because two separate things happen: your employer pays you in shares, and later you make a gain or loss as an investor.

| Event | RSU | ESOP |
|---|---|---|
| Grant | No tax | No tax |
| Vesting | **Salary tax** on the full FMV | No tax |
| Exercise | Not applicable | **Salary tax** on FMV minus strike price |
| Sale | **Capital gains tax** on sale price minus FMV already taxed | **Capital gains tax** on sale price minus FMV already taxed |

### First tax: salary

The benefit is a **perquisite**, meaning a non-cash benefit from employment that is taxed as salary:

> Taxable perquisite = (FMV on the date of exercise − price you paid) × number of shares

For an RSU, the price paid is zero and the vesting date takes the place of the exercise date. The amount is added to your salary and taxed at your slab rate. A large vesting can therefore push part of your income into a higher slab, or into the income levels where a surcharge applies.

FMV depends on where the share is listed:

- **Listed in India:** the average of that day's opening and closing prices.
- **Not listed in India:** a value set by a merchant banker (a SEBI-registered valuer), dated no more than 180 days before exercise. In law this also covers shares listed only abroad, though employers commonly start from the foreign market price.

Use the value that your employer reports, because it becomes your cost for the second tax.

### How the employer collects it

The employer must deduct this tax, but the benefit arrives as shares, not cash. The usual methods are:

- **Sell to cover:** some of the shares are sold at vesting, and the money pays the tax. You receive the rest.
- **Net settlement:** the company keeps some shares and pays the tax itself in cash.
- **Salary deduction or your own payment:** common in unlisted companies, where shares cannot be sold.

If fewer shares arrive than vested, this is the usual reason. The perquisite is still calculated on *all* the vested shares.

### Second tax: capital gains

> Capital gain = sale price − FMV used for the first tax − selling costs

Your cost is the FMV that was already taxed, not zero and not the strike price. Using the wrong cost would tax the same amount twice. If you sell for less than the FMV, you have a **capital loss**, which can reduce tax on other capital gains but not on salary.

The holding period starts when the shares are **allotted or transferred to you**, not at grant or vesting of an option. The tax then depends on where the shares are listed (see Yearly figures for rates and periods):

| Shares | Sold after a short holding period | Sold after a long holding period |
|---|---|---|
| **Listed in India**, sold on the exchange | Special short-term rate | Long-term rate, only on gains above a yearly exempt amount |
| **Unlisted, or listed only abroad** | Your slab rate | Long-term rate, with no exempt amount |

Shares of a foreign company count in the second row even if they trade on a major exchange such as Nasdaq. The law gives the shorter holding period only to shares listed *in India*.

A company **buyback** of your shares is also taxed as capital gains since April 2026. Buybacks between October 2024 and March 2026 were taxed as dividends, so older articles describe a different result. If the company instead pays cash to cancel *options* you never exercised, the treatment is not settled: high courts have disagreed on related payments.

### Deferral for eligible startups

Exercising options in an unlisted company can create a tax bill with no cash to pay it. For this reason, employees of an **eligible startup** can pay the salary tax later. It falls due within 14 days of the earliest of:

- the end of the deferral period (see Yearly figures),
- the date you sell the shares,
- the date you leave the company.

An eligible startup must hold a certificate from the Inter-Ministerial Board. General recognition as a startup by the government is not enough, and most recognised startups do not have the certificate, so ask your employer. The tax is still calculated at the FMV on exercise, even if the shares later fall.

### Worked example: RSUs

*Tax year 2026-27, new regime, 30% slab. Cess (an extra charge of 4% of the tax) makes the rate 31.2%. Surcharge is ignored.*

100 RSUs of a foreign parent vest when the share is worth ₹5,000.

| Step | Calculation | Amount (₹) |
|---|---|---|
| Added to salary | 100 × 5,000 | 5,00,000 |
| Salary tax | 31.2% of 5,00,000 | 1,56,000 |
| Shares sold to cover tax | 1,56,000 ÷ 5,000, rounded up | 32 shares |
| Shares you keep | 100 − 32 | 68 shares |

You later sell the 68 shares at ₹6,500, a gain of ₹1,500 each, or ₹1,02,000 in total.

| If sold | Rate with cess | Tax on the gain (₹) |
|---|---|---|
| Within 24 months | 31.2% | 31,824 |
| After 24 months | 13% | 13,260 |

If the same shares were listed in India and sold after 12 months, the gain would fall within the yearly exemption of ₹1,25,000. With no other such gains that year, the tax would be zero.

### Worked example: ESOPs

*Same assumptions, in an unlisted Indian company without startup deferral.*

You exercise 1,000 options with a strike price of ₹100 when the FMV is ₹600, and sell more than 24 months later at ₹900.

| Step | Calculation | Amount (₹) |
|---|---|---|
| Paid to exercise | 1,000 × 100 | 1,00,000 |
| Added to salary | 1,000 × (600 − 100) | 5,00,000 |
| Salary tax | 31.2% of 5,00,000 | 1,56,000 |
| **Cash needed at exercise** | 1,00,000 + 1,56,000 | **2,56,000** |
| Sale proceeds | 1,000 × 900 | 9,00,000 |
| Capital gains tax | 13% of 1,000 × (900 − 600) | 39,000 |
| **Net gain** | 9,00,000 − 2,56,000 − 39,000 | **6,05,000** |

<callout type="warning" title="The same exercise can lose money">
If the company's value falls and you can sell only at ₹200, you receive ₹2,00,000 after spending ₹2,56,000, a loss of ₹56,000. The salary tax is not refunded, because it was charged on the value at exercise. The ₹4,00,000 capital loss helps only if you have capital gains to set it against.
</callout>

## Shares of a foreign parent company

Working for the Indian arm of a foreign company adds four issues. The examples use the US, the most common case.

### Dividends and foreign tax credit

The US withholds tax on dividends paid to foreign holders. Filing **Form W-8BEN** with the broker declares that you live in India and applies the lower rate in the India–US tax treaty.

India taxes the same dividend at your slab rate. To avoid paying in full twice, claim a **foreign tax credit** for the US tax by filing **Form 44** (Form 67 before April 2026). The credit cannot exceed the Indian tax on that income.

The US generally does not tax non-residents on gains from selling shares. India does.

### Exchange rates

Indian tax is calculated in rupees, using the State Bank of India's **telegraphic transfer buying rate**, the rate at which it buys foreign currency. For salary, dividends and capital gains, the rate is the one on the last day of the month *before* the month of the event. The rate your broker or bank gives you is not the one used for tax, so small differences are normal.

### Reporting foreign assets

If you are *resident and ordinarily resident*, the status of most people settled in India, you must list foreign shares in **Schedule FA** of your income tax return. Three points cause most errors:

- **You report holdings, not only sales.** Vested shares must be listed every year, even if you sold nothing and even if tax was deducted at vesting. Unvested RSUs are not yet yours and are not listed.
- **The schedule follows the calendar year**, January to December, while the rest of the return follows April to March.
- **The return form must include the schedule.** ITR-1 and ITR-4 do not, so use ITR-2, or ITR-3 if you have business income.

Penalties fall under the Black Money Act and are large compared with the effort of reporting. Smaller holdings are exempt from the penalty, but not from the duty to report.

### Foreign exchange rules

Under **FEMA**, India's foreign exchange law, you may receive shares under a foreign parent's employee plan without a limit on the amount. For holdings below 10% of the company, the employer files the related report with the Reserve Bank of India.

There is no deadline for selling the shares. Once you sell, though, the cash should not sit idle in the foreign account: bring it to India or reinvest it abroad within the permitted period. Money you send from India to pay a strike price counts towards your yearly limit for sending money abroad (the **Liberalised Remittance Scheme**). An RSU vesting sends nothing out, so it does not.

### US estate tax

The US taxes certain US assets when their owner dies, including shares of US companies held by people who live elsewhere. The threshold for non-residents is low, and India has no estate tax treaty with the US to raise it. For a large holding, this is a separate reason to sell and diversify, and to make sure your family knows the account exists.

## Leaving the company

| What you hold | What usually happens when you leave |
|---|---|
| **Unvested units** | They lapse on your last day |
| **Vested RSU shares** | They are yours and are not affected |
| **Vested options** | You must exercise within a limited window, often 30 to 90 days, or lose them |
| **Shares from exercised options** | They are yours, though an unlisted company may have a right to buy them back |

The exercise window is the costliest rule to miss. It can force you to choose, within weeks, between paying the strike price plus tax for shares you cannot sell, and losing the options. Some companies allow several years. Leaving also ends the startup tax deferral.

Other terms to look for:

- **Good and bad leaver clauses:** the scheme may treat resignation or redundancy differently from dismissal for misconduct, which can cancel even vested options.
- **Death or permanent incapacity:** under Indian ESOP rules, unvested options vest immediately if an employee dies in service, passing to the nominee or legal heirs, or suffers permanent incapacity.
- **Acceleration:** a clause that vests units early when the company is acquired. *Single-trigger* needs only the acquisition. *Double-trigger* also needs you to lose your job because of it.

If you plan to resign, compare your last day with the next vesting date first. Notice periods usually count as employment, but the scheme decides.

## Judging an offer

Convert the grant into a yearly figure before comparing it with salary:

> **RSUs:** (units × current share price) ÷ vesting years
>
> **Options:** (units × (current FMV − strike price)) ÷ vesting years

Then adjust for certainty. RSUs of a listed company can be sold on the day they vest, so they are close to cash that varies with the share price. Options in an unlisted company need the company to grow, a chance to sell, and your continued employment until then, so they deserve a heavy discount.

For an unlisted company, two details can make the headline figure misleading:

- **A number of units means nothing alone.** 10,000 options are 1% of a company with 10 lakh shares and 0.01% of one with 10 crore. Ask for the percentage on a **fully diluted** basis, which counts all options and convertible securities as shares.
- **Investors are often paid first.** They usually hold *preference shares*, which return their investment before ordinary shareholders receive anything. If investors are owed ₹100 crore and the company sells for ₹120 crore, only ₹20 crore may be left for everyone else. The valuation in the news is based on the investors' share price, and employee shares can be worth less.

Questions to ask the employer:

1. Are these RSUs or options, and what is the strike price?
2. What is the vesting schedule, and is there a cliff?
3. What is the latest FMV, and when was it set?
4. What percentage of the company is this, fully diluted?
5. How long can I exercise after leaving?
6. Has the company run buybacks before, at what price, and for whom?
7. Does it hold the certificate for startup tax deferral?
8. Is the grant fixed as a number of units or as an amount of money, and on what date is that amount converted?

## Decisions after vesting

### Hold or sell

At vesting, an RSU has already been taxed on its full value. Selling at once therefore creates little or no further tax, and holding does not avoid the tax already charged. The decision is the same as for any investment:

> If you had received this amount as a cash bonus, would you use it to buy your employer's shares?

If not, holding them is hard to justify. Waiting for the lower long-term rate is a weak reason alone: the lower rate applies only to the gain made *after* vesting, while a fall in price affects the whole holding.

### Concentration risk

Your salary already depends on your employer. If your savings do too, one bad event can cost you both at the same time, and share prices tend to fall in the same conditions that cause layoffs. A common guideline is to keep any single share below about 5–10% of your investments. Selling a fixed proportion at every vesting achieves this without having to predict the price.

### When to exercise options

| Situation | Reasoning |
|---|---|
| **Listed company** | Waiting keeps your cash free while you still gain from a price rise. Exercise before the options expire, or when you want to sell |
| **Unlisted, low strike price, FMV still close to it** | Exercising early means little tax now and an earlier start to the holding period. You may lose the strike price if the company fails |
| **Unlisted, FMV far above the strike price** | The tax is large and the shares cannot be sold. Waiting for a liquidity event is usually safer, if the exercise window allows it |

Spend only what you can afford to lose on exercising unlisted options. Borrowing to exercise turns a paper gain into a real debt.

## Common mistakes

- **Counting unvested or unlisted equity as savings** when taking a loan or planning a purchase.
- **Assuming the tax deducted at vesting covers everything.** Capital gains and dividends are yours to report, and may require advance tax during the year.
- **Using zero or the strike price as the cost** when calculating capital gains.
- **Treating foreign-listed shares like Indian ones** and applying the shorter holding period or the yearly exemption.
- **Leaving foreign shares out of Schedule FA** because nothing was sold.
- **Letting vested options expire**, especially after changing jobs.
- **Judging a grant by the number of units** without the strike price and the total share count.

## Records and tax-time checklist

Keep these for as long as you hold the shares, and for several years after selling:

- the grant letter and scheme rules,
- each vesting or exercise statement, showing the date, FMV, exchange rate and shares sold for tax,
- the employer's salary tax certificate and perquisite statement (previously Form 16 and Form 12BA),
- broker statements for sales and dividends,
- bank records of money brought into India.

Before filing your return:

- [ ] The perquisite in the employer's certificate matches your vesting or exercise statements.
- [ ] Every sale is reported, including shares sold to cover tax.
- [ ] The cost of each lot is the FMV already taxed as salary.
- [ ] Dividends are reported before foreign tax was withheld.
- [ ] Form 44 is filed if you are claiming a foreign tax credit.
- [ ] Schedule FA lists all foreign shares held in the calendar year, and the broker account.
- [ ] Capital losses are reported and the return is filed on time, so that they can be carried forward.
- [ ] Nominees are up to date in the demat and broker accounts.

For a large vesting, a cross-border move during the vesting period, or missed disclosures from earlier years, consult a chartered accountant who handles foreign equity.

## Yearly figures (last checked: December 2026)

| Figure | Value | Applies to | Used in | Source |
|---|---|---|---|---|
| Top slab rate, new regime | 30% above ₹24 lakh | Tax year 2026-27 | Both worked examples | [Section 202](https://www.itact2025.org/special-provisions/s202-new-tax-regime-individuals) |
| Holding period to be long-term, listed in India | More than 12 months | Tax year 2026-27 | Second tax; RSU example | [Section 2(101)](https://www.itact2025.org/preliminary/s002-definitions-n-to-z) |
| Holding period to be long-term, unlisted or listed only abroad | More than 24 months | Tax year 2026-27 | Second tax; both worked examples | [Section 2(101)](https://www.itact2025.org/preliminary/s002-definitions-n-to-z) |
| Short-term rate, listed in India | 20% plus cess | Tax year 2026-27 | Second tax | [Section 196](https://www.itact2025.org/special-provisions/s196-stcg-special) |
| Long-term rate, all shares | 12.5% plus cess | Tax year 2026-27 | Second tax; both worked examples | [Section 197](https://www.itact2025.org/special-provisions/s197-ltcg) |
| Yearly exempt long-term gain, listed in India | ₹1,25,000 | Tax year 2026-27 | Second tax; RSU example | [Section 198](https://www.itact2025.org/special-provisions/s198-ltcg-special) |
| Startup tax deferral period | 60 months from the end of the tax year (48 months under the old Act) | From 1 April 2026 | Deferral for eligible startups | [Section 289](https://www.itact2025.org/assessment/s289-notice-of-demand) |
| IPO lock-in for non-promoter shareholders | 6 months from allotment | Rules as amended to March 2026 | Shares of an unlisted company | [SEBI ICDR, regulation 17](https://www.ipoplatform.com/pdf/SEBI-ICDR.pdf) |
| US tax withheld on dividends | 25% with Form W-8BEN, 30% without | 2026 | Dividends and foreign tax credit | [Vested](https://vestedfinance.com/rsu-esops/blog/w-8ben-form-filling-guide-for-indian-investors-claim-25-tax-treaty-rate-on-us-dividends/) |
| Deadline for Form 44 | 12 months from the end of the tax year | Tax year 2026-27 | Dividends and foreign tax credit | [Rule 76](https://www.itact2025.org/rules/r076-foreign-tax-credit) |
| Penalty for not reporting foreign assets | ₹10 lakh a year. Not applied if foreign assets other than property total ₹20 lakh or less | From 1 October 2024 | Reporting foreign assets | [ITRFA](https://itrfa.in/blog/missed-schedule-fa) |
| One-time disclosure scheme for missed foreign assets (FAST-DS 2026) | Flat ₹1 lakh fee if the income was already taxed | Closes 31 December 2026 | None | [King Stubb & Kasiva](https://ksandk.com/tax/fast-ds-2026-foreign-assets-rsu-esop-disclosure/) |
| Time to bring sale proceeds to India or reinvest | 180 days | 2026 | Foreign exchange rules | [Paasa](https://paasa.com/blog/rsus-under-fema-odi-opi) |
| Yearly limit for sending money abroad | US$250,000 | FY 2026-27 | Foreign exchange rules | [Paasa](https://paasa.com/blog/rsus-under-fema-odi-opi) |
| US estate tax filing threshold for non-residents | US$60,000 of US assets | 2026 | US estate tax | [IRS](https://www.irs.gov/businesses/small-businesses-self-employed/estate-tax-for-nonresidents-not-citizens-of-the-united-states) |
