#!/usr/bin/env python3
"""
Build the interactive HTML experience.
Journey: Confusion → Awe → Understanding → Action
With horror elements throughout.
"""

import json
import base64
import os

# Load data
with open('results/weekly_data.json') as f:
    weekly_data = json.load(f)
with open('results/rolling_corr.json') as f:
    rolling_data = json.load(f)
with open('results/analysis_results.json') as f:
    analysis_results = json.load(f)

# Encode figures as base64 for embedding
def encode_image(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')

fig1_b64 = encode_image('figures/figure1_broken_curve.png')
fig2_b64 = encode_image('figures/figure2_correlation_structure.png')
fig3_b64 = encode_image('figures/figure3_rolling_correlation.png')
fig4_b64 = encode_image('figures/figure4_sector_performance.png')
fig5_b64 = encode_image('figures/figure5_volatility.png')
fig6_b64 = encode_image('figures/figure6_dashboard.png')

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>The Broken Curve — First Evidence of AI-Driven Sector Collapse</title>
<style>
/* ============================================================
   RESET & BASE
   ============================================================ */
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

:root {{
  --bg-dark: #0a0a0a;
  --bg-section: #111;
  --text-primary: #e8e6e3;
  --text-muted: #8a8a8a;
  --text-dim: #555;
  --accent-red: #c0392b;
  --accent-red-glow: #e74c3c;
  --accent-green: #27ae60;
  --accent-gold: #d4ac0d;
  --accent-blue: #2980b9;
  --font-serif: 'Georgia', 'Times New Roman', serif;
  --font-mono: 'Courier New', 'Consolas', monospace;
  --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
}}

html {{ scroll-behavior: smooth; }}

body {{
  background: var(--bg-dark);
  color: var(--text-primary);
  font-family: var(--font-serif);
  line-height: 1.7;
  overflow-x: hidden;
}}

/* ============================================================
   SCROLL-TRIGGERED ANIMATIONS
   ============================================================ */
.reveal {{
  opacity: 0;
  transform: translateY(40px);
  transition: opacity 0.8s ease, transform 0.8s ease;
}}
.reveal.visible {{
  opacity: 1;
  transform: translateY(0);
}}
.reveal-delay-1 {{ transition-delay: 0.2s; }}
.reveal-delay-2 {{ transition-delay: 0.4s; }}
.reveal-delay-3 {{ transition-delay: 0.6s; }}

/* ============================================================
   NAVIGATION
   ============================================================ */
.nav {{
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  background: rgba(10,10,10,0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(192,57,43,0.2);
  padding: 0.6rem 2rem;
  display: flex;
  justify-content: center;
  gap: 0.3rem;
  transition: opacity 0.3s;
}}
.nav a {{
  color: var(--text-muted);
  text-decoration: none;
  font-family: var(--font-sans);
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  padding: 0.4rem 0.8rem;
  border-radius: 3px;
  transition: all 0.3s;
}}
.nav a:hover, .nav a.active {{
  color: var(--accent-red);
  background: rgba(192,57,43,0.1);
}}
.nav-phase {{
  font-size: 0.6rem;
  display: block;
  text-align: center;
  color: var(--text-dim);
  margin-top: 1px;
}}

/* ============================================================
   SECTIONS
   ============================================================ */
section {{
  min-height: 100vh;
  padding: 8rem 2rem 4rem;
  max-width: 900px;
  margin: 0 auto;
}}

/* ============================================================
   HERO / OPENING — CONFUSION PHASE
   ============================================================ */
#hero {{
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  position: relative;
  max-width: 100%;
  padding: 0 2rem;
}}

.hero-bg {{
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background:
    radial-gradient(ellipse at 20% 50%, rgba(192,57,43,0.08) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 50%, rgba(39,174,96,0.05) 0%, transparent 50%),
    var(--bg-dark);
  z-index: -1;
}}

.glitch {{
  font-size: clamp(2rem, 5vw, 4rem);
  font-weight: 700;
  letter-spacing: -0.02em;
  line-height: 1.1;
  margin-bottom: 1.5rem;
  position: relative;
}}
.glitch::before, .glitch::after {{
  content: attr(data-text);
  position: absolute;
  top: 0; left: 0; right: 0;
  overflow: hidden;
}}
.glitch::before {{
  animation: glitch-1 2.5s infinite linear alternate-reverse;
  clip-path: polygon(0 0, 100% 0, 100% 35%, 0 35%);
  color: var(--accent-red-glow);
  opacity: 0.8;
}}
.glitch::after {{
  animation: glitch-2 3s infinite linear alternate-reverse;
  clip-path: polygon(0 65%, 100% 65%, 100% 100%, 0 100%);
  color: var(--accent-green);
  opacity: 0.6;
}}

