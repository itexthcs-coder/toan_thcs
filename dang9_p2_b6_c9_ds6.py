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
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.65, lbl_ratio=0.70):
    n = len(sectors)
    step = 360.0 / float(n)
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    for i, lbl in enumerate(sectors):
        ang = 90.0 - i * step
        ang_mid = 90.0 - (i + 0.5) * step
        rad_a = math.radians(ang)
        rad_m = math.radians(ang_mid)
        x1, y1 = 0.15 * math.cos(rad_a), 0.15 * math.sin(rad_a)
        x2, y2 = r_outer * math.cos(rad_a), r_outer * math.sin(rad_a)
        lines.append('\\draw[line width=0.8pt] (%.3f,%.3f)--(%.3f,%.3f);' % (x1, y1, x2, y2))
        xt, yt = lbl_ratio * r_outer * math.cos(rad_m), lbl_ratio * r_outer * math.sin(rad_m)
        lines.append('\\node at (%.3f,%.3f) {\\scriptsize %s};' % (xt, yt, lbl))
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,0) circle (0.15);')
    if arrow_idx is not None:
        ang_arr = 90.0 - (arrow_idx + 0.5) * step
        rad_arr = math.radians(ang_arr)
        ax1, ay1 = (r_outer + 0.48) * math.cos(rad_arr), (r_outer + 0.48) * math.sin(rad_arr)
        ax2, ay2 = (r_outer + 0.04) * math.cos(rad_arr), (r_outer + 0.04) * math.sin(rad_arr)
        lines.append('\\draw[->, line width=1.5pt] (%.3f,%.3f)--(%.3f,%.3f);' % (ax1, ay1, ax2, ay2))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang9_p2_b6_c9_ds6(self):
    while True:
        vals = sorted(random.sample(range(1, 10), 5))
        secs = vals + [random.choice(vals) for _ in range(5)]
        random.shuffle(secs)
        n = random.choice([40, 50, 80, 100])
        c = [random.randint(5, n // 3) for _ in range(4)]
        c5 = n - sum(c)
        cnts = c + [c5]
        if c5 >= 5:
            k_odd = sum(cnts[i] for i in range(5) if vals[i] % 2 == 1)
            k_div3 = sum(cnts[i] for i in range(5) if vals[i] % 3 == 0)
            if 5 <= k_odd <= n - 5 and 3 <= k_div3 <= n - 5:
                break
    pic = _tikz_spinner(['$%d$' % v for v in secs], arrow_idx=None, r_outer=1.62, lbl_ratio=0.72)
    hdr = ' & '.join('$%d$' % v for v in vals)
    row = ' & '.join('$%d$' % x for x in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\nGiá trị & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr, row)
    f_odd = Fraction(k_odd, n)
    f_div3 = Fraction(k_div3, n)
    f_not0 = Fraction(n - cnts[0], n)
    s_odd = '\\dfrac{%d}{%d}' % (f_odd.numerator, f_odd.denominator)
    s_div3 = '\\dfrac{%d}{%d}' % (f_div3.numerator, f_div3.denominator)
    s_not0 = '\\dfrac{%d}{%d}' % (f_not0.numerator, f_not0.denominator)
    noidungcauhoi = 'Quay tấm bìa chia $10$ hình quạt bằng nhau ghi $5$ giá trị phân biệt $%s$ như hình vẽ qua $%d$ lần và ghi bảng kết quả:\\\\\n%s\n%s\nXét tính đúng sai của các khẳng định sau:' % ('; '.join(str(x) for x in vals), n, pic, tbl)
    pairs = [
        [
            ('\\True Thí nghiệm quay tấm bìa trên có đúng $5$ kết quả có thể phân biệt',
             'Đúng. Tuy có $10$ hình quạt nhưng chỉ ghi $5$ giá trị phân biệt là $%s$.' % '; '.join(str(x) for x in vals)),
            ('Thí nghiệm quay tấm bìa trên có tất cả $10$ kết quả có thể phân biệt',
             'Sai. Một số giá trị được lặp lại trên các ô nên chỉ có $5$ giá trị phân biệt.'),
        ],
        [
            ('\\True Xác suất thực nghiệm mũi tên chỉ vào ô ghi số lẻ là $%s$' % s_odd,
             'Đúng. Cộng số lần của các giá trị lẻ được $%d$, tỉ số là $\\dfrac{%d}{%d} = %s$.' % (k_odd, k_odd, n, s_odd)),
            ('Xác suất thực nghiệm mũi tên chỉ vào ô ghi số lẻ là $\\dfrac{%d}{%d}$' % (n - k_odd, n),
             'Sai. Đó là xác suất chỉ vào ô ghi số chẵn; số lẻ có xác suất $%s$.' % s_odd),
        ],
        [
            ('\\True Xác suất thực nghiệm mũi tên chỉ vào ô ghi số chia hết cho $3$ là $%s$' % s_div3,
             'Đúng. Số lần các giá trị chia hết cho $3$ là $%d$, nên xác suất là $\\dfrac{%d}{%d} = %s$.' % (k_div3, k_div3, n, s_div3)),
            ('Xác suất thực nghiệm mũi tên chỉ vào ô ghi số chia hết cho $3$ luôn bằng $\\dfrac{1}{3}$',
             'Sai. Theo bảng thực nghiệm, tỉ số là $%s$.' % s_div3),
        ],
        [
            ('\\True Xác suất thực nghiệm mũi tên không chỉ vào ô ghi số $%d$ là $%s$' % (vals[0], s_not0),
             'Đúng. Số lần không vào số $%d$ là $%d - %d = %d$, xác suất là $\\dfrac{%d}{%d} = %s$.' % (vals[0], n, cnts[0], n - cnts[0], n - cnts[0], n, s_not0)),
            ('Xác suất thực nghiệm mũi tên không chỉ vào ô ghi số $%d$ là $\\dfrac{%d}{%d}$' % (vals[0], cnts[0], n),
             'Sai. Phải lấy phần bù $1 - \\dfrac{%d}{%d} = %s$.' % (cnts[0], n, s_not0)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
