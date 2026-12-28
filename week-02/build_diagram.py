"""Generate a standalone SVG HTA diagram; Python standard library only."""
from html import escape
from pathlib import Path

W, H = 1800, 1100
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
       '<title id="title">Campus Library Search and Reservation HTA</title>',
       '<desc id="desc">Goal zero decomposes into six main tasks and eighteen actions. Numbered plans explain sequence, retries, conditions, and exits.</desc>',
       '<rect width="1800" height="1100" fill="#f5f7fb"/>']

def text(x, y, lines, size=17, color='#17243a'):
    for i, line in enumerate(lines):
        svg.append(f'<text x="{x}" y="{y+i*(size+8)}" font-family="Arial, sans-serif" font-size="{size}" fill="{color}">{escape(line)}</text>')

def box(x, y, w, h, lines, fill='#ffffff', size=17):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="#9aa9bd"/>')
    text(x+14, y+29, lines, size)

def line(x1, y1, x2, y2):
    svg.append(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="#70849f" stroke-width="2"/>')

text(40, 45, ['WEEK 2 / MUHAMMAD DAWOOD / HIERARCHICAL TASK ANALYSIS'], 19)
text(40, 88, ['Campus Library Book Search & Reservation'], 32)
box(400, 120, 1000, 58, ['0. Find a suitable book and obtain a confirmed reservation for pickup'], '#dce8fb', 21)
line(900,178,900,205)
line(170,205,1630,205)

tasks = [
    ('1. Establish search need', [('1.1 Identify a topic, title,', 'author, or identifier'), ('1.2 Define edition, format,', 'and campus constraints'), ('1.3 Open the campus', 'library catalogue')], ['Plan 1: 1.1 → optional 1.2', '→ 1.3.']),
    ('2. Search and refine', [('2.1 Enter a query and', 'submit the search'), ('2.2 Review results', 'and result count'), ('2.3 Revise the query', 'or change filters')], ['Plan 2: 2.1 → 2.2.', 'If unsuitable, use 2.3 and', 'repeat search/review.', 'Exit or seek help if needed.']),
    ('3. Assess candidate', [('3.1 Check identity,', 'edition, and format'), ('3.2 Inspect availability,', 'location, and options'), ('3.3 Select a copy or', 'choose a recovery route')], ['Plan 3: 3.1 → 3.2 → 3.3.', 'Unsuitable: repeat 3 or 2.', 'Unavailable: alternative,', 'optional queue, or exit.']),
    ('4. Establish eligibility', [('4.1 Sign in with campus', 'credentials if required'), ('4.2 Verify the retained', 'book/copy selection'), ('4.3 Check borrowing', 'eligibility/restrictions')], ['Plan 4: optional 4.1,', 'then 4.2 → 4.3.', 'Lost selection: return to 3.', 'Ineligible: resolve or exit.']),
    ('5. Review and submit', [('5.1 Select or confirm', 'supported pickup location'), ('5.2 Review book details', 'and displayed conditions'), ('5.3 Submit once and', 'await a definite response')], ['Plan 5: 5.1 → 5.2 → 5.3.', 'Correct details or cancel.', 'Changed conditions: 3/4.', 'Uncertain result: check 6.1.']),
    ('6. Verify outcome', [('6.1 Check confirmation', 'or history for status'), ('6.2 Verify reference,', 'book, and pickup location'), ('6.3 Retain instructions', 'and supplied deadline')], ['Plan 6: check 6.1 first.', 'Confirmed: 6.2 → 6.3.', 'Pending: follow guidance.', 'Unknown: seek support.']),
]
for i, (heading, actions, plan) in enumerate(tasks):
    x = 40+i*292
    line(x+130,205,x+130,230)
    box(x,230,260,58,[heading],'#e5edf8',18)
    line(x+10,288,x+10,540)
    for j, action in enumerate(actions):
        y=315+j*90
        line(x+10,y+32,x+22,y+32)
        box(x+22,y,238,72,action,size=16)
    box(x,605,260,158,plan,'#eef2f7',16)

box(40,800,1720,106,[
    'Plan 0: Perform 1 → 2 → 3 → 4 → 5 → 6. Repeat 2–3 until a suitable candidate is found or the user exits.',
    'Sign in only when needed; always check eligibility. Confirmed reservation is the goal; physical collection occurs later.',
    'If unavailable, consider an alternative or an offered hold queue. A queue entry does not confirm pickup.'], '#dce8fb',19)
text(40,945,[
    'Reading the diagram: connecting lines show decomposition, not automatic navigation. Plans define execution order.',
    'Model assumptions: public catalogue search; campus login for reservation; policy-dependent eligibility and pickup options.',
    'Scope: proposed physical-book service. No verified campus policies or participant-test results. See report for full recovery paths.'],18)
text(40,1060,['Task IDs match task-analysis-report.md and hta-diagram.mmd.'],16)
svg.append('</svg>')
Path(__file__).with_name('hta-diagram.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8')