@keyframes glitch-1 {{
  0% {{ transform: translateX(0); }}
  20% {{ transform: translateX(-3px); }}
  40% {{ transform: translateX(3px); }}
  60% {{ transform: translateX(-1px); }}
  80% {{ transform: translateX(2px); }}
  100% {{ transform: translateX(0); }}
}}
@keyframes glitch-2 {{
  0% {{ transform: translateX(0); }}
  25% {{ transform: translateX(2px); }}
  50% {{ transform: translateX(-2px); }}
  75% {{ transform: translateX(1px); }}
  100% {{ transform: translateX(0); }}
}}

.hero-subtitle {{
  font-size: 1.2rem;
  color: var(--text-muted);
  max-width: 600px;
  margin-bottom: 3rem;
}}

.hero-date {{
  font-family: var(--font-mono);
  font-size: 0.9rem;
  color: var(--accent-red);
  letter-spacing: 0.3em;
  margin-bottom: 1rem;
  opacity: 0.7;
}}

.scroll-indicator {{
  position: absolute;
  bottom: 3rem;
  animation: bounce 2s infinite;
  color: var(--text-dim);
  font-size: 0.8rem;
  font-family: var(--font-sans);
  letter-spacing: 0.1em;
}}
@keyframes bounce {{
  0%, 100% {{ transform: translateY(0); opacity: 0.3; }}
  50% {{ transform: translateY(10px); opacity: 0.7; }}
}}

/* ============================================================
   PHASE HEADERS
   ============================================================ */
.phase-marker {{
  text-align: center;
  padding: 6rem 2rem 2rem;
  max-width: 100%;
}}
.phase-marker h2 {{
  font-family: var(--font-sans);
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.4em;
  margin-bottom: 0.5rem;
}}
.phase-marker.confusion h2 {{ color: var(--text-dim); }}
.phase-marker.awe h2 {{ color: var(--accent-red); }}
.phase-marker.understanding h2 {{ color: var(--accent-gold); }}
.phase-marker.action h2 {{ color: var(--accent-green); }}

.phase-marker .phase-title {{
  font-size: clamp(1.5rem, 3vw, 2.5rem);
  font-weight: 700;
  line-height: 1.2;
}}

/* ============================================================
   CONTENT ELEMENTS
   ============================================================ */
h3 {{
  font-size: 1.5rem;
  margin-bottom: 1.2rem;
  color: var(--text-primary);
  font-weight: 600;
}}

p {{
  margin-bottom: 1.4rem;
  font-size: 1.05rem;
  color: var(--text-primary);
  opacity: 0.9;
}}

.lead {{
  font-size: 1.25rem;
  line-height: 1.8;
  color: var(--text-primary);
}}

.pullquote {{
  font-size: 1.6rem;
  font-style: italic;
  text-align: center;
  padding: 3rem 2rem;
  margin: 3rem 0;
  border-left: 3px solid var(--accent-red);
  border-right: 3px solid var(--accent-red);
  color: var(--text-primary);
  position: relative;
}}

.horror-text {{
  color: var(--accent-red-glow);
  text-shadow: 0 0 20px rgba(231,76,60,0.3);
}}

/* ============================================================
   STAT CARDS
   ============================================================ */
.stat-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin: 2.5rem 0;
}}
.stat-card {{
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
  transition: all 0.3s;
}}
.stat-card:hover {{
  border-color: rgba(192,57,43,0.3);
  transform: translateY(-3px);
  box-shadow: 0 8px 30px rgba(192,57,43,0.1);
}}
.stat-number {{
  font-family: var(--font-mono);
  font-size: 2rem;
  font-weight: 700;
  color: var(--accent-red-glow);
  display: block;
  margin-bottom: 0.3rem;
}}
.stat-label {{
  font-family: var(--font-sans);
  font-size: 0.8rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}}
.stat-card.green .stat-number {{ color: var(--accent-green); }}
.stat-card.gold .stat-number {{ color: var(--accent-gold); }}
.stat-card.blue .stat-number {{ color: var(--accent-blue); }}

/* ============================================================
   FIGURES
   ============================================================ */
