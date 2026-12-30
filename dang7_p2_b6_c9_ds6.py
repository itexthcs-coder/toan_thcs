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
def _tikz_tally_table(headers, counts):
    n_cols = len(headers)
    cw = 2.55
    total_w = n_cols * cw
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,1.45);' % total_w,
        '\\draw[line width=0.8pt] (0,0.85)--(%.2f,0.85);' % total_w,
    ]
    for c in range(1, n_cols):
        lines.append('\\draw[line width=0.8pt] (%.2f,0)--(%.2f,1.45);' % (c * cw, c * cw))
    for idx, (hdr, cnt) in enumerate(zip(headers, counts)):
        xc = idx * cw
        lines.append('\\node at (%.2f,1.15) {%s};' % (xc + cw / 2.0, hdr))
        groups = cnt // 5
        rem = cnt % 5
        n_blocks = groups + (1 if rem > 0 else 0)
        start_x = xc + (cw - n_blocks * 0.56) / 2.0 + 0.06
        for g in range(groups):
            gx = start_x + g * 0.56
            for b in range(4):
                bx = gx + b * 0.10
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
            lines.append('\\draw[line width=0.9pt] (%.3f,0.22)--(%.3f,0.62);' % (gx - 0.05, gx + 0.35))
        if rem > 0:
            gx = start_x + groups * 0.56
            for b in range(rem):
                bx = gx + b * 0.10
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang7_p2_b6_c9_ds6(self):
    while True:
        c0 = random.randint(4, 14)
        c1 = random.randint(4, 14)
        c2 = random.randint(4, 14)
        c3 = random.randint(4, 14)
        n = c0 + c1 + c2 + c3
        if n in (25, 30, 32, 36, 40, 45, 50) and len({c0, c1, c2, c3}) >= 3:
            break
    cnts = [c0, c1, c2, c3]
    pic = _tikz_tally_table(['Loại $X$', 'Loại $Y$', 'Loại $Z$', 'Loại $T$'], cnts)
    fx = Fraction(c0, n)
    fyz = Fraction(c1 + c2, n)
    s_fx = '\\dfrac{%d}{%d}' % (fx.numerator, fx.denominator)
    s_fyz = '\\dfrac{%d}{%d}' % (fyz.numerator, fyz.denominator)
    noidungcauhoi = 'Thực hiện phép thử chọn ngẫu nhiên nhiều lần từ tập $\\{X; Y; Z; T\\}$ và ghi lại bằng bảng kiểm đếm (mỗi bó $5$ gạch ứng với $5$ lần) như hình vẽ:\\\\\n%s\nXét tính đúng sai của các khẳng định sau:' % pic
    pairs = [
        [
            ('\\True Tổng số lần thực hiện phép thử là $%d$ lần' % n,
             'Đúng. Cộng số gạch kiểm đếm: $%d + %d + %d + %d = %d$.' % (c0, c1, c2, c3, n)),
            ('Tổng số lần thực hiện phép thử là $%d$ lần' % (n - 5),
             'Sai. Tổng đúng là $%d + %d + %d + %d = %d$.' % (c0, c1, c2, c3, n)),
        ],
        [
            ('\\True Kết quả $T$ xuất hiện đúng $%d$ lần' % c3,
             'Đúng. Đếm trực tiếp ở cột Loại $T$ được $%d$ gạch.' % c3),
            ('Kết quả $T$ xuất hiện đúng $%d$ lần' % (c3 + 1),
             'Sai. Đếm ở cột Loại $T$ chỉ có $%d$ gạch.' % c3),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện thu được $X$ là $%s$' % s_fx,
             'Đúng. Loại $X$ có $%d$ lần trên tổng $%d$ lần nên xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (c0, n, c0, n, s_fx)),
            ('Xác suất thực nghiệm của sự kiện thu được $X$ là $\\dfrac{%d}{%d}$' % (c0, n - c0),
             'Sai. Mẫu số phải là tổng số lần $%d$, xác suất đúng là $%s$.' % (n, s_fx)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Thu được $Y$ hoặc $Z$” là $%s$' % s_fyz,
             'Đúng. Số lần ra $Y$ hoặc $Z$ là $%d + %d = %d$, xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (c1, c2, c1 + c2, c1 + c2, n, s_fyz)),
            ('Xác suất thực nghiệm của sự kiện “Thu được $Y$ hoặc $Z$” là $\\dfrac{%d}{%d}$' % (abs(c1 - c2) if c1 != c2 else c1, n),
             'Sai. Phải lấy tổng số lần $Y$ và $Z$: $%d + %d = %d$, được $%s$.' % (c1, c2, c1 + c2, s_fyz)),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
