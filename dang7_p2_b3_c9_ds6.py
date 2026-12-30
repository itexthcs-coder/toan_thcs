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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')



def _tikz_bar(labels, values, ticks, x_title='', y_title='', show_vals=True, q_idx=None, step_x=1.08, col_w=0.52):
    n = len(labels)
    max_y = max(ticks)
    h_plot = 3.0
    sy = h_plot / float(max_y)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = t * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.75 + i * step_x
        hv = v * sy
        if v > 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        if show_vals:
            lbl_top = '?' if i == q_idx else str(v)
            y_pos = hv + 0.04 if v > 0 else 0.04
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%s$};' % (xc, y_pos, lbl_top))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang7_p2_b3_c9_ds6(self):
    # 6 cot trong [10..49], trong do co cap cot gap doi nhau (vi du 14 va 28 hoac 18 va 36)
    v_a = random.choice([12, 14, 16, 18, 20])
    v_2a = 2 * v_a
    others = random.sample([v for v in range(11, 49) if v not in (v_a, v_2a)], 4)
    vals = [v_a, others[0], others[1], v_2a, others[2], others[3]]
    lbls = ['$X_1$', '$X_2$', '$X_3$', '$X_4$', '$X_5$', '$X_6$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Nhóm', y_title='Giá trị', show_vals=True, step_x=0.92, col_w=0.45)
    in_20_39 = [v for v in vals if 20 <= v <= 39]
    in_10_19 = [v for v in vals if 10 <= v <= 19]
    mx = max(vals)
    mx_lbl = lbls[vals.index(mx)]
    noidungcauhoi = 'Cho biểu đồ cột biểu diễn số liệu của $6$ nhóm đối tượng $X_1$ đến $X_6$:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Giá trị của nhóm $X_4$ gấp đúng $2$ lần giá trị của nhóm $X_1$',
         'Đúng. Nhóm $X_4$ có giá trị $%d$, gấp $2$ lần nhóm $X_1$ ($%d$).' % (v_2a, v_a)),
        ('Giá trị của nhóm $X_4$ gấp $3$ lần giá trị của nhóm $X_1$',
         'Sai. Tỉ số $%d : %d = 2$ (gấp $2$ lần).' % (v_2a, v_a)),
    )
    p2 = (
        ('\\True Có đúng $%d$ nhóm có giá trị từ $20$ đến $39$' % len(in_20_39),
         'Đúng. Các nhóm có giá trị thuộc đoạn $[20; 39]$ gồm $%d$ giá trị: $%s$.' % (len(in_20_39), ', '.join(str(x) for x in in_20_39))),
        ('Có đúng $%d$ nhóm có giá trị từ $20$ đến $39$' % (len(in_20_39) + 1),
         'Sai. Chỉ có $%d$ nhóm đạt giá trị từ $20$ đến $39$.' % len(in_20_39)),
    )
    p3 = (
        ('\\True Có đúng $%d$ nhóm có giá trị từ $10$ đến $19$' % len(in_10_19),
         'Đúng. Các giá trị từ $10$ đến $19$ gồm: $%s$ (%d nhóm).' % (', '.join(str(x) for x in in_10_19), len(in_10_19))),
        ('Không có nhóm nào có giá trị nhỏ hơn $20$',
         'Sai. Có $%d$ nhóm có giá trị từ $10$ đến $19$ (nhỏ hơn $20$).' % len(in_10_19)),
    )
    p4 = (
        ('\\True Nhóm %s có giá trị cao nhất bằng $%d$' % (mx_lbl, mx),
         'Đúng. Cột %s cao nhất trên biểu đồ với giá trị $%d$.' % (mx_lbl, mx)),
        ('Nhóm $X_1$ có giá trị cao nhất trong cả $6$ nhóm',
         'Sai. Nhóm $X_4$ ($%d$) lớn gấp đôi $X_1$ ($%d$), và lớn nhất là %s ($%d$).' % (v_2a, v_a, mx_lbl, mx)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
