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



def _tikz_picto(rows, icon='circle', note='', w_lbl=2.1):
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_tot = w_lbl + max(3, max_icons) * 0.56 + 0.35
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        y_line = r * h_row
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (y_line, w_tot, y_line))
    for i, (lbl, fc, hf) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for j in range(fc):
            xc = w_lbl + 0.42 + j * 0.54
            if icon == 'circle':
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.54
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.14) arc (90:270:0.14) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.14);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang15_p2_b2_c9_ds6(self):
    k1 = random.choice([2, 3])
    k2 = random.choice([5, 6])
    c1 = [random.randint(3, 5), random.randint(2, 5), random.randint(3, 6)]
    c2 = [random.randint(1, 3), random.randint(2, 4), random.randint(1, 3)]
    # dam bao ro rang gia tri giua 2 bieu do
    lbls = ['$X$', '$Y$', '$Z$']
    pic1 = _tikz_picto([(lbls[i], c1[i], False) for i in range(3)], icon='circle', note='(Biểu đồ $I$: Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k1, w_lbl=1.4)
    pic2 = _tikz_picto([(lbls[i], c2[i], False) for i in range(3)], icon='square', note='(Biểu đồ $II$: Mỗi $\\blacksquare$ ứng với $%d$ đơn vị)' % k2, w_lbl=1.4)
    v1 = [x * k1 for x in c1]
    v2 = [x * k2 for x in c2]
    tot1, tot2 = sum(v1), sum(v2)
    while tot1 == tot2 or v1[0] == v2[0]:
        c2 = [random.randint(1, 3), random.randint(2, 4), random.randint(2, 4)]
        pic2 = _tikz_picto([(lbls[i], c2[i], False) for i in range(3)], icon='square', note='(Biểu đồ $II$: Mỗi $\\blacksquare$ ứng với $%d$ đơn vị)' % k2, w_lbl=1.4)
        v2 = [x * k2 for x in c2]
        tot2 = sum(v2)
    noidungcauhoi = 'Cho hai biểu đồ tranh của Tập hợp $I$ và Tập hợp $II$ (lưu ý quy ước mỗi biểu tượng ở hai biểu đồ khác nhau):\\\\\n%s\n%s\nXét tính đúng sai của các khẳng định sau:' % (pic1, pic2)
    if v1[0] > v2[0]:
        p1 = (
            ('\\True Nhóm $X$ ở Biểu đồ $I$ có giá trị lớn hơn nhóm $X$ ở Biểu đồ $II$ ($%d > %d$)' % (v1[0], v2[0]),
             'Đúng. Ở Biểu đồ $I$, $X = %d \\cdot %d = %d$; ở Biểu đồ $II$, $X = %d \\cdot %d = %d$.' % (c1[0], k1, v1[0], c2[0], k2, v2[0])),
            ('Nhóm $X$ ở Biểu đồ $I$ có giá trị nhỏ hơn nhóm $X$ ở Biểu đồ $II$',
             'Sai. Giá trị tương ứng là $%d$ (Biểu đồ $I$) và $%d$ (Biểu đồ $II$), nên $%d > %d$.' % (v1[0], v2[0], v1[0], v2[0])),
        )
    else:
        p1 = (
            ('\\True Nhóm $X$ ở Biểu đồ $II$ có giá trị lớn hơn nhóm $X$ ở Biểu đồ $I$ ($%d > %d$)' % (v2[0], v1[0]),
             'Đúng. Ở Biểu đồ $II$, $X = %d \\cdot %d = %d$; ở Biểu đồ $I$, $X = %d \\cdot %d = %d$.' % (c2[0], k2, v2[0], c1[0], k1, v1[0])),
            ('Nhóm $X$ ở Biểu đồ $I$ có giá trị lớn hơn nhóm $X$ ở Biểu đồ $II$' if c1[0] > c2[0] else 'Hai nhóm $X$ ở hai biểu đồ có giá trị bằng nhau',
             'Sai. Không thể chỉ đếm số hình vì quy ước khác nhau: $%d < %d$.' % (v1[0], v2[0])),
        )
    p2 = (
        ('\\True Tổng giá trị của Biểu đồ $I$ là $%d$ và của Biểu đồ $II$ là $%d$' % (tot1, tot2),
         'Đúng. Tổng ở Biểu đồ $I$ bằng $(%d + %d + %d) \\cdot %d = %d$; ở Biểu đồ $II$ bằng $(%d + %d + %d) \\cdot %d = %d$.' % (c1[0], c1[1], c1[2], k1, tot1, c2[0], c2[1], c2[2], k2, tot2)),
        ('Tổng giá trị của hai biểu đồ tranh bằng nhau',
         'Sai. Tổng của Biểu đồ $I$ là $%d$, còn của Biểu đồ $II$ là $%d$.' % (tot1, tot2)),
    )
    p3 = (
        ('\\True Giá trị của nhóm $Y$ ở cả hai biểu đồ cộng lại bằng $%d$' % (v1[1] + v2[1]),
         'Đúng. Tổng của $Y$ ở hai biểu đồ là $%d + %d = %d$.' % (v1[1], v2[1], v1[1] + v2[1])),
        ('Giá trị của nhóm $Y$ ở cả hai biểu đồ cộng lại bằng $%d$' % (c1[1] + c2[1]),
         'Sai. Phải nhân với giá trị quy đổi mỗi biểu tượng trước khi cộng: $%d + %d = %d$.' % (v1[1], v2[1], v1[1] + v2[1])),
    )
    diff_tot = abs(tot1 - tot2)
    p4 = (
        ('\\True Tổng giá trị của hai biểu đồ chênh lệch nhau $%d$ đơn vị' % diff_tot,
         'Đúng. Chênh lệch là $|%d - %d| = %d$.' % (tot1, tot2, diff_tot)),
        ('Để so sánh nhóm $Z$ giữa hai biểu đồ, ta chỉ cần đếm xem biểu đồ nào vẽ nhiều hình hơn là đủ',
         'Sai. Do hai biểu đồ có quy ước mỗi biểu tượng khác nhau ($%d$ và $%d$) nên phải quy đổi ra giá trị số rồi mới so sánh được.' % (k1, k2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
