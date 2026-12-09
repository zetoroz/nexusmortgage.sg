# Two versions, chosen after the FOMC statement (9 Dec 2026, 2pm US Eastern = 10 Dec 3am SGT).
#   FED_OUTCOME=hike python3 scripts/new-article.py scripts/articles/fed_december_2026.py
#   FED_OUTCOME=hold python3 scripts/new-article.py scripts/articles/fed_december_2026.py
# Before running, confirm the outcome, the new range and the vote on federalreserve.gov,
# and set FED_VOTE (e.g. "10-2") if you want the vote in the text.
import os
OUTCOME = os.environ.get("FED_OUTCOME", "")
if OUTCOME not in ("hike", "hold"):
    raise SystemExit("set FED_OUTCOME=hike or FED_OUTCOME=hold after checking the FOMC statement")
VOTE = os.environ.get("FED_VOTE", "")
HIKE = OUTCOME == "hike"
RANGE = "4.00% to 4.25%" if HIKE else "3.75% to 4.00%"

SLUG = "fed-rate-hike-december-2026-sora-home-loan" if HIKE else "fed-december-2026-decision-sora-home-loan"
TITLE = ("Fed Hikes Again, Dec 2026: What It Means for Your SORA Loan" if HIKE
         else "Fed Holds Rates, Dec 2026: What It Means for Your SORA Loan")
DESC = (("The Fed raised rates to %s on 9 December 2026. SORA reacts slowly: what it means for floating loans, fixed "
         "rates and when to lock in." % RANGE) if HIKE else
        ("The Fed held rates at %s on 9 December 2026. SORA is still rising: what it means for floating loans, fixed "
         "rates and when to lock in." % RANGE))
OG_TITLE = ("The Fed Raised Rates Again. Here Is What It Does to Your SORA Home Loan" if HIKE
            else "The Fed Held Rates. Here Is Why Your SORA Home Loan Can Still Rise")
OG_DESC = ("3-month SORA is up 0.37 percentage point since May. What the December Fed decision means for floating "
           "and fixed home loans in Singapore, in dollars a month.")
KEYWORDS = ("fed rate hike, fed rate hike december 2026, sora rate, 3m sora, sora home loan, fed rate singapore "
            "mortgage, will sora go up, fixed or floating home loan 2027, fed decision singapore home loan")
SECTION = "Rates & Market"
DATE_HUMAN = "10 December 2026"
DATE_ISO = "2026-12-10"
READ_TIME = "7-minute read"
WORDS = 0
H1 = OG_TITLE
BREADCRUMB_NAME = "Fed December 2026 and SORA"

OG_IMAGE = "https://nexusmortgage.sg/blog/blog-images/fed-dec-2026-hero.png"
OG_IMAGE_ALT = "3-month compounded SORA at 1.42% on 8 December 2026, up from 1.05% in early May"
OG_IMAGE_W = 1344
OG_IMAGE_H = 768
OG_IMAGE_TYPE = "image/png"

if HIKE:
    LEAD = ("<p>On <strong>9 December 2026</strong> (the early hours of 10 December in Singapore), the US Federal "
            "Reserve raised its target range by a quarter point to <strong>%s</strong>%s. It is the second hike of this "
            "cycle, after September's, which ended a run of no increases since 2023.</p>"
            % (RANGE, (", on a %s vote" % VOTE) if VOTE else ""))
    WHAT = ("A Singapore floating loan does not jump overnight. Your rate is set by <strong>SORA</strong>, which MAS "
            "manages through the exchange rate rather than by copying the Fed. Over the next few months, though, the "
            "hike adds pressure on a SORA that was already rising.")
else:
    LEAD = ("<p>On <strong>9 December 2026</strong> (the early hours of 10 December in Singapore), the US Federal "
            "Reserve <strong>held</strong> its target range at <strong>%s</strong>%s, after raising it in September "
            "for the first time since 2023.</p>" % (RANGE, (", on a %s vote" % VOTE) if VOTE else ""))
    WHAT = ("A pause in Washington does not mean a pause in your instalment. Singapore floating loans follow "
            "<strong>SORA</strong>, and SORA has been climbing since May for reasons of its own. A 3-month average "
            "also keeps carrying past increases into your rate for weeks.")