.figure-container {{
  margin: 3rem 0;
  background: rgba(255,255,255,0.02);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 12px;
  overflow: hidden;
  transition: all 0.3s;
}}
.figure-container:hover {{
  border-color: rgba(255,255,255,0.12);
}}
.figure-container img {{
  width: 100%;
  display: block;
}}
.figure-caption {{
  padding: 1rem 1.5rem;
  font-family: var(--font-sans);
  font-size: 0.85rem;
  color: var(--text-muted);
  border-top: 1px solid rgba(255,255,255,0.04);
}}

/* ============================================================
   TIMELINE
   ============================================================ */
.timeline {{
  position: relative;
  padding-left: 3rem;
  margin: 2rem 0;
}}
.timeline::before {{
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 2px;
  background: linear-gradient(to bottom, var(--accent-green), var(--accent-gold), var(--accent-red));
}}
.timeline-item {{
  position: relative;
  margin-bottom: 2.5rem;
  padding-left: 1rem;
}}
.timeline-item::before {{
  content: '';
  position: absolute;
  left: -3.55rem;
  top: 0.4rem;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  border: 2px solid var(--accent-red);
  background: var(--bg-dark);
}}
.timeline-date {{
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: var(--accent-red);
  margin-bottom: 0.3rem;
}}
.timeline-content {{
  font-size: 0.95rem;
}}

/* ============================================================
   EVIDENCE TABLE
   ============================================================ */
.evidence-table {{
  width: 100%;
  border-collapse: collapse;
  margin: 2rem 0;
  font-family: var(--font-sans);
  font-size: 0.9rem;
}}
.evidence-table th {{
  text-align: left;
  padding: 0.8rem 1rem;
  border-bottom: 2px solid var(--accent-red);
  color: var(--accent-red);
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.75rem;
  letter-spacing: 0.1em;
}}
.evidence-table td {{
  padding: 0.8rem 1rem;
  border-bottom: 1px solid rgba(255,255,255,0.05);
  vertical-align: top;
}}
.evidence-table tr:hover td {{
  background: rgba(192,57,43,0.05);
}}
.criterion-name {{
  font-weight: 600;
  color: var(--text-primary);
  white-space: nowrap;
}}

/* ============================================================
   VULNERABILITY LIST
   ============================================================ */
.vulnerability-list {{
  list-style: none;
  margin: 2rem 0;
}}
.vulnerability-list li {{
  padding: 1rem 1.5rem;
  margin-bottom: 0.5rem;
  background: rgba(192,57,43,0.05);
  border-left: 3px solid var(--accent-red);
  border-radius: 0 6px 6px 0;
  font-family: var(--font-sans);
  font-size: 0.95rem;
  transition: all 0.3s;
}}
.vulnerability-list li:hover {{
  background: rgba(192,57,43,0.1);
  transform: translateX(5px);
}}

/* ============================================================
   ACTION CARDS
   ============================================================ */
.action-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
}}
.action-card {{
  background: rgba(39,174,96,0.05);
  border: 1px solid rgba(39,174,96,0.15);
  border-radius: 10px;
  padding: 1.5rem;
  transition: all 0.3s;
}}
.action-card:hover {{
  border-color: rgba(39,174,96,0.4);
  transform: translateY(-3px);
  box-shadow: 0 8px 30px rgba(39,174,96,0.1);
}}
.action-card h4 {{
  font-family: var(--font-sans);
  font-size: 1rem;
  color: var(--accent-green);
  margin-bottom: 0.6rem;
}}
.action-card p {{
  font-size: 0.9rem;
  color: var(--text-muted);
  margin-bottom: 0;
}}

/* ============================================================
   CHART (INTERACTIVE)
   ============================================================ */
.chart-wrapper {{
  position: relative;
  width: 100%;
  margin: 2rem 0;
  background: rgba(255,255,255,0.02);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 12px;
  overflow: hidden;
}}
canvas {{
  width: 100% !important;
  height: 400px !important;
}}
.chart-controls {{
  display: flex;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.8rem;
  border-bottom: 1px solid rgba(255,255,255,0.04);
}}
.chart-btn {{
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.1);
  color: var(--text-muted);
  padding: 0.4rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  font-family: var(--font-sans);
  font-size: 0.8rem;
  transition: all 0.2s;
}}
.chart-btn:hover, .chart-btn.active {{
  background: rgba(192,57,43,0.2);
  border-color: var(--accent-red);
  color: var(--text-primary);
}}

/* ============================================================
   SEPARATOR
   ============================================================ */
.separator {{
  text-align: center;
  padding: 4rem 0;
  color: var(--text-dim);
  font-family: var(--font-mono);
  font-size: 1.5rem;
  letter-spacing: 0.5em;
}}

/* ============================================================
   CLOSING
   ============================================================ */
