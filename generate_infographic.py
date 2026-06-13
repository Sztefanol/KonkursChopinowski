"""
Infografika: Publicznosc Konkursu Chopinowskiego
Analiza czterech ankiet — zsumowane jako 'Przed konkursem' (A1+A2) i 'Po konkursie' (A3+A4)
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import numpy as np

# ============================================================
# KOLORY I STYL
# ============================================================
BG     = '#0D0D0D'
PANEL  = '#1C1C1C'
PANEL2 = '#222222'
GOLD   = '#C9A84C'
GOLD_L = '#E8C97A'
SILVER = '#909090'
WHITE  = '#F0F0F0'
BLUE   = '#4A90D9'
BLUE_L = '#7ABFEE'
JAPAN  = '#BC002D'
DIM    = '#444444'
PINK   = '#E87D8F'
RED    = '#E05C5C'

plt.rcParams.update({
    'font.family':       'DejaVu Sans',
    'text.color':        WHITE,
    'axes.facecolor':    PANEL,
    'axes.edgecolor':    DIM,
    'axes.labelcolor':   SILVER,
    'xtick.color':       SILVER,
    'ytick.color':       SILVER,
    'xtick.labelsize':   9,
    'ytick.labelsize':   8,
    'grid.color':        '#2E2E2E',
    'grid.linewidth':    0.5,
    'figure.facecolor':  BG,
    'axes.spines.top':   False,
    'axes.spines.right': False,
})

# ============================================================
# DANE I FUNKCJE SREDNIEJ WAZONEJ
# ============================================================
N1, N2, N3, N4 = 2380, 1063, 334, 269
N_PRZED = N1 + N2   # 3443
N_PO    = N3 + N4   # 603

LABELS_2 = ['Przed konkursem\n(A1 + A2)', 'Po konkursie\n(A3 + A4)']
COLORS_2  = [BLUE, GOLD]


def wp(v1, v2):
    return (v1 * N1 + v2 * N2) / N_PRZED


def wa(v3, v4):
    return (v3 * N3 + v4 * N4) / N_PO


# Pre-obliczone wartosci uzywane i w tytulach, i na wykresach
gf_p = wp(55.71, 50.71);  gf_a = wa(64.67, 61.71)
gm_p = wp(41.93, 46.19);  gm_a = wa(32.93, 36.43)
pl_p = wp(56.09, 50.99);  pl_a = wa(44.01, 48.33)
me_p_yes = wp(42.31, 43.84);  me_a_yes = wa(45.51, 43.49)
me_p_no  = wp(51.68, 50.89);  me_a_no  = wa(49.40, 52.04)
in_p_am  = wp(52.35, 56.16);  in_a_am  = wa(54.19, 54.28)
jp_przed = [wp(57.31, 51.36), wp(14.16, 15.33), wp(9.41, 6.96),  wp(19.12, 26.34)]
jp_po    = [wa(43.71, 49.44), wa(11.08, 13.38), wa(24.85, 14.87), wa(20.36, 22.30)]


def style_ax(ax, title=None, subtitle=None, ylabel=None, ylim=None):
    """Podstawowy styl osi z opcjonalnym tytulem (wniosek) i podtytulem (opis)."""
    ax.set_facecolor(PANEL)
    ax.yaxis.grid(True, alpha=0.25)
    ax.set_axisbelow(True)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    for sp in ['left', 'bottom']:
        ax.spines[sp].set_color(DIM)
    if title:
        pad = 55 if subtitle else 7
        ax.set_title(title, fontsize=9.5, fontweight='bold', color=GOLD, pad=pad)
    if subtitle:
        # Podtytul: szary opis tuż nad wykresem, pod tytułem-wnioskiem
        ax.text(0.5, 1.01, subtitle, transform=ax.transAxes,
                fontsize=7.5, color=SILVER, ha='center', va='bottom',
                linespacing=1.38, clip_on=False)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=8, color=SILVER)
    if ylim:
        ax.set_ylim(ylim)


# ============================================================
# FIGURA GLOWNA — 8 rzedow (bez sekcji 'Kluczowe wnioski')
# ============================================================
HEIGHT_RATIOS = [1.3, 1.3, 1.85, 1.65, 1.65, 1.45, 1.65, 0.3]
fig = plt.figure(figsize=(15, 47), facecolor=BG)
gs = gridspec.GridSpec(
    nrows=8, ncols=2,
    figure=fig,
    height_ratios=HEIGHT_RATIOS,
    hspace=1.25, wspace=0.38,
    left=0.06, right=0.94,
    top=0.978, bottom=0.008
)


# ============================================================
# NAGLOWEK
# ============================================================
ax_hdr = fig.add_subplot(gs[0, :])
ax_hdr.set_facecolor('#0A0A0A')
ax_hdr.axis('off')

n_white = 29
white_w = 1.0 / n_white
for i in range(n_white):
    ax_hdr.add_patch(mpatches.Rectangle(
        (i * white_w + 0.001, 0.0), white_w * 0.93, 0.13,
        facecolor='#FAFAFA', edgecolor='#111', lw=0.6,
        transform=ax_hdr.transAxes, clip_on=False))

for bp in [0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21, 22, 24, 25, 26, 28]:
    ax_hdr.add_patch(mpatches.Rectangle(
        ((bp + 0.62) * white_w, 0.068), white_w * 0.58, 0.08,
        facecolor='#111', edgecolor='#333',
        transform=ax_hdr.transAxes, clip_on=False))

ax_hdr.text(0.5, 0.87,
            'PUBLICZNOSC KONKURSU CHOPINOWSKIEGO',
            transform=ax_hdr.transAxes,
            fontsize=22, fontweight='bold', color=GOLD,
            ha='center', va='center', fontfamily='serif', fontstyle='italic')

ax_hdr.text(0.5, 0.57,
            'Analiza profilu demograficznego na podstawie czterech ankiet\n'
            'Ankiety 1-2: przed konkursem  |  Ankiety 3-4: po konkursie',
            transform=ax_hdr.transAxes,
            fontsize=11, color=SILVER, ha='center', va='center', linespacing=1.6)


# ============================================================
# SEKCJA 1 — UCZESTNICTWO  (pie chart)
# Wniosek 5: "Nx wiecej odpowiedzi PRZED niz PO Konkursie"
# ============================================================
ax_pie_host = fig.add_subplot(gs[1, :])
ax_pie_host.set_facecolor(PANEL)
ax_pie_host.axis('off')

ax_pie = ax_pie_host.inset_axes([0.12, 0.03, 0.38, 0.94])
ax_pie.set_facecolor(PANEL)

wedges, _, autotexts = ax_pie.pie(
    [N_PRZED, N_PO],
    colors=[BLUE, GOLD],
    explode=(0.04, 0.08),
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.62,
    wedgeprops=dict(edgecolor=BG, linewidth=2.5)
)
for at in autotexts:
    at.set_fontsize(13); at.set_fontweight('bold'); at.set_color(WHITE)

# Tytuł = wniosek nr 5
ratio = N_PRZED / N_PO
ax_pie_host.text(0.54, 0.97,
    f'{ratio:.1f}x WIECEJ ODPOWIEDZI PRZED NIZ PO KONKURSIE',
    transform=ax_pie_host.transAxes,
    fontsize=11.5, fontweight='bold', color=GOLD,
    ha='left', va='top')

# Podtytuł = opis wniosku
ax_pie_host.text(0.54, 0.80,
    f'Przed konkursem zebrano lacznie {N_PRZED:,} odpowiedzi (A1+A2),\n'
    f'a po konkursie jedynie {N_PO:,} (A3+A4). Najwieksze zaangazowanie\n'
    f'buduje oczekiwanie przed startem — po Konkursie entuzjazm ankietowy gwaltownie opada.',
    transform=ax_pie_host.transAxes,
    fontsize=9, color=SILVER, ha='left', va='top', linespacing=1.55)

# Wartości N pod spodem
ax_pie_host.text(0.54, 0.40,
    f'Przed konkursem\nN = {N_PRZED:,}  (A1 + A2)',
    transform=ax_pie_host.transAxes,
    fontsize=12, fontweight='bold', color=BLUE_L, ha='left', va='top', linespacing=1.4)

ax_pie_host.text(0.54, 0.18,
    f'Po konkursie\nN = {N_PO:,}  (A3 + A4)',
    transform=ax_pie_host.transAxes,
    fontsize=12, fontweight='bold', color=GOLD_L, ha='left', va='top', linespacing=1.4)


# ============================================================
# SEKCJA 2 — JEZYK / EFEKT JAPONSKI
# Wniosek 1: "2,4x wzrost japonskojezycznych respondentow po Konkursie"
# ============================================================
jp_ratio = jp_po[2] / jp_przed[2]
ax_jp = fig.add_subplot(gs[2, :])
style_ax(ax_jp,
    title=f'{jp_ratio:.1f}x wzrost japonskojezycznych respondentow po Konkursie',
    subtitle=(
        f'Udzial japonskojezycznych respondentow wzrosl z {jp_przed[2]:.1f}% do {jp_po[2]:.1f}%. '
        f'To efekt swietnych wynikow japonskich pianistow i ogromnego zainteresowania '
        f'tym sukcesem w japonskich mediach i mediach spolecznosciowych.'
    ),
    ylabel='%')

langs  = ['Polski', 'Angielski', 'Japonski', 'Inny']
x_jp   = np.arange(len(langs))
w_jp   = 0.32
b_pr   = ax_jp.bar(x_jp - w_jp/2, jp_przed, w_jp, color=BLUE, alpha=0.88,
                    label='Przed konkursem', edgecolor=BG, lw=1)
b_po_j = ax_jp.bar(x_jp + w_jp/2, jp_po,    w_jp, color=GOLD, alpha=0.88,
                    label='Po konkursie',    edgecolor=BG, lw=1)

for bars in [b_pr, b_po_j]:
    for bar in bars:
        h = bar.get_height()
        ax_jp.text(bar.get_x() + bar.get_width() / 2, h + 0.4,
                   f'{h:.1f}%', ha='center', va='bottom', fontsize=8, color=WHITE)

b_po_j[2].set_facecolor(JAPAN)
b_po_j[2].set_edgecolor(WHITE)
b_po_j[2].set_linewidth(2.2)
b_po_j[2].set_zorder(5)

ax_jp.annotate(
    f'Japonski:\n{jp_przed[2]:.1f}% -> {jp_po[2]:.1f}%',
    xy=(x_jp[2] + w_jp/2, jp_po[2]),
    xytext=(x_jp[2] + w_jp/2 + 0.6, jp_po[2] + 10),
    fontsize=9, color=WHITE, ha='center',
    arrowprops=dict(arrowstyle='->', color=JAPAN, lw=2),
    bbox=dict(boxstyle='round,pad=0.4', facecolor=JAPAN, edgecolor=WHITE, alpha=0.88, lw=1.2)
)

ax_jp.set_xticks(x_jp)
ax_jp.set_xticklabels(langs, fontsize=11)
ax_jp.set_ylim(0, 70)
ax_jp.legend(fontsize=9.5, facecolor=PANEL2, edgecolor=DIM, loc='upper right')
ax_jp.yaxis.grid(True, alpha=0.25)


# ============================================================
# SEKCJA 3 — PLEC + WIEK
# Wniosek 2 -> wykres plci: "Feminizacja po Konkursie (+X pp kobiet)"
# ============================================================
ax_g = fig.add_subplot(gs[3, 0])
style_ax(ax_g,
    title=f'Feminizacja po Konkursie (+{gf_a - gf_p:.1f} pp kobiet)',
    subtitle=(
        f'Kobiety stanowily {gf_p:.1f}% respondentow przed Konkursem, ale juz {gf_a:.1f}% po Konkursie.\n'
        f'Silna zmiana struktury plci moze swiadczyc o specyficznym profilu fanow-obserwatorow wynikow.'
    ),
    ylabel='%', ylim=(0, 80))

x_g = np.arange(2); wg = 0.3
ax_g.bar(x_g - wg/2, [gf_p, gf_a], wg, color=PINK,  alpha=0.9, label='Kobieta')
ax_g.bar(x_g + wg/2, [gm_p, gm_a], wg, color=BLUE,  alpha=0.9, label='Mezczyzna')
ax_g.set_xticks(x_g)
ax_g.set_xticklabels(LABELS_2, fontsize=8.5)
ax_g.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)
for v, xi, dx in [(gf_p, 0, -wg/2), (gf_a, 1, -wg/2),
                  (gm_p, 0,  wg/2), (gm_a, 1,  wg/2)]:
    ax_g.text(xi + dx, v + 1, f'{v:.1f}%', ha='center', va='bottom',
              fontsize=8.5, fontweight='bold', color=WHITE)

ax_g.annotate('', xy=(1 - wg/2, gf_a - 2), xytext=(0 - wg/2, gf_p + 2),
              arrowprops=dict(arrowstyle='->', color=PINK, lw=2))


ax_a = fig.add_subplot(gs[3, 1])
age_p = (43.89 * 2328 + 41.29 * 1035) / (2328 + 1035)
age_a = (46.15 * 322  + 45.11 * 262)  / (322  + 262)
med_p = (45 * 2328 + 42 * 1035) / (2328 + 1035)
med_a = (47 * 322  + 46 * 262)  / (322  + 262)
style_ax(ax_a, title='Wiek respondentow (lata)', ylabel='Wiek', ylim=(38, 52))

x_a = np.arange(2); wa2 = 0.28
b_mean = ax_a.bar(x_a - wa2/2, [age_p, age_a], wa2, color=GOLD,  alpha=0.88, label='Srednia')
b_med  = ax_a.bar(x_a + wa2/2, [med_p, med_a], wa2, color=BLUE_L, alpha=0.88, label='Mediana')
ax_a.set_xticks(x_a); ax_a.set_xticklabels(LABELS_2, fontsize=8.5)
ax_a.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)
for bars in [b_mean, b_med]:
    for bar in bars:
        ax_a.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                  f'{bar.get_height():.1f}', ha='center', va='bottom',
                  fontsize=8.5, fontweight='bold', color=WHITE)


# ============================================================
# SEKCJA 4 — KRAJ + WIELKOSC MIASTA
# Wniosek 3 -> wykres kraju: "Internacjonalizacja: Polska z X% do Y%"
# ============================================================
ax_co = fig.add_subplot(gs[4, 0])
style_ax(ax_co,
    title=f'Internacjonalizacja: Polska z {pl_p:.1f}% do {pl_a:.1f}%',
    subtitle=(
        f'Odsetek respondentow z Polski spada o {pl_p - pl_a:.1f} pp po Konkursie.\n'
        f'Konkurs przyciaga coraz bardziej miedzynarodowa publicznosc — '
        f'oddzwiek globalny narasta po ogloszeniu wynikow.'
    ),
    ylabel='%', ylim=(0, 118))

ot_p = 100 - pl_p;  ot_a = 100 - pl_a
x_co = np.arange(2)
ax_co.bar(x_co, [pl_p, pl_a], 0.45, color=RED,    alpha=0.85, label='Polska')
ax_co.bar(x_co, [ot_p, ot_a], 0.45, bottom=[pl_p, pl_a],
          color=SILVER, alpha=0.55, label='Inne kraje')
ax_co.set_xticks(x_co); ax_co.set_xticklabels(LABELS_2, fontsize=8.5)
ax_co.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)

for i, (p, o) in enumerate([(pl_p, ot_p), (pl_a, ot_a)]):
    ax_co.text(i, p * 0.48, f'{p:.1f}%', ha='center', va='center',
               fontsize=9, color=WHITE, fontweight='bold')
    ax_co.text(i, p + o * 0.48, f'{o:.1f}%', ha='center', va='center',
               fontsize=9, color=BG, fontweight='bold')


ax_ci = fig.add_subplot(gs[4, 1])
style_ax(ax_ci, title='Wielkosc miejsca zamieszkania', ylabel='%')

city_labels = ['>10 mln', '1-10 mln', '250k-1M', '50k-250k', '<50k', 'Wies']
cv_p = [wp(6.51, 6.11),  wp(27.39, 28.32), wp(23.11, 21.64),
        wp(19.03, 19.19), wp(14.54, 15.52), wp(8.53, 8.09)]
cv_a = [wa(13.47, 10.78), wa(24.25, 24.54), wa(23.95, 26.02),
        wa(18.86, 17.84), wa(12.28, 13.38), wa(5.39, 6.69)]

x_ci = np.arange(len(city_labels)); wci = 0.33
b_cp = ax_ci.bar(x_ci - wci/2, cv_p, wci, color=BLUE, alpha=0.88, label='Przed')
b_ca = ax_ci.bar(x_ci + wci/2, cv_a, wci, color=GOLD, alpha=0.88, label='Po')
b_ca[0].set_edgecolor(WHITE); b_ca[0].set_linewidth(2.2)
ax_ci.text(x_ci[0] + wci/2, cv_a[0] + 0.6, 'x2!', ha='center',
           fontsize=9, color=GOLD_L, fontweight='bold')
ax_ci.set_xticks(x_ci)
ax_ci.set_xticklabels(city_labels, fontsize=8, rotation=30, ha='right')
ax_ci.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)
ax_ci.set_ylim(0, 36)


# ============================================================
# SEKCJA 5 — WYKSZTALCENIE
# ============================================================
ax_edu = fig.add_subplot(gs[5, :])
style_ax(ax_edu,
    title='Wyksztalcenie respondentow — dominuje poziom magisterski',
    ylabel='%')

edu_labels = ['Magisterskie\n(II st.)', 'Licencjat\n(I st.)', 'Doktorat',
              'Srednie', 'Policealne', 'Inne / Podst.']
edu_p = [wp(47.94, 45.06), wp(18.40, 17.31), wp(11.93, 11.67),
         wp(11.64, 14.21), wp(4.03,  4.61),  wp(6.04,  7.14)]
edu_a = [wa(45.21, 47.96), wa(24.25, 19.33), wa(12.28, 14.87),
         wa(8.68,  10.04), wa(4.49,  4.09),  wa(5.09,  3.72)]

x_edu = np.arange(len(edu_labels)); w_edu = 0.33
b_ep = ax_edu.bar(x_edu - w_edu/2, edu_p, w_edu, color=BLUE, alpha=0.88,
                   label='Przed konkursem', edgecolor=BG, lw=0.8)
b_ea = ax_edu.bar(x_edu + w_edu/2, edu_a, w_edu, color=GOLD, alpha=0.88,
                   label='Po konkursie',    edgecolor=BG, lw=0.8)

for bars in [b_ep, b_ea]:
    for bar in bars:
        h = bar.get_height()
        ax_edu.text(bar.get_x() + bar.get_width()/2, h + 0.3,
                    f'{h:.1f}', ha='center', va='bottom', fontsize=7.5, color=WHITE)

ax_edu.set_xticks(x_edu); ax_edu.set_xticklabels(edu_labels, fontsize=9.5)
ax_edu.set_ylim(0, 60)
ax_edu.legend(fontsize=9.5, facecolor=PANEL2, edgecolor=DIM, loc='upper right')
ax_edu.yaxis.grid(True, alpha=0.25)


# ============================================================
# SEKCJA 6 — WYKSZTALCENIE MUZ. + GRA NA INSTRUMENCIE
# Wniosek 4 -> wykres muzyczne: "Muzycznie swiadoma, zaangazowana publicznosc — stabilna"
# ============================================================
ax_me = fig.add_subplot(gs[6, 0])
style_ax(ax_me,
    title='Muzycznie swiadoma, zaangazowana publicznosc — stabilna',
    subtitle=(
        f'Ok. {me_p_yes:.0f}% ma wyksztalcenie muzyczne, ~{in_p_am:.0f}% gra amatorsko.\n'
        f'Profil muzyczny wyjatkowo stabilny przed i po Konkursie — '
        f'to oddana, kompetentna publicznosc.'
    ),
    ylabel='%', ylim=(0, 68))

x_me = np.arange(2); w_me = 0.28
ax_me.bar(x_me - w_me/2, [me_p_yes, me_a_yes], w_me, color=GOLD,  alpha=0.9, label='Tak')
ax_me.bar(x_me + w_me/2, [me_p_no,  me_a_no],  w_me, color=SILVER, alpha=0.65, label='Nie')
ax_me.set_xticks(x_me); ax_me.set_xticklabels(LABELS_2, fontsize=8.5)
ax_me.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)
for v, xi, dx in [(me_p_yes, 0, -w_me/2), (me_a_yes, 1, -w_me/2),
                  (me_p_no,  0,  w_me/2), (me_a_no,  1,  w_me/2)]:
    ax_me.text(xi + dx, v + 0.5, f'{v:.1f}%', ha='center', va='bottom',
               fontsize=8.5, fontweight='bold', color=WHITE)


ax_in = fig.add_subplot(gs[6, 1])
style_ax(ax_in, title='Gra na instrumencie', ylabel='%', ylim=(0, 68))

in_p_no  = wp(29.75, 26.62);  in_a_no  = wa(25.45, 26.39)
in_p_pro = wp(12.90, 12.23);  in_a_pro = wa(13.77, 12.27)

x_in = np.arange(2); w_in = 0.22
b_am  = ax_in.bar(x_in - w_in,  [in_p_am,  in_a_am],  w_in, color=GOLD,   alpha=0.88, label='Amatorsko')
b_no  = ax_in.bar(x_in,         [in_p_no,  in_a_no],  w_in, color=SILVER,  alpha=0.65, label='Nie gra')
b_pro = ax_in.bar(x_in + w_in,  [in_p_pro, in_a_pro], w_in, color=BLUE_L,  alpha=0.88, label='Zawodowo')
for bars in [b_am, b_no, b_pro]:
    for bar in bars:
        h = bar.get_height()
        ax_in.text(bar.get_x() + bar.get_width()/2, h + 0.4,
                   f'{h:.1f}', ha='center', va='bottom', fontsize=7.5, color=WHITE)
ax_in.set_xticks(x_in); ax_in.set_xticklabels(LABELS_2, fontsize=8.5)
ax_in.legend(fontsize=8.5, facecolor=PANEL2, edgecolor=DIM)


# ============================================================
# STOPKA
# ============================================================
ax_ft = fig.add_subplot(gs[7, :])
ax_ft.set_facecolor(BG)
ax_ft.axis('off')
ax_ft.text(
    0.5, 0.55,
    f'Konkurs Chopinowski  |  Analiza danych z ankiet  |  '
    f'Przed: N = {N1:,} + {N2:,} = {N_PRZED:,}   |   Po: N = {N3} + {N4} = {N_PO}',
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