FAQ = [
 ("Does a Fed rate hike raise my Singapore home loan?",
  "Not directly. Singapore floating loans are priced off SORA, the Singapore Overnight Rate Average, and MAS manages "
  "monetary policy through the exchange rate, not by setting an interest rate. US rates influence SORA through money "
  "flows, so a Fed move usually feeds through partly and with a lag."),
 ("How much did SORA move after the September 2026 Fed hike?",
  "On MAS data, 3-month compounded SORA was 1.20% on 16 September 2026, the day of the hike, and 1.23% nine days later, "
  "about 3 basis points higher. By 8 December it was 1.42%. The rise has been steady rather than sudden."),
 ("Why does my floating rate lag SORA moves?",
  "Most packages use 3-month compounded SORA, an average of daily rates over the past three months, and many reset only "
  "every three months. A rise in the daily rate takes weeks to show up in the average, and longer to reach your "
  "instalment."),
 ("Should I switch to a fixed rate now?",
  "It depends on how long you expect rates to stay higher and on the gap between fixed and floating packages. Fixed "
  "packages have already been repriced upward since September, so you pay for certainty. Compare the break-even: how "
  "far SORA would have to rise over the lock-in before the fixed rate comes out cheaper."),
 ("Does the Fed affect the HDB loan rate?",
  "No. The HDB concessionary loan is pegged at the CPF Ordinary Account rate plus 0.1%, and the OA rate sits at its "
  "legislated 2.5% floor. The HDB loan stays at 2.6% regardless of the Fed."),
]