.closing {{
  text-align: center;
  padding: 6rem 2rem;
  max-width: 700px;
  margin: 0 auto;
}}
.closing-line {{
  font-size: 1.5rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
}}
.closing-line.red {{ color: var(--accent-red-glow); }}
.closing-line.gold {{ color: var(--accent-gold); }}

/* ============================================================
   FOOTER
   ============================================================ */
footer {{
  text-align: center;
  padding: 3rem 2rem;
  font-family: var(--font-sans);
  font-size: 0.75rem;
  color: var(--text-dim);
  border-top: 1px solid rgba(255,255,255,0.04);
}}
footer a {{
  color: var(--text-muted);
  text-decoration: none;
}}

/* ============================================================
   RESPONSIVE
   ============================================================ */
@media (max-width: 768px) {{
  section {{ padding: 6rem 1.2rem 3rem; }}
  .stat-grid {{ grid-template-columns: 1fr 1fr; }}
  .nav {{ gap: 0; padding: 0.4rem 0.5rem; flex-wrap: wrap; }}
  .nav a {{ font-size: 0.65rem; padding: 0.3rem 0.5rem; }}
  .pullquote {{ font-size: 1.2rem; padding: 2rem 1rem; }}
}}

/* Pulse animation for key numbers */
@keyframes pulse-red {{
  0%, 100% {{ text-shadow: 0 0 5px rgba(231,76,60,0.3); }}
  50% {{ text-shadow: 0 0 20px rgba(231,76,60,0.6), 0 0 40px rgba(231,76,60,0.2); }}
}}
.pulse {{ animation: pulse-red 3s infinite; }}

/* ============================================================
   COUNTER ANIMATION
   ============================================================ */
.counter {{ transition: all 0.3s; }}
</style>
</head>
<body>

<div class="hero-bg"></div>

<!-- ============================================================
     NAVIGATION
     ============================================================ -->
<nav class="nav" id="navbar">
  <a href="#hero">
    Start
    <span class="nav-phase"></span>
  </a>
  <a href="#confusion">
    Confusion
    <span class="nav-phase">Phase I</span>
  </a>
  <a href="#awe">
    Awe
    <span class="nav-phase">Phase II</span>
  </a>
  <a href="#understanding">
    Understanding
    <span class="nav-phase">Phase III</span>
  </a>
  <a href="#action">
    Action
    <span class="nav-phase">Phase IV</span>
  </a>
</nav>

<!-- ============================================================
     HERO
     ============================================================ -->
<section id="hero">
  <div class="hero-date">NOVEMBER 30, 2022</div>
  <h1 class="glitch" data-text="The Broken Curve">The Broken Curve</h1>
  <p class="hero-subtitle">
    We are a team of scientists and executives in the recruitment marketing industry.
    We are documenting our own collapse&mdash;as a warning to you.
  </p>
  <div style="font-family: var(--font-mono); font-size: 0.8rem; color: var(--text-dim); max-width: 500px; text-align: center;">
    Thomas et al. &middot; Results Generation &middot; 3,936 daily observations &middot; 2015&ndash;2025
  </div>
  <div class="scroll-indicator">SCROLL TO BEGIN &darr;</div>
</section>

<!-- ============================================================
     PHASE I: CONFUSION
     ============================================================ -->
<div class="phase-marker confusion" id="confusion">
  <h2>Phase I</h2>
  <div class="phase-title reveal">Something is wrong with our numbers.</div>
</div>

<section>
  <p class="lead reveal">
    For nearly eight years, our business followed a simple rule: when companies need workers,
    they spend money to find them. More job openings meant more revenue. Always.
    Through recessions, through COVID, through everything. The curve held.
  </p>

  <div class="stat-grid reveal">
    <div class="stat-card green">
      <span class="stat-number">+0.86</span>
      <span class="stat-label">Correlation<br>2015&ndash;2022</span>
    </div>
    <div class="stat-card green">
      <span class="stat-number">26%</span>
      <span class="stat-label">Annual Growth<br>Pre-LLM</span>
    </div>
    <div class="stat-card green">
      <span class="stat-number">2,859</span>
      <span class="stat-label">Days of<br>Stability</span>
    </div>
    <div class="stat-card green">
      <span class="stat-number">R&sup2;=.77</span>
      <span class="stat-label">Growth Model<br>Fit</span>
    </div>
  </div>

  <p class="reveal">
    The correlation between our daily revenue and U.S. job openings was <strong>r = +0.86</strong>.
    Revenue grew 26% per year. Even when COVID cratered the economy in 2020, both lines
    fell together and recovered together. The coupling was mechanical. Predictable. Safe.
  </p>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig1_b64}" alt="The Broken Curve">
    <div class="figure-caption">
      <strong>Figure 1.</strong> Normalized revenue (blue) and job openings (green).
      Note how the lines move in lockstep for years&mdash;through COVID, through recovery&mdash;until
      a single moment when they divorce.
    </div>
  </div>

  <p class="reveal">
    Then one morning the numbers stopped making sense. Revenue fell. But job openings were
    still high. We checked the data. We checked it again. We assumed it was seasonal.
    A client issue. A market blip. Months passed. The gap widened.
  </p>

  <div class="pullquote reveal">
    "The curve that had defined our industry for a decade was broken.<br>
    We just didn't know why yet."
  </div>
