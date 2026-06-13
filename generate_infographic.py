"""
Infografika: Publicznosc Konkursu Chopinowskiego
Analiza czterech ankiet (2 przed, 2 po konkursie)
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import numpy as np
from matplotlib.patches import FancyBboxPatch

# ============================================================
# KOLORY I STYL
# ============================================================
BG      = '#0D0D0D'
PANEL   = '#1C1C1C'
PANEL2  = '#222222'
GOLD    = '#C9A84C'
GOLD_L  = '#E8C97A'
SILVER  = '#909090'
WHITE   = '#F0F0F0'
BLUE    = '#4A90D9'
BLUE_L  = '#7ABFEE'
JAPAN   = '#BC002D'
DIM     = '#444444'
PINK    = '#E87D8F'
RED     = '#E05C5C'

BEFORE_COLORS = [BLUE, BLUE_L]
AFTER_COLORS  = [GOLD, GOLD_L]

plt.rcParams.update({
    'font.family':       'DejaVu Sans',
    'text.color':        WHITE,
    'axes.facecolor':    PANEL,
    'axes.edgecolor':    DIM,
    'axes.labelcolor':   SILVER,
    'xtick.color':       SILVER,
    'ytick.color':       SILVER,
    'xtick.labelsize':   8,
    'ytick.labelsize':   8,
    'grid.color':        '#2E2E2E',
    'grid.linewidth':    0.5,
    'figure.facecolor':  BG,
    'axes.spines.top':   False,
    'axes.spines.right': False,
})

SURVEYS_SHORT = ['A1', 'A2', 'A3', 'A4']
SURVEYS_LONG  = ['Ankieta 1\n(przed)', 'Ankieta 2\n(przed)', 'Ankieta 3\n(po)', 'Ankieta 4\n(po)']
BAR_COLORS    = [BLUE, BLUE_L, GOLD, GOLD_L]
N_VALS        = [2380, 1063, 334, 269]


def style_ax(ax, title=None, ylabel=None, ylim=None, divider=True):
    """Apply common styling to an axes."""
    ax.set_facecolor(PANEL)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    for sp in ['left', 'bottom']:
        ax.spines[sp].set_color(DIM)
    if title:
        ax.set_title(title, fontsize=9.5, fontweight='bold', color=GOLD, pad=6)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=8, color=SILVER)
    if ylim:
        ax.set_ylim(ylim)
    if divider:
        ax.axvline(x=1.5, color=GOLD, linestyle='--', alpha=0.4, lw=1.2, zorder=0)


def add_before_after_labels(ax, y_frac=0.95):
    """Add tiny 'przed / po' labels around divider line."""
    ax.text(0.36, y_frac, 'PRZED', transform=ax.transAxes,
            fontsize=6.5, color=BLUE_L, ha='right', va='top', alpha=0.8)
    ax.text(0.40, y_frac, 'PO', transform=ax.transAxes,
            fontsize=6.5, color=GOLD, ha='left', va='top', alpha=0.8)


# ============================================================
# FIGURA GLOWNA
# ============================================================
fig = plt.figure(figsize=(15, 56), facecolor=BG)

HEIGHT_RATIOS = [1.3, 1.0, 1.5, 1.2, 1.2, 1.2, 1.2, 1.2, 1.8, 0.35]
gs = gridspec.GridSpec(
    nrows=len(HEIGHT_RATIOS), ncols=2,
    figure=fig,
    height_ratios=HEIGHT_RATIOS,
    hspace=0.65, wspace=0.38,
    left=0.06, right=0.94,
    top=0.978, bottom=0.008
)


# ============================================================
# NAGLOWEK
# ============================================================
ax_hdr = fig.add_subplot(gs[0, :])
ax_hdr.set_facecolor('#0A0A0A')
ax_hdr.axis('off')

# Klawiatura fortepianowa (dekoracja)
n_white = 29
white_w = 1.0 / n_white
for i in range(n_white):
    rect = mpatches.Rectangle(
        (i * white_w + 0.001, 0.0), white_w * 0.93, 0.13,
        facecolor='#FAFAFA', edgecolor='#111', lw=0.6,
        transform=ax_hdr.transAxes, clip_on=False
    )
    ax_hdr.add_patch(rect)

black_pattern = [0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21, 22, 24, 25, 26, 28]
for bp in black_pattern:
    xb = (bp + 0.62) * white_w
    rect = mpatches.Rectangle(
        (xb, 0.068), white_w * 0.58, 0.08,
        facecolor='#111', edgecolor='#333',
        transform=ax_hdr.transAxes, clip_on=False
    )
    ax_hdr.add_patch(rect)

ax_hdr.text(0.5, 0.87,
            'PUBLICZNOSC KONKURSU CHOPINOWSKIEGO',
            transform=ax_hdr.transAxes,
            fontsize=22, fontweight='bold', color=GOLD,
            ha='center', va='center', fontfamily='serif',
            fontstyle='italic')

ax_hdr.text(0.5, 0.60,
            'Analiza profilu demograficznego na podstawie czterech ankiet',
            transform=ax_hdr.transAxes,
            fontsize=11.5, color=SILVER, ha='center', va='center')

# Legenda ankiet
legend_items = [
    mpatches.Patch(color=BLUE,   label='Ankieta 1 — przed konkursem  (N=2 380)'),
    mpatches.Patch(color=BLUE_L, label='Ankieta 2 — przed konkursem  (N=1 063)'),
    mpatches.Patch(color=GOLD,   label='Ankieta 3 — po konkursie       (N=334)'),
    mpatches.Patch(color=GOLD_L, label='Ankieta 4 — po konkursie       (N=269)'),
]
ax_hdr.legend(handles=legend_items, loc='lower center', bbox_to_anchor=(0.5, 0.08),
              ncol=4, fontsize=8.5, facecolor='#1A1A1A', edgecolor=DIM,
              framealpha=0.9, handlelength=1.2)


# ============================================================
# SEKCJA 1 — UCZESTNICTWO
# ============================================================
ax_part = fig.add_subplot(gs[1, :])
style_ax(ax_part, title='UCZESTNICTWO W ANKIECIE — 7x MNIEJ ODPOWIEDZI PO KONKURSIE',
         ylabel='Liczba odpowiedzi', divider=False)

bars = ax_part.bar(SURVEYS_LONG, N_VALS, color=BAR_COLORS,
                   alpha=0.88, width=0.45, edgecolor=BG, lw=1.5)
for bar, n in zip(bars, N_VALS):
    ax_part.text(bar.get_x() + bar.get_width() / 2,
                 bar.get_height() + 35,
                 f'N = {n:,}', ha='center', va='bottom',
                 fontsize=10.5, fontweight='bold', color=WHITE)

ax_part.set_ylim(0, 2900)
ax_part.axvline(x=1.5, color=GOLD, linestyle='--', alpha=0.45, lw=1.5)
ax_part.text(0.74, 0.80, '7x mniej odpowiedzi\npo Konkursie',
             transform=ax_part.transAxes, fontsize=9.5, color=GOLD_L, ha='center',
             bbox=dict(boxstyle='round,pad=0.45', facecolor='#1A1A1A',
                       edgecolor=GOLD, alpha=0.9))

# Strzalka "spadek"
ax_part.annotate('',
    xy=(2.0, 700), xytext=(0.95, 2200),
    arrowprops=dict(arrowstyle='->', color=GOLD, lw=2.2))

add_before_after_labels(ax_part, 0.98)


# ============================================================
# SEKCJA 2 — EFEKT JAPONSKI (pelna szerokosc)
# ============================================================
ax_jp = fig.add_subplot(gs[2, :])
style_ax(ax_jp,
         title='EFEKT JAPONSKI — TRZYKROTNY WZROST JAPONSKOJEZYCZNYCH RESPONDENTOW PO KONKURSIE',
         ylabel='%', divider=False)

langs    = ['Polski', 'Angielski', 'Japonski', 'Inny']
jp_data  = {
    'A1 (przed)': [57.31, 14.16, 9.41,  19.12],
    'A2 (przed)': [51.36, 15.33, 6.96,  26.34],
    'A3 (po)':    [43.71, 11.08, 24.85, 20.36],
    'A4 (po)':    [49.44, 13.38, 14.87, 22.30],
}
jp_colors = [BLUE, BLUE_L, GOLD, GOLD_L]

x_jp = np.arange(len(langs))
w_jp = 0.19

for idx, (label, vals) in enumerate(jp_data.items()):
    offset = (idx - 1.5) * w_jp
    b = ax_jp.bar(x_jp + offset, vals, w_jp,
                  color=jp_colors[idx], alpha=0.88,
                  label=label, edgecolor=BG, lw=0.8)

# Wyroznienie japonskiego slupka w A3 (idx=2, lang idx=2)
offset_a3 = (2 - 1.5) * w_jp
jp_x = 2 + offset_a3
jp_y = 24.85
ax_jp.bar([jp_x], [jp_y], w_jp,
          color=JAPAN, alpha=1.0, edgecolor=WHITE, lw=2.0, zorder=5)
ax_jp.text(jp_x, jp_y + 0.8, '24,85%', ha='center', va='bottom',
           fontsize=9.5, fontweight='bold', color=JAPAN)

ax_jp.set_xticks(x_jp)
ax_jp.set_xticklabels(langs, fontsize=10)
ax_jp.set_ylim(0, 70)
ax_jp.legend(loc='upper right', fontsize=8.5, facecolor=PANEL2,
             edgecolor=DIM, framealpha=0.9)
ax_jp.axvline(x=1.5, color=DIM, linestyle='--', alpha=0.3, lw=1)

ax_jp.annotate('Japonski: 7% -> 25%\n(przed -> po Konkursie)',
    xy=(jp_x, jp_y), xytext=(jp_x + 0.65, jp_y + 12),
    fontsize=9, color=WHITE, ha='center',
    arrowprops=dict(arrowstyle='->', color=JAPAN, lw=2),
    bbox=dict(boxstyle='round,pad=0.4', facecolor=JAPAN, edgecolor=WHITE,
              alpha=0.85, lw=1.2))


# ============================================================
# SEKCJA 3 — PLEC (lewo) + WIEK (prawo)
# ============================================================
ax_g = fig.add_subplot(gs[3, 0])
style_ax(ax_g, title='PLEC RESPONDENTOW', ylabel='%', ylim=(0, 78))

gf = [55.71, 50.71, 64.67, 61.71]
gm = [41.93, 46.19, 32.93, 36.43]
x_g = np.arange(4)
wg  = 0.35
ax_g.bar(x_g - wg/2, gf, wg, color=PINK,   alpha=0.9, label='Kobieta')
ax_g.bar(x_g + wg/2, gm, wg, color=BLUE,   alpha=0.9, label='Mezczyzna')
ax_g.set_xticks(x_g); ax_g.set_xticklabels(SURVEYS_SHORT, fontsize=9)
ax_g.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)

# Strzalka wzrostu kobiet
ax_g.annotate('', xy=(2 - wg/2, 64), xytext=(1 - wg/2, 50.5),
              arrowprops=dict(arrowstyle='->', color=PINK, lw=2))
ax_g.text(2.5, 69, '+9 pp\nkobiet\npo K.', fontsize=8, color=PINK, ha='center',
          fontweight='bold')
add_before_after_labels(ax_g)


ax_a = fig.add_subplot(gs[3, 1])
style_ax(ax_a, title='WIEK RESPONDENTOW (lata)', ylabel='Wiek', ylim=(36, 52))

age_mean = [43.89, 41.29, 46.15, 45.11]
age_med  = [45,    42,    47,    46   ]
x_a = np.arange(4)
ax_a.plot(x_a, age_mean, 'o-', color=GOLD,   lw=2.2, ms=9, label='Srednia', zorder=5)
ax_a.plot(x_a, age_med,  's--', color=BLUE_L, lw=2.2, ms=9, label='Mediana', zorder=5)
ax_a.fill_between(x_a, age_mean, age_med, alpha=0.08, color=GOLD)
ax_a.set_xticks(x_a); ax_a.set_xticklabels(SURVEYS_SHORT, fontsize=9)
ax_a.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)
ax_a.text(0.54, 0.12, 'Po Konkursie\nnieco starsi respondenci',
          transform=ax_a.transAxes, fontsize=7.5, color=GOLD_L, ha='center',
          bbox=dict(boxstyle='round,pad=0.35', facecolor='#111', edgecolor=GOLD, alpha=0.85))
add_before_after_labels(ax_a)


# ============================================================
# SEKCJA 4 — KRAJ (lewo) + WIELKOSC MIASTA (prawo)
# ============================================================
ax_co = fig.add_subplot(gs[4, 0])
style_ax(ax_co, title='KRAJ RESPONDENTOW', ylabel='%', ylim=(0, 118))

pl_vals  = [56.09, 50.99, 44.01, 48.33]
oth_vals = [43.91, 49.01, 55.99, 51.67]
x_co = np.arange(4)
ax_co.bar(x_co, pl_vals,  0.5, color=RED,    alpha=0.85, label='Polska')
ax_co.bar(x_co, oth_vals, 0.5, bottom=pl_vals, color=SILVER, alpha=0.55, label='Inne kraje')
ax_co.set_xticks(x_co); ax_co.set_xticklabels(SURVEYS_SHORT, fontsize=9)
ax_co.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)

for i, (p, o) in enumerate(zip(pl_vals, oth_vals)):
    ax_co.text(i, p * 0.48, f'{p:.0f}%', ha='center', va='center',
               fontsize=8.5, color=WHITE, fontweight='bold')
    ax_co.text(i, p + o * 0.48, f'{o:.0f}%', ha='center', va='center',
               fontsize=8.5, color=BG, fontweight='bold')

ax_co.text(0.58, 0.85, 'Po Konkursie:\nbardziej\nmiedzynarodowa',
           transform=ax_co.transAxes, fontsize=7.5, color=GOLD_L, ha='center',
           bbox=dict(boxstyle='round,pad=0.35', facecolor='#111', edgecolor=GOLD, alpha=0.85))
add_before_after_labels(ax_co)


ax_ci = fig.add_subplot(gs[4, 1])
style_ax(ax_ci, title='WIELKOSC MIEJSCA ZAMIESZKANIA', ylabel='%', divider=False)

city_labels = ['>10 mln', '1-10 mln', '250k-1M', '50k-250k', '<50k', 'Wies']
v_before = [6.51,  27.39, 23.11, 19.03, 14.54, 8.53]
v_after  = [13.47, 24.25, 23.95, 18.86, 12.28, 5.39]
x_ci = np.arange(len(city_labels))
wci  = 0.35
b_bef = ax_ci.bar(x_ci - wci/2, v_before, wci, color=BLUE,  alpha=0.88, label='Przed (A1)')
b_aft = ax_ci.bar(x_ci + wci/2, v_after,  wci, color=GOLD,  alpha=0.88, label='Po (A3)')

# Wyroznienie megamiast
b_aft[0].set_edgecolor(WHITE); b_aft[0].set_linewidth(2.5)
ax_ci.text(x_ci[0] + wci/2, 14.2, 'x2 !', ha='center', fontsize=9,
           color=GOLD_L, fontweight='bold')

ax_ci.set_xticks(x_ci)
ax_ci.set_xticklabels(city_labels, fontsize=7.5, rotation=30, ha='right')
ax_ci.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)
ax_ci.set_ylim(0, 36)


# ============================================================
# SEKCJA 5 — WYKSZTALCENIE (pelna szerokosc)
# ============================================================
ax_edu = fig.add_subplot(gs[5, :])
style_ax(ax_edu,
         title='WYKSZTALCENIE — DOMINUJE POZIOM MAGISTERSKI, PROFIL STABILNY WE WSZYSTKICH ANKIETACH',
         ylabel='%', divider=False)

edu_labels = ['Magisterskie\n(II st.)', 'Licencjat\n(I st.)', 'Doktorat',
              'Srednie', 'Policealne', 'Inne / Podst.']
edu_data = [
    [47.94, 18.40, 11.93, 11.64, 4.03, 5.70],
    [45.06, 17.31, 11.67, 14.21, 4.61, 7.14],
    [45.21, 24.25, 12.28,  8.68, 4.49, 5.09],
    [47.96, 19.33, 14.87, 10.04, 4.09, 3.72],
]
x_edu = np.arange(len(edu_labels))
w_edu = 0.19

for idx, (vals, col) in enumerate(zip(edu_data, BAR_COLORS)):
    offset = (idx - 1.5) * w_edu
    ax_edu.bar(x_edu + offset, vals, w_edu, color=col,
               alpha=0.88, edgecolor=BG, lw=0.8,
               label=SURVEYS_SHORT[idx])

ax_edu.set_xticks(x_edu)
ax_edu.set_xticklabels(edu_labels, fontsize=9.5)
ax_edu.set_ylim(0, 58)
ax_edu.legend(loc='upper right', fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)


# ============================================================
# SEKCJA 6 — WYKSZTALCENIE MUZ. (lewo) + GRA NA INSTR. (prawo)
# ============================================================
ax_me = fig.add_subplot(gs[6, 0])
style_ax(ax_me, title='WYKSZTALCENIE MUZYCZNE', ylabel='%', ylim=(0, 65))

me_yes = [42.31, 43.84, 45.51, 43.49]
me_no  = [51.68, 50.89, 49.40, 52.04]
x_me = np.arange(4); w_me = 0.35
ax_me.bar(x_me - w_me/2, me_yes, w_me, color=GOLD,   alpha=0.9, label='Tak')
ax_me.bar(x_me + w_me/2, me_no,  w_me, color=SILVER, alpha=0.65, label='Nie')
ax_me.set_xticks(x_me); ax_me.set_xticklabels(SURVEYS_SHORT, fontsize=9)
ax_me.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)
ax_me.text(0.5, 0.12, '~43% ma wyksztalcenie muzyczne\nstabilne we wszystkich ankietach',
           transform=ax_me.transAxes, fontsize=7.5, color=GOLD_L, ha='center',
           bbox=dict(boxstyle='round,pad=0.35', facecolor='#111', edgecolor=GOLD, alpha=0.85))
add_before_after_labels(ax_me)


ax_in = fig.add_subplot(gs[6, 1])
style_ax(ax_in, title='GRA NA INSTRUMENCIE', ylabel='%', ylim=(0, 70))

in_am  = [52.35, 56.16, 54.19, 54.28]
in_no  = [29.75, 26.62, 25.45, 26.39]
in_pro = [12.90, 12.23, 13.77, 12.27]
x_in = np.arange(4)
ax_in.plot(x_in, in_am,  'o-',  color=GOLD,   lw=2.2, ms=9, label='Amatorsko')
ax_in.plot(x_in, in_no,  's--', color=SILVER,  lw=2.2, ms=9, label='Nie gra')
ax_in.plot(x_in, in_pro, '^:',  color=BLUE_L,  lw=2.2, ms=9, label='Zawodowo')
ax_in.set_xticks(x_in); ax_in.set_xticklabels(SURVEYS_SHORT, fontsize=9)
ax_in.legend(fontsize=8, facecolor=PANEL2, edgecolor=DIM)
ax_in.text(0.5, 0.12, '~53% gra amatorsko — stabilne',
           transform=ax_in.transAxes, fontsize=8, color=GOLD_L, ha='center',
           bbox=dict(boxstyle='round,pad=0.35', facecolor='#111', edgecolor=GOLD, alpha=0.85))
add_before_after_labels(ax_in)


# ============================================================
# SEKCJA 7 — SES (pelna szerokosc)
# ============================================================
ax_ses = fig.add_subplot(gs[7, :])
style_ax(ax_ses,
         title='STATUS SPOLECZNO-EKONOMICZNY (SES) — NIEZMIENNIE PRZEKROJOWY (MEDIANA = 3 WE WSZYSTKICH ANKIETACH)',
         ylabel='SES (skala 1-8)', ylim=(0, 6), divider=False)

ses_means = [2.99, 3.10, 2.96, 2.95]
ses_stds  = [1.59, 1.69, 1.65, 1.67]
x_ses = np.arange(4)

ax_ses.errorbar(x_ses, ses_means, yerr=ses_stds,
                fmt='o-', color=GOLD, ecolor=SILVER,
                lw=2.5, ms=11, capsize=8, capthick=2,
                label='Srednia +/- SD', zorder=5)
ax_ses.axhline(y=3, color=GOLD_L, linestyle=':', alpha=0.6, lw=1.8, label='Mediana = 3')
ax_ses.fill_between(x_ses,
                    [m - s for m, s in zip(ses_means, ses_stds)],
                    [m + s for m, s in zip(ses_means, ses_stds)],
                    alpha=0.07, color=GOLD)
ax_ses.set_xticks(x_ses); ax_ses.set_xticklabels(SURVEYS_LONG, fontsize=9.5)
ax_ses.legend(fontsize=9, facecolor=PANEL2, edgecolor=DIM, loc='upper right')
ax_ses.axvline(x=1.5, color=GOLD, linestyle='--', alpha=0.4, lw=1.5)
ax_ses.text(0.5, 0.78,
            'Konkurs Chopinowski przyciaga publicznosc ze wszystkich warstw spolecznych\n'
            'Mediana SES = 3 we wszystkich czterech ankietach — brak efektu elitarnosci',
            transform=ax_ses.transAxes, fontsize=9.5, color=WHITE, ha='center', va='center',
            linespacing=1.5,
            bbox=dict(boxstyle='round,pad=0.55', facecolor='#1A1A1A',
                      edgecolor=GOLD, alpha=0.9))
add_before_after_labels(ax_ses)


# ============================================================
# SEKCJA 8 — WNIOSKI
# ============================================================
ax_wn = fig.add_subplot(gs[8, :])
ax_wn.set_facecolor('#0E0E0E')
ax_wn.axis('off')

ax_wn.text(0.5, 0.97,
           'KLUCZOWE WNIOSKI',
           transform=ax_wn.transAxes,
           fontsize=17, fontweight='bold', color=GOLD,
           ha='center', va='top', fontfamily='serif', fontstyle='italic')

conclusions = [
    (JAPAN,  '1.',
     '3x wzrost japonskojezycznych respondentow po Konkursie',
     'Udzial japonskojezycznych respondentow wzrosl z ok. 7% do 25% (Ankieta 3).\n'
     'To efekt swietnych wynikow japonskich pianistow i ogromnego zainteresowania\n'
     'tym sukcesem w japonskich mediach i mediach spolecznosciowych.'),

    (PINK,   '2.',
     'Feminizacja po Konkursie (+9 punktow procentowych)',
     'Kobiety stanowily 56% respondentow przed Konkursem,\n'
     'ale juz 65% po Konkursie. Silna zmiana struktury plyci\n'
     'moze swiadczyc o specyficznym profilu fanow-obserwatorow wynikow.'),

    (RED,    '3.',
     'Internacjonalizacja: Polska z 56% do 44%',
     'Odsetek respondentow z Polski spada z 56% (A1) do 44% (A3).\n'
     'Konkurs wyraznie przyciaga miedzynarodowa publicznosc,\n'
     'zas jego oddzwiek globalny narasta po ogloszeniu wynikow.'),

    (GOLD,   '4.',
     'Muzycznie swiadoma, zaangazowana publicznosc — stabilna',
     'Okolo 43% ma wyksztalcenie muzyczne, ~53% gra amatorsko.\n'
     'Ten profil jest wyjatkowo stabilny we wszystkich 4 ankietach —\n'
     'to oddana, kompetentna publicznosc, niezmiennie przez caly konkurs.'),

    (BLUE,   '5.',
     '7x spadek liczby odpowiedzi przed -> po Konkursie',
     'Liczba respondentow spada z 2 380 (A1) do 269 (A4).\n'
     'Najwieksze zaangazowanie buduje oczekiwanie i napiecie przed startem.\n'
     'Po zakonczeniu entuzjazm ankietowy opada, lecz profil demograficzny pozostaje zblizona.'),
]

y_step = 0.177
y_start = 0.865
for i, (color, num, title, desc) in enumerate(conclusions):
    y = y_start - i * y_step
    # Kolo z numerem
    circ = mpatches.Circle((0.025, y - 0.01), radius=0.017,
                            transform=ax_wn.transAxes,
                            facecolor=color, edgecolor=WHITE, lw=1.3, clip_on=False)
    ax_wn.add_patch(circ)
    ax_wn.text(0.025, y - 0.01, num, transform=ax_wn.transAxes,
               fontsize=9, fontweight='bold',
               color=BG if color == GOLD else WHITE,
               ha='center', va='center')
    # Tytul wniosku
    ax_wn.text(0.055, y, title, transform=ax_wn.transAxes,
               fontsize=10.5, fontweight='bold', color=color,
               ha='left', va='top')
    # Opis
    ax_wn.text(0.055, y - 0.038, desc, transform=ax_wn.transAxes,
               fontsize=8.5, color=SILVER, ha='left', va='top', linespacing=1.45)


# ============================================================
# STOPKA
# ============================================================
ax_ft = fig.add_subplot(gs[9, :])
ax_ft.set_facecolor(BG)
ax_ft.axis('off')
ax_ft.text(
    0.5, 0.55,
    'Konkurs Chopinowski  |  Analiza danych z ankiet  |  '
    'N = 2 380 + 1 063 (przed) / 334 + 269 (po)',
    transform=ax_ft.transAxes, fontsize=8.5, color=DIM, ha='center', va='center'
)


# ============================================================
# ZAPIS
# ============================================================
OUTPUT_PATH = '/workspace/infografika_chopin.png'
plt.savefig(OUTPUT_PATH, dpi=160, bbox_inches='tight',
            facecolor=BG, edgecolor='none')
plt.close(fig)
print(f'Zapisano: {OUTPUT_PATH}')