BODY = r'''
  <div class="short-answer">
    <div class="sa-title">Short answer</div>
    __LEAD__
    <p>__WHAT__ On MAS data, <strong>3-month compounded SORA</strong> rose from <strong>1.05% in early May</strong> to <strong>1.42% on 8 December 2026</strong>. On a <strong>S$500,000</strong> loan over 25 years, each <strong>0.25 percentage point</strong> on your rate adds about <strong>S$61 a month</strong>. The HDB loan stays at <strong>2.6%</strong>, untouched by the Fed.</p>
  </div>

  <div class="toc">
    <div class="toc-title">In this article</div>
    <ol>
      <li><a href="#fed">What the Fed did</a></li>
      <li><a href="#sora">Why SORA does not jump with the Fed</a></li>
      <li><a href="#cost">What it costs you, in dollars</a></li>
      <li><a href="#fixed">Fixed rates have moved first</a></li>
      <li><a href="#lockin">If your lock-in ends in the next six months</a></li>
      <li><a href="#faq">FAQ</a></li>
    </ol>
  </div>

  <h2 id="fed">What the Fed Did</h2>

  <p>The Fed's last three decisions, for context:</p>
  <table class="compare-table">
    <thead>
      <tr><th>FOMC decision</th><th>Move</th><th>Target range</th></tr>
    </thead>
    <tbody>
      <tr><td>16 September 2026</td><td>+0.25%</td><td>3.75% to 4.00%</td></tr>
      <tr><td>28 October 2026</td><td>Hold</td><td>3.75% to 4.00%</td></tr>
      <tr><td>9 December 2026</td><td>__MOVE__</td><td>__RANGE__</td></tr>
    </tbody>
  </table>

  <p>What happens next is the Fed's call, and we do not forecast it. For a Singapore borrower, the useful questions are narrower: how much of this reaches SORA, how fast, and what to do about the loan you have.</p>

  <h2 id="sora">Why SORA Does Not Jump With the Fed</h2>

  <p>Singapore runs monetary policy differently. <strong>MAS manages the Singapore dollar's exchange rate</strong>, not an interest rate, so there is no local equivalent of the Fed's target range. Interest rates here are left to find their level in the market, and US rates pull on them through money flowing in and out of the Singapore dollar.</p>

  <p>The result is a partial, slow pass-through. September's hike is the clearest recent example: on MAS data, 3-month compounded SORA was <strong>1.20%</strong> on 16 September and <strong>1.23%</strong> nine days later. The bigger story is the steady climb around it:</p>

  <table class="compare-table">
    <thead>
      <tr><th>Date (2026)</th><th>1-month compounded SORA</th><th>3-month compounded SORA</th></tr>
    </thead>
    <tbody>
      <tr><td>7 May</td><td>1.07%</td><td>1.05%</td></tr>
      <tr><td>13 July</td><td>1.17%</td><td>1.13%</td></tr>
      <tr><td>16 September (Fed hike)</td><td>1.25%</td><td>1.20%</td></tr>
      <tr><td>27 October</td><td>1.34%</td><td>1.27%</td></tr>
      <tr><td>8 December</td><td>1.56%</td><td>1.42%</td></tr>
    </tbody>
  </table>

  <p>Two things in that table matter for your loan. The <strong>1-month rate is above the 3-month rate</strong>, which means the most recent weeks were more expensive than the quarter as a whole, so the 3-month average still has room to drift up as older, cheaper days drop out of it. And most packages use the <strong>3-month</strong> figure and reset quarterly, so today's level reaches many borrowers' instalments only at their next reset.</p>

  <p class="pullquote">&ldquo;Your floating rate is a rear-view mirror. It tells you where SORA has been for three months, not where the Fed went last night.&rdquo;</p>

  <h2 id="cost">What It Costs You, in Dollars</h2>

  <p>Rate moves are easier to judge in dollars a month. On a 25-year loan, starting from an illustrative 2.0%:</p>

  <table class="compare-table">
    <thead>
      <tr><th>Loan</th><th>At 2.00%</th><th>At 2.25%</th><th>At 2.50%</th></tr>
    </thead>
    <tbody>
      <tr><td>S$500,000</td><td>S$2,119</td><td>S$2,181 (+S$61)</td><td>S$2,243 (+S$124)</td></tr>
      <tr><td>S$1,000,000</td><td>S$4,239</td><td>S$4,361 (+S$123)</td><td>S$4,486 (+S$248)</td></tr>
    </tbody>
  </table>

  <p>For most households that is a budget item, not a crisis. Where it does bite is at the edge of affordability: banks test new loans at a <strong>4% stress rate</strong> under MAS rules, so a buyer who only just passed TDSR or MSR has less room than the actual instalment suggests. Our explainer on the <a href="/blog/mas-stress-test-2026/">MAS stress test</a> shows how that works, and <a href="/blog/tdsr-msr-explained/">TDSR and MSR</a> covers the two ratios.</p>

  <h2 id="fixed">Fixed Rates Have Moved First</h2>

  <p>Banks price fixed packages on where they expect funding costs to go, not where SORA sits today. They began repricing fixed packages upward around the September hike, ahead of SORA. That is normal: when rates are expected to rise, fixed costs more than floating, and the gap is the price of certainty.</p>

  <p>So the question is not "fixed or floating?" in the abstract. It is whether SORA is likely to rise <strong>by more than the current gap</strong> over the lock-in period. Our guide to <a href="/blog/fixed-vs-floating-home-loan-singapore/">fixed vs floating home loans</a> sets out how to weigh it. Package pricing changes weekly, so compare live quotes rather than last month's tables.</p>

  <h2 id="lockin">If Your Lock-In Ends in the Next Six Months</h2>

  <p>This is the group with the most to gain or lose from acting early:</p>
  <ul>
    <li><strong>Check your reset date.</strong> When the lock-in ends, most packages move to a higher spread or a board rate. That jump is usually bigger than anything the Fed does.</li>
    <li><strong>Ask your bank for a reprice offer</strong> about three months before the lock-in ends, then compare it with other banks' refinancing packages. Our <a href="/blog/reprice-vs-refinance-singapore/">reprice vs refinance</a> guide explains the trade-off, including legal subsidies and clawbacks.</li>
    <li><strong>Price the switch, not just the rate.</strong> Run your numbers through the <a href="/refinance-calculator/">refinance calculator</a> to see the saving after costs.</li>
    <li><strong>On an HDB loan?</strong> Your 2.6% does not move with the Fed. Switching to a bank can still save money at today's rates, but it is a one-way door. Read <a href="/blog/hdb-vs-bank-loan/">HDB loan vs bank loan</a> first.</li>
  </ul>

  <p>You can track the benchmark daily on our <a href="/sora-rates-singapore/">SORA rates page</a>, which updates from MAS every morning.</p>

  __FAQ__

  <div class="cta-box">
    <p style="font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:#c4973b;font-weight:600;margin-bottom:.5rem;">Your Mortgage Broker</p>
    <p><strong style="color:#faf7f2;font-size:1.15rem;">Talk to Dan Ler, Nexus Mortgage SG</strong></p>
    <p>Lock-in ending, or worried about your floating rate? I compare your bank's reprice offer with every major bank's current fixed and floating packages, and handle the switch. My service is free: banks pay the referral fee.</p>
    <a href="https://wa.me/6587520859?text=Hi%20Dan%2C%20rates%20are%20moving%20and%20I%20would%20like%20to%20review%20my%20home%20loan." class="cta-btn">__WA_SVG__ WhatsApp Dan: Free Loan Review &#8594;</a>
    <p style="margin-top:1.2rem;font-size:.82rem;">Know your numbers first: <strong><a href="/refinance-calculator/">use the free refinance calculator</a></strong> to see what a lower rate would save you.</p>
  </div>

  <hr class="divider">

  <h2 style="font-size:1.1rem; margin-bottom:1rem;">Further reading</h2>
  <ul class="checklist" style="margin-bottom:2rem;">
    <li><a href="/sora-rates-singapore/">SORA rates today</a>: 1-month and 3-month compounded SORA from MAS, updated daily</li>
    <li><a href="/blog/fixed-vs-floating-home-loan-singapore/">Fixed vs floating home loans</a>: how to weigh certainty against cost</li>
    <li><a href="/blog/reprice-vs-refinance-singapore/">Reprice vs refinance</a>: what to do when your lock-in ends</li>
    <li><a href="/blog/singapore-mortgage-rate-outlook-2026/">Singapore mortgage rate outlook</a>: the bigger picture for 2026</li>
  </ul>

  <p style="font-size: .8rem; color: rgba(232,227,218,.35); line-height: 1.6;">
    <em>This article is general information for Singapore home owners. It is not financial advice, not a rate forecast
    and not an offer of credit. Federal Reserve decisions are from the FOMC statements. SORA figures are compounded
    SORA from MAS data. Instalments are illustrative, on a 25-year loan with monthly rests. Bank package rates change
    often: ask for current quotes before deciding. Sources:
    <a href="https://www.federalreserve.gov/newsevents/pressreleases.htm" target="_blank" rel="noopener" style="color:rgba(196,151,59,.5);">Federal Reserve: press releases</a>,
    <a href="https://eservices.mas.gov.sg/statistics/dir/DomesticInterestRates.aspx" target="_blank" rel="noopener" style="color:rgba(196,151,59,.5);">MAS: Domestic interest rates (SORA)</a>,
    <a href="https://www.mas.gov.sg/monetary-policy" target="_blank" rel="noopener" style="color:rgba(196,151,59,.5);">MAS: Monetary policy</a>.</em></p>
'''