</section>

<div class="separator reveal">&middot; &middot; &middot;</div>

<!-- ============================================================
     PHASE II: AWE
     ============================================================ -->
<div class="phase-marker awe" id="awe">
  <h2>Phase II</h2>
  <div class="phase-title reveal"><span class="horror-text">The Day Everything Broke</span></div>
</div>

<section>
  <p class="lead reveal">
    When we pinpointed the exact date of the break, we felt something between recognition
    and dread. The structural break didn't happen gradually. It happened on a <em>single day</em>.
  </p>

  <div class="timeline reveal">
    <div class="timeline-item">
      <div class="timeline-date">Feb 2015 &ndash; Nov 2022</div>
      <div class="timeline-content">
        <strong>The Stable Era.</strong> Revenue and job openings move in tandem.
        r = +0.86. Eight years of predictable growth.
      </div>
    </div>
    <div class="timeline-item">
      <div class="timeline-date">November 30, 2022</div>
      <div class="timeline-content">
        <strong class="horror-text">ChatGPT launches.</strong> Within days, anyone can generate
        optimized resumes, cover letters, and job descriptions&mdash;instantly, for free.
        The correlation begins to fracture.
      </div>
    </div>
    <div class="timeline-item">
      <div class="timeline-date">Nov 2022 &ndash; Mar 2023</div>
      <div class="timeline-content">
        <strong>The Weakening.</strong> Correlation drops to +0.65. Revenue dips despite strong
        job openings. The signal is there&mdash;but it still looks recoverable.
      </div>
    </div>
    <div class="timeline-item">
      <div class="timeline-date">March 14, 2023</div>
      <div class="timeline-content">
        <strong class="horror-text">GPT-4 releases.</strong> A more capable model accelerates
        the disruption. The correlation doesn't just weaken&mdash;it <em>inverts</em>.
      </div>
    </div>
    <div class="timeline-item">
      <div class="timeline-date">Mar 2023 &ndash; Nov 2025</div>
      <div class="timeline-content">
        <strong>The Inversion.</strong> r = &minus;0.47. More job openings now correlate with
        <em>less</em> revenue. The fundamental economics of our industry have reversed.
      </div>
    </div>
  </div>

  <div class="stat-grid reveal">
    <div class="stat-card">
      <span class="stat-number pulse">&minus;0.47</span>
      <span class="stat-label">New Correlation<br>GPT-4 Era</span>
    </div>
    <div class="stat-card">
      <span class="stat-number pulse">45.5%</span>
      <span class="stat-label">Revenue Decline<br>From Peak</span>
    </div>
    <div class="stat-card">
      <span class="stat-number pulse">25&times;</span>
      <span class="stat-label">Volatility<br>Increase</span>
    </div>
    <div class="stat-card">
      <span class="stat-number pulse">F=2,157</span>
      <span class="stat-label">Chow Test<br>p &lt; 0.001</span>
    </div>
  </div>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig2_b64}" alt="Correlation Inversion">
    <div class="figure-caption">
      <strong>Figure 2.</strong> The correlation structure across three eras. Left: a clear positive
      relationship (pre-LLM). Center: the relationship weakens (ChatGPT era). Right: complete
      inversion (GPT-4 era). Each panel represents a different economic reality.
    </div>
  </div>

  <p class="reveal">
    The Chow test returned an F-statistic of <strong>2,156.5</strong> with p &lt; 0.001.
    This is not a subtle signal. The statistical evidence for a structural break is overwhelming.
    The regression relationship between our revenue and job openings is fundamentally different
    before and after November 30, 2022.
  </p>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig3_b64}" alt="Rolling Correlation">
    <div class="figure-caption">
      <strong>Figure 3.</strong> The 90-day rolling correlation over time. Green = positive,
      red = negative. Watch how the correlation survives everything&mdash;including COVID&mdash;until
      it doesn't.
    </div>
  </div>

  <div class="pullquote reveal">
    <span class="horror-text">
      "The day artificial intelligence learned to recruit,<br>
      our industry's economics broke."
    </span>
  </div>

  <h3 class="reveal">It Wasn't Just Us</h3>

  <p class="reveal">
    We could have told ourselves this was a company problem. Bad management. Lost clients.
    Wrong strategy. But then we looked at the stock market.
  </p>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig4_b64}" alt="Sector Performance">
    <div class="figure-caption">
      <strong>Figure 4.</strong> Equity performance since the LLM disruption. Every recruitment
      firm declined. Every AI infrastructure firm surged. The S&P 500 gained 72%.
      This is not a recession story. This is a <em>replacement</em> story.
    </div>
  </div>

  <div class="stat-grid reveal">
    <div class="stat-card">
      <span class="stat-number" style="color: var(--accent-red-glow);">&minus;73%</span>
      <span class="stat-label">ZipRecruiter</span>
    </div>
    <div class="stat-card">
      <span class="stat-number" style="color: var(--accent-red-glow);">&minus;57%</span>
      <span class="stat-label">ManpowerGroup</span>
    </div>
    <div class="stat-card green">
      <span class="stat-number">+72%</span>
      <span class="stat-label">S&P 500</span>
    </div>
    <div class="stat-card green">
      <span class="stat-number">+1,134%</span>
      <span class="stat-label">NVIDIA</span>
    </div>
  </div>

  <p class="reveal">
    A 676-percentage-point spread between recruitment and AI infrastructure stocks over 36 months.
    This is one of the most extreme sectoral divergences in modern market history. Our industry
    was being <em>replaced</em> while the replacers soared.
  </p>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig5_b64}" alt="Volatility Regime">
    <div class="figure-caption">
      <strong>Figure 5.</strong> The volatility regime change. Panel A shows the revenue time
      series with the visible break. Panels B and C contrast the orderly returns distribution
      pre-LLM with the chaotic distribution after.
    </div>
  </div>
