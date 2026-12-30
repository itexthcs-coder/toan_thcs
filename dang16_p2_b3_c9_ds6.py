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


def bt_dang16_p2_b3_c9_ds6(self):
    vals = random.sample(range(22, 40), 4)
    lbls = ['6A', '6B', '6C', '6D']
    ticks = [0, 10, 20, 30, 40]
    pic = _tikz_bar(lbls, vals, ticks, x_title='Lớp', y_title='Số phong bao', show_vals=True)
    tot = sum(vals)
    mx, mn = max(vals), min(vals)
    mx_cls, mn_cls = lbls[vals.index(mx)], lbls[vals.index(mn)]
    price = random.choice([5, 10])
    rev = tot * price
    noidungcauhoi = 'Biểu đồ cột dưới đây cho biết số phong bao lì xì các lớp khối $6$ bán được trong ngày đầu tiên để gây quỹ từ thiện (giá bán đồng giá $%d$ nghìn đồng/phong bao):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % (price, pic)
    p1 = (
        ('\\True Lớp %s bán được nhiều nhất với $%d$ phong bao và lớp %s bán được ít nhất với $%d$ phong bao' % (mx_cls, mx, mn_cls, mn),
         'Đúng. So sánh số liệu $%s$, cao nhất là lớp %s ($%d$) và thấp nhất là lớp %s ($%d$).' % (', '.join(str(x) for x in vals), mx_cls, mx, mn_cls, mn)),
        ('Lớp %s bán được ít nhất trong cả bốn lớp' % mx_cls,
         'Sai. Lớp %s bán được nhiều nhất ($%d$ phong bao).' % (mx_cls, mx)),
    )
    p2 = (
        ('\\True Tổng số phong bao lì xì cả bốn lớp bán được trong ngày đầu là $%d$ chiếc' % tot,
         'Đúng. Tổng cộng là $%d + %d + %d + %d = %d$ (phong bao).' % (vals[0], vals[1], vals[2], vals[3], tot)),
        ('Tổng số phong bao lì xì cả bốn lớp bán được trong ngày đầu là $%d$ chiếc' % (tot + 4),
         'Sai. Tổng đúng là $%d$ phong bao.' % tot),
    )
    p3 = (
        ('\\True Tổng số tiền quỹ thu được từ cả bốn lớp trong ngày đầu bằng $%d$ nghìn đồng' % rev,
         'Đúng. Tổng tiền là $%d \\cdot %d = %d$ (nghìn đồng).' % (tot, price, rev)),
        ('Tổng số tiền quỹ thu được từ cả bốn lớp trong ngày đầu bằng $%d$ nghìn đồng' % (rev + 50),
         'Sai. Tổng tiền đúng là $%d$ nghìn đồng.' % rev),
    )
    p4 = (
        ('\\True Lớp bán nhiều nhất bán hơn lớp bán ít nhất đúng $%d$ phong bao' % (mx - mn),
         'Đúng. Chênh lệch là $%d - %d = %d$ phong bao.' % (mx, mn, mx - mn)),
        ('Hai lớp 6A và 6B bán được tổng cộng $%d$ phong bao' % (vals[0] + vals[1] + 5),
         'Sai. Tổng hai lớp 6A và 6B là $%d + %d = %d$ phong bao.' % (vals[0], vals[1], vals[0] + vals[1])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
