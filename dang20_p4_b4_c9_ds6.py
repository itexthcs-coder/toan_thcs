import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def _tikz_double_tally(rows, w_lbl=1.8, h1='Dãy $I$', h2='Dãy $II$', h0='Nhóm'):
    n_rows = len(rows) + 1
    max_b1 = max((c1 + 4) // 5 for _, c1, _ in rows)
    max_b2 = max((c2 + 4) // 5 for _, _, c2 in rows)
    w_c1 = max(2, max_b1) * 0.48 + 0.35
    w_c2 = max(2, max_b2) * 0.48 + 0.35
    w_tot = w_lbl + w_c1 + w_c2
    h_row = 0.56
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl + w_c1, w_lbl + w_c1, h_tot),
    ]
    for r in range(1, n_rows):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    yh = h_tot - 0.5 * h_row
    lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yh, h0))
    lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl + w_c1 / 2.0, yh, h1))
    lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl + w_c1 + w_c2 / 2.0, yh, h2))
    for i, (lbl, c1, c2) in enumerate(rows):
        yc = h_tot - (i + 1.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for col_x, cnt in [(w_lbl, c1), (w_lbl + w_c1, c2)]:
            full_b = cnt // 5
            rem = cnt % 5
            n_b = full_b + (1 if rem > 0 else 0)
            for b in range(n_b):
                x0 = col_x + 0.18 + b * 0.46
                y0 = yc - 0.15
                s = 0.30
                k_s = 5 if b < full_b else rem
                if k_s >= 1:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0, x0, y0 + s))
                if k_s >= 2:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0 + s))
                if k_s >= 3:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0 + s, x0 + s, y0))
                if k_s >= 4:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0, x0, y0))
                if k_s >= 5:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def _hatch_rect(lines, x1, y1, x2, y2):
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    lines.append('\\begin{scope}')
    lines.append('\\clip (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    w = x2 - x1
    h = y2 - y1
    d = 0.0
    while d < w + h + 0.14:
        lines.append('\\draw[line width=0.55pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x1 + d, y1, x1 + d - h, y1 + h))
        d += 0.13
    lines.append('\\end{scope}')


def _tikz_double_bar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title='', show_vals=True, q_positions=None, step_x=1.45, col_w=0.42, base=None, scale=1.0, wrap_center=True):
    n = len(labels)
    h_plot = 3.0
    if base is None:
        max_y = max(ticks)
        sy = h_plot / float(max_y)
        y_func = lambda val: float(val) * sy
    else:
        step = ticks[1] - ticks[0]
        n_steps = len(ticks) - 1
        dy = h_plot / float(n_steps + 1)
        y_func = lambda val: dy + (float(val) - float(base)) / float(step) * dy
    x_end = 0.95 + (n - 1) * step_x + 1.05
    lines = []
    if wrap_center:
        lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale)
    if base is not None:
        lines.append('\\draw[line width=0.8pt] (-0.06,0)--(0.06,0);')
        lines.append('\\node[left] at (-0.08,0) {$0$};')
    for t in ticks:
        yt = y_func(t)
        if float(t) > 0 or base is not None:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lbl_t = _fmt_dec(Decimal(str(t))) if isinstance(t, (float, Decimal)) else str(t)
        lines.append('\\node[left] at (-0.08,%.2f) {$%s$};' % (yt, lbl_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.40, y_title))
    leg_step = (2.35 / scale) if len(leg1) >= 6 else (1.85 / scale)
    lx1 = max(1.05, x_end - (leg_step + 1.85))
    ly = h_plot + 0.45
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + leg_step
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    qset = set(q_positions) if q_positions else set()
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        xc = 0.95 + i * step_x
        ha = y_func(a)
        hb = y_func(b)
        if float(a) > 0 or base is not None:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w, xc, ha))
        if float(b) > 0 or base is not None:
            _hatch_rect(lines, xc, 0.0, xc + col_w, hb)
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            ta = '?' if (1, i) in qset else (_fmt_dec(a) if isinstance(a, Decimal) else str(a))
            tb = '?' if (2, i) in qset else (_fmt_dec(b) if isinstance(b, Decimal) else str(b))
            ya = (ha + 0.04) if (float(a) > 0 or base is not None) else 0.04
            yb = (hb + 0.04) if (float(b) > 0 or base is not None) else 0.04
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc - col_w / 2.0, ya, ta))
            lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%s$};' % (xc + col_w / 2.0, yb, tb))
    lines.append('\\end{tikzpicture}')
    if wrap_center:
        lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang20_p4_b4_c9_ds6(self):
    jobs = ['Bác sĩ', 'Giáo viên', 'Lập trình', 'Đầu bếp', 'Họa sĩ']
    while True:
        boys = [random.randint(2, 6), random.randint(2, 5), random.randint(6, 10), random.randint(2, 6), random.randint(2, 6)]
        girls = [random.randint(3, 7), random.randint(5, 9), random.randint(2, 5), random.randint(4, 8), random.randint(4, 8)]
        tots = [boys[i] + girls[i] for i in range(5)]
        if len(set(tots)) == 5 and boys.count(max(boys)) == 1 and girls.count(max(girls)) == 1 and max(boys + girls) <= 10:
            break
    rows = [(jobs[i], boys[i], girls[i]) for i in range(5)]
    pic_t = _tikz_double_tally(rows, w_lbl=2.1, h1='Nam', h2='Nữ', h0='Nghề nghiệp')
    ticks = [0, 2, 4, 6, 8, 10]
    pic_b = _tikz_double_bar(jobs, boys, girls, ticks, leg1='Nam', leg2='Nữ', x_title='Nghề', y_title='Số học sinh', show_vals=True, step_x=1.82, col_w=0.40, scale=0.90)
    mx_tot_i = tots.index(max(tots))
    mx_b_i = boys.index(max(boys))
    mx_g_i = girls.index(max(girls))
    grand = sum(tots)
    pct_top = (Decimal(tots[mx_tot_i] * 100) / Decimal(grand)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    op_p = '=' if (tots[mx_tot_i] * 1000) % grand == 0 else '\\approx'
    noidungcauhoi = (
        'Bảng kiểm đếm dưới đây ghi lại kết quả khảo sát ước mơ nghề nghiệp của học sinh nam và nữ trong một lớp (mỗi nét gạch ứng với $1$ học sinh):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê và vẽ biểu đồ cột kép biểu diễn số lượng học sinh nam, nữ yêu thích từng nghề.\n'
        '\\item Cho biết nghề nghiệp nào được cả lớp chọn nhiều nhất (chiếm bao nhiêu phần trăm tổng số học sinh được hỏi, làm tròn đến hàng phần mười), nghề nào được nhiều bạn nam chọn nhất và nghề nào được nhiều bạn nữ chọn nhất.\n'
        '\\end{enumEX}'
    ) % pic_t
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê ước mơ nghề nghiệp:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Nghề nghiệp & Bác sĩ & Giáo viên & Lập trình & Đầu bếp & Họa sĩ \\\\\n'
        '\\hline\n'
        'Nam & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Nữ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Tổng & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biểu đồ cột kép biểu diễn bảng trên:\\\\\n%s\n'
        '\\item Tổng số học sinh tham gia khảo sát là $%d$ bạn. Nghề được cả lớp chọn nhiều nhất là %s ($%d$ bạn, chiếm $\\dfrac{%d}{%d} \\cdot 100\\%% %s %s\\%%$).\\\\\n'
        'Nghề được nhiều bạn nam chọn nhất là %s ($%d$ bạn); nghề được nhiều bạn nữ chọn nhất là %s ($%d$ bạn).\n'
        '\\end{enumEX}'
    ) % (
        boys[0], boys[1], boys[2], boys[3], boys[4],
        girls[0], girls[1], girls[2], girls[3], girls[4],
        tots[0], tots[1], tots[2], tots[3], tots[4],
        pic_b, grand, jobs[mx_tot_i], tots[mx_tot_i], tots[mx_tot_i], grand, op_p, _fmt_dec(pct_top),
        jobs[mx_b_i], boys[mx_b_i], jobs[mx_g_i], girls[mx_g_i]
    )
    return _p4_wrap(noidungcauhoi, loigiai)