</section>

<div class="separator reveal">&middot; &middot; &middot;</div>

<!-- ============================================================
     PHASE III: UNDERSTANDING
     ============================================================ -->
<div class="phase-marker understanding" id="understanding">
  <h2>Phase III</h2>
  <div class="phase-title reveal">Why This Happened</div>
</div>

<section>
  <h3 class="reveal">The Mechanism</h3>

  <p class="lead reveal">
    Our industry monetized <em>text transformation</em>. We took messy human information
    &mdash;resumes, job descriptions, application materials&mdash;and turned it into standardized,
    matchable signals. We charged for the cognitive complexity of that work.
  </p>

  <p class="reveal">
    ChatGPT automated that entire value chain in a single release. Resume optimization.
    Job description writing. Candidate screening. Keyword matching. Cover letter generation.
    All of it&mdash;instantly, for free. The marginal cost of our core service went from
    "expensive human labor" to approximately zero.
  </p>

  <h3 class="reveal">Signal Inflation</h3>

  <p class="reveal">
    But the displacement was deeper than just cost competition. A resume used to
    <em>mean something</em>. Polished writing signaled education, effort, and capability.
    Employers trusted text as a proxy for competence. When LLMs made everyone's application
    materials identically polished, those signals became meaningless. We call this
    <strong>signal inflation</strong>: when the cost of producing a signal drops to zero,
    its information value collapses.
  </p>

  <p class="reveal">
    Employers didn't stop hiring. They stopped trusting text. They pivoted to work samples,
    skills assessments, referral networks, and verified credentials. Our industry didn't just
    lose a cost advantage&mdash;the <em>currency we traded in was debased</em>.
  </p>

  <h3 class="reveal">The Evidence, Weighed</h3>

  <p class="reveal">
    We assessed our findings against Bradford Hill's (1965) nine evidential criteria&mdash;a
    framework designed for evaluating the strength and coherence of observational evidence
    when experiments are impossible. The evidence is strong across all dimensions:
  </p>

  <table class="evidence-table reveal">
    <thead>
      <tr>
        <th>Criterion</th>
        <th>Evidence</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="criterion-name">Temporality</td>
        <td>Break aligns to the <em>exact day</em> of ChatGPT's launch. Job openings had been declining 8 months prior while revenue held.</td>
      </tr>
      <tr>
        <td class="criterion-name">Strength</td>
        <td>Correlation swing of 1.33 points (&minus;1 to +1 scale). Revenue declined 45.5%. Chow F = 2,156.5.</td>
      </tr>
      <tr>
        <td class="criterion-name">Dose&ndash;Response</td>
        <td>ChatGPT weakened correlation to +0.65. GPT-4 inverted it to &minus;0.47. More capability &rarr; deeper disruption.</td>
      </tr>
      <tr>
        <td class="criterion-name">Consistency</td>
        <td>All four tracked recruitment firms declined (ZipRecruiter &minus;73%, ManpowerGroup &minus;57%, ASGN &minus;48%, Kelly Services &minus;27%).</td>
      </tr>
      <tr>
        <td class="criterion-name">Specificity</td>
        <td>Recruitment collapsed while S&P 500 gained 72%. The disruption is sector-specific, not macroeconomic.</td>
      </tr>
      <tr>
        <td class="criterion-name">Plausibility</td>
        <td>LLMs automate the exact functions intermediaries charge for: writing, screening, matching, optimizing.</td>
      </tr>
      <tr>
        <td class="criterion-name">Coherence</td>
        <td>Revenue decline, correlation inversion, volatility explosion, and equity collapse all align.</td>
      </tr>
      <tr>
        <td class="criterion-name">Experiment</td>
        <td>Staggered releases (ChatGPT Nov 2022, GPT-4 Mar 2023) create natural quasi-experimental variation.</td>
      </tr>
      <tr>
        <td class="criterion-name">Analogy</td>
        <td>Travel agents &rarr; Expedia. Stockbrokers &rarr; E-Trade. Print classifieds &rarr; Craigslist. Same pattern.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="reveal">Who Is Next?</h3>

  <p class="reveal">
    Our data suggests a predictive model. Industries are vulnerable when they meet four conditions:
  </p>

  <ul class="vulnerability-list reveal">
    <li><strong>Text transformation</strong> &mdash; Core value involves processing unstructured text</li>
    <li><strong>Signal-based quality</strong> &mdash; Assessment relies on polish rather than verified outcomes</li>
    <li><strong>High marginal costs</strong> &mdash; Tasks are cognitively expensive but structurally simple</li>
    <li><strong>Weak moats</strong> &mdash; No regulatory protection, network effects, or trust barriers</li>
  </ul>

  <p class="reveal" style="color: var(--accent-red);">
    The vulnerable queue: financial advisory (without fiduciary liability), legal documentation
    (without court representation), educational assessment (without credentialing authority),
    medical coding (without malpractice risk), customer service (without brand reputation).
  </p>
