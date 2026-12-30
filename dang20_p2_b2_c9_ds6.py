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


def bt_dang20_p2_b2_c9_ds6(self):
    k = random.choice([3, 4, 5])
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu']
    counts = [random.randint(2, 6) for _ in range(5)]
    while len(set(counts)) < 4:
        counts = [random.randint(2, 7) for _ in range(5)]
    rows = [(days[i], counts[i], False) for i in range(5)]
    pic = _tikz_picto(rows, icon='square', note='(Mỗi $\\blacksquare$ ứng với $%d$ lượt ô tô)' % k, w_lbl=2.0)
    vals = [c * k for c in counts]
    tot = sum(vals)
    mx = max(vals)
    mn = min(vals)
    mx_day = days[vals.index(mx)]
    mn_day = days[vals.index(mn)]
    noidungcauhoi = 'Biểu đồ tranh dưới đây cho biết số lượt ô tô vào gửi tại một bãi đỗ xe trong năm ngày làm việc (từ Thứ Hai đến Thứ Sáu):\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    p1 = (
        ('\\True Ngày %s có nhiều lượt ô tô vào gửi nhất với $%d$ lượt' % (mx_day, mx),
         'Đúng. Số lượt ô tô từng ngày lần lượt là $%s$, cao nhất vào %s ($%d$ lượt).' % (', '.join(str(v) for v in vals), mx_day, mx)),
        ('Ngày %s có ít lượt ô tô vào gửi nhất' % mx_day,
         'Sai. Ngày %s có nhiều lượt nhất ($%d$ lượt), ít nhất là %s ($%d$ lượt).' % (mx_day, mx, mn_day, mn)),
    )
    p2 = (
        ('\\True Tổng số lượt ô tô gửi bãi trong cả năm ngày làm việc là $%d$ lượt' % tot,
         'Đúng. Tổng cả $5$ ngày là $%d + %d + %d + %d + %d = %d$ (lượt).' % (vals[0], vals[1], vals[2], vals[3], vals[4], tot)),
        ('Tổng số lượt ô tô gửi bãi trong cả năm ngày làm việc là $%d$ lượt' % (tot + k),
         'Sai. Tổng đúng là $%d$ lượt.' % tot),
    )
    avg_d = _fmt_dec((Decimal(tot) / Decimal(5)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    p3 = (
        ('\\True Trung bình mỗi ngày làm việc có $%s$ lượt ô tô vào bãi' % avg_d,
         'Đúng. Trung bình mỗi ngày có $%d : 5 = %s$ lượt ô tô.' % (tot, avg_d)),
        ('Trung bình mỗi ngày làm việc có $%d$ lượt ô tô vào bãi' % (sum(counts)),
         'Sai. Trung bình mỗi ngày là $%d : 5 = %s$ lượt.' % (tot, avg_d)),
    )
    p4 = (
        ('\\True Ngày nhiều nhất hơn ngày ít nhất đúng $%d$ lượt ô tô' % (mx - mn),
         'Đúng. Độ chênh lệch giữa %s và %s là $%d - %d = %d$ lượt.' % (mx_day, mn_day, mx, mn, mx - mn)),
        ('Ngày Thứ Hai và Thứ Sáu có tổng cộng $%d$ lượt ô tô vào gửi' % (vals[0] + vals[4] + k),
         'Sai. Tổng hai ngày Thứ Hai và Thứ Sáu là $%d + %d = %d$ lượt.' % (vals[0], vals[4], vals[0] + vals[4])),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