IMAGES = [
 {'out': 'fed-dec-2026-hero', 'type': 'hero', 'style': 'b',
  'kicker': 'Rates & Market',
  'title': ('The Fed hiked again. SORA follows slowly.' if HIKE else 'The Fed paused. SORA has not.'),
  'num': '1.42%', 'numlabel': '3-month compounded SORA on 8 December 2026, up from 1.05% in early May'},

 {'out': 'fed-dec-2026-sora', 'type': 'timeline', 'style': 'b',
  'kicker': '3-month compounded SORA, 2026',
  'title': 'SORA has climbed all year, not just after the Fed',
  'source': 'MAS compounded SORA. Fed target range from FOMC statements.',
  'steps': [{'when': '7 May', 'label': '1.05%', 'note': 'Near the low for the year'},
            {'when': '13 Jul', 'label': '1.13%', 'note': 'Fed on hold'},
            {'when': '16 Sep', 'label': '1.20%', 'note': 'Fed hikes to 3.75% to 4.00%'},
            {'when': '27 Oct', 'label': '1.27%', 'note': 'Fed holds'},
            {'when': '8 to 9 Dec', 'label': '1.42%', 'note': ('Fed hikes to ' + RANGE) if HIKE else 'Fed holds again', 'highlight': True}],
  'anchor': 'sora',
  'alt': '3-month compounded SORA in 2026: 1.05% on 7 May, 1.13% on 13 July, 1.20% on 16 September when the Fed hiked, '
         '1.27% on 27 October and 1.42% on 8 December, the eve of the December Fed decision',
  'caption': 'A 0.37-point rise since May, most of it before and between Fed moves.'},

 {'out': 'fed-dec-2026-cost', 'type': 'stat', 'style': 'b',
  'kicker': 'Each quarter point, 25-year loan',
  'title': 'What a rate rise costs a month',
  'tiles': [{'head': 'S$500,000 loan', 'num': '+S$61', 'label': 'A month per +0.25%', 'note': 'S$2,119 to S$2,181', 'highlight': True},
            {'head': 'S$1,000,000 loan', 'num': '+S$123', 'label': 'A month per +0.25%', 'note': 'S$4,239 to S$4,361'},
            {'head': 'HDB loan', 'num': 'S$0', 'label': 'Fixed at 2.6%', 'note': 'Pegged to the CPF OA rate'}],
  'source': 'Illustrative, from 2.00% to 2.25%, 25 years, monthly rests.',
  'anchor': 'cost',
  'alt': 'A 0.25% rate rise adds about S$61 a month on a S$500,000 loan and S$123 on a S$1,000,000 loan over 25 years; '
         'the HDB loan at 2.6% does not change',
  'caption': 'A budget line for most, a squeeze only at the edge of affordability.'},
]

import re as _re
_h = open('blog/when-to-refinance-singapore/index.html', encoding='utf-8').read()
_svg = _re.search(r'<svg width="18".*?</svg>', _h[_h.index('class="cta-box"'):], _re.S).group(0)
BODY = BODY.replace('__WA_SVG__', _svg).replace('__WHAT__', WHAT).replace('__RANGE__', RANGE)
BODY = BODY.replace('__MOVE__', '+0.25%' if HIKE else 'Hold')
# the short answer carries the lead paragraph once; the Fed section repeats it as its opening
BODY = BODY.replace('__LEAD__', LEAD)
BODY = BODY.replace('__FAQ__', '<h2 id="faq">Frequently Asked Questions</h2>\n' + ''.join('\n  <div class="faq-q">%s</div>\n  <p>%s</p>\n' % qa for qa in FAQ))
WORDS = len(_re.sub(r'<[^>]+>', ' ', BODY).split())