</section>

<div class="separator reveal">&middot; &middot; &middot;</div>

<!-- ============================================================
     PHASE IV: ACTION
     ============================================================ -->
<div class="phase-marker action" id="action">
  <h2>Phase IV</h2>
  <div class="phase-title reveal">What We Do Now</div>
</div>

<section>
  <p class="lead reveal">
    LLMs can generate text and parse patterns. But they cannot manufacture trust.
    Trust emerges from repeated interaction, verified outcomes, shared risk, and social
    accountability. This is the asymmetry that defines the path forward.
  </p>

  <div class="pullquote reveal" style="border-color: var(--accent-green);">
    "The easier it becomes to generate signals,<br>
    the more valuable it becomes to verify them."
  </div>

  <h3 class="reveal">The Trust Pivot</h3>

  <p class="reveal">
    Every intermediary facing this disruption must answer the same question: <em>What do you
    sell when text is free?</em> The answer must involve trust. Here's how:
  </p>

  <div class="action-grid reveal">
    <div class="action-card">
      <h4>Verify, Don't Sort</h4>
      <p>Move from resume parsing to skills verification. Proctored assessments where
         performance cannot be faked. Proof of work, not proof of words.</p>
    </div>
    <div class="action-card">
      <h4>Track Outcomes</h4>
      <p>Follow placements through employment. Tie fees to retention. Build reputation
         on what actually happened, not what was predicted.</p>
    </div>
    <div class="action-card">
      <h4>Curate Networks</h4>
      <p>Cultivate high-trust referral networks with observable quality scores.
         Relationships are harder to automate than text.</p>
    </div>
    <div class="action-card">
      <h4>Share Risk</h4>
      <p>Placement guarantees. Clawback provisions. Skin in the game signals
         commitment that no algorithm can replicate.</p>
    </div>
  </div>

  <h3 class="reveal">The Broader Reckoning</h3>

  <p class="reveal">
    What happened to recruitment is not an isolated incident. It is the first documented chapter
    of a pattern that will repeat across every industry that intermediates human activity
    through text. The broken curve in our revenue is a warning signal for a systemic transformation.
  </p>

  <p class="reveal">
    In the United States, where healthcare, retirement, and educational opportunity flow through
    employment, disruptions to how people find work have consequences far beyond any single
    industry's balance sheet. Workers who relied on polished applications to overcome network
    deficits may find doors closing. The efficiency gains for firms may come at the cost of
    opportunity for those on the margins.
  </p>

  <div class="figure-container reveal">
    <img src="data:image/png;base64,{fig6_b64}" alt="Evidence Dashboard">
    <div class="figure-caption">
      <strong>Figure 6.</strong> Complete evidence dashboard. Every metric tells the same story:
      a stable system, precisely dated disruption, and sector-specific collapse against a backdrop
      of economic prosperity.
    </div>
  </div>
</section>

<!-- ============================================================
     CLOSING
     ============================================================ -->
<div class="closing">
  <div class="separator">&middot; &middot; &middot;</div>
  <p class="closing-line reveal" style="color: var(--text-muted); font-size: 1.1rem; margin-bottom: 2rem;">
    Every institution that intermediates human capability through text must answer<br>
    what it actually sells when anyone can generate polished prose instantly.
  </p>
  <p class="closing-line reveal" style="margin-bottom: 0.3rem;">
    For most, the answer must be trust.
  </p>
  <p class="closing-line red reveal" style="margin-bottom: 2rem;">
    For those who cannot manufacture, verify, or guarantee trust,<br>
    the answer will be nothing.
  </p>
  <div style="height: 2rem;"></div>
  <p class="closing-line reveal" style="font-size: 1.1rem; color: var(--text-dim);">
    The age of costless text has begun.
  </p>
  <p class="closing-line gold reveal pulse" style="font-size: 1.3rem;">
    The age of costly trust is here.
  </p>
</div>

<!-- ============================================================
     FOOTER
     ============================================================ -->
<footer>
  <p>
    Thomas, J. E., Livingston, M., Everitt, G., Whitt, P., Hawkins, D., Echols, D.,
    Radoniqi, D., Priest, C., Yankus, W., & Warren, S. (2025).
  </p>
  <p style="margin-top: 0.5rem;">
    The Broken Curve: Evidence of AI-Driven Structural Disruption in Recruitment Economics.
  </p>
  <p style="margin-top: 0.5rem;">
    Results Generation &middot; 3,936 daily observations &middot; February 2015 &ndash; November 2025
  </p>
  <p style="margin-top: 1rem; color: var(--text-dim);">
    Data and replication code available in the accompanying repository.
  </p>
</footer>

<!-- ============================================================
     SCRIPTS
     ============================================================ -->
<script>
// Scroll-triggered reveal animations
const observer = new IntersectionObserver((entries) => {{
  entries.forEach(entry => {{
    if (entry.isIntersecting) {{
      entry.target.classList.add('visible');
    }}
  }});
}}, {{
  threshold: 0.1,
  rootMargin: '0px 0px -50px 0px'
}});

document.querySelectorAll('.reveal').forEach(el => observer.observe(el));

// Active nav highlighting
const sections = document.querySelectorAll('[id]');
const navLinks = document.querySelectorAll('.nav a');

window.addEventListener('scroll', () => {{
  let current = '';
  sections.forEach(section => {{
    const sectionTop = section.offsetTop - 150;
    if (window.scrollY >= sectionTop) {{
      current = section.getAttribute('id');
    }}
  }});

  navLinks.forEach(link => {{
    link.classList.remove('active');
    if (link.getAttribute('href') === '#' + current) {{
      link.classList.add('active');
    }}
  }});
}});

// Counter animation for stat numbers
function animateCounter(el, target, duration = 1500) {{
  const start = 0;
  const startTime = performance.now();

  function update(currentTime) {{
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = start + (target - start) * eased;

    if (el.dataset.format === 'decimal') {{
      el.textContent = current.toFixed(2);
    }} else if (el.dataset.format === 'percent') {{
      el.textContent = current.toFixed(1) + '%';
    }} else {{
      el.textContent = Math.round(current).toLocaleString();
    }}

    if (progress < 1) {{
      requestAnimationFrame(update);
    }}
  }}

  requestAnimationFrame(update);
}}
</script>

</body>
</html>"""

# Write the HTML
with open('the_broken_curve.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Interactive HTML saved to the_broken_curve.html")
print(f"  File size: {os.path.getsize('the_broken_curve.html') / 1024 / 1024:.1f} MB")
print(f"  Embedded figures: 6")
print(f"  Phases: Confusion → Awe → Understanding → Action")
