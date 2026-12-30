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



def _tikz_picto(rows, icon='circle', note='', w_lbl=2.1):
    n_rows = len(rows)
    max_icons = max(fc + (1 if hf else 0) for _, fc, hf in rows)
    w_tot = w_lbl + max(3, max_icons) * 0.54 + 0.35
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
            xc = w_lbl + 0.42 + j * 0.52
            if icon == 'circle':
                lines.append('\\fill[black] (%.2f,%.2f) circle (0.14);' % (xc, yc))
            elif icon == 'square':
                lines.append('\\fill[black] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - 0.13, yc - 0.13, xc + 0.13, yc + 0.13))
            else:
                lines.append('\\fill[black] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;' % (xc, yc + 0.14, xc - 0.14, yc - 0.12, xc + 0.14, yc - 0.12))
        if hf:
            xc = w_lbl + 0.42 + fc * 0.52
            lines.append('\\fill[black] (%.2f,%.2f) ++(90:0.14) arc (90:270:0.14) -- cycle;' % (xc, yc))
            lines.append('\\draw[line width=1pt] (%.2f,%.2f) circle (0.14);' % (xc, yc))
    if note:
        lines.append('\\node[below] at (%.2f,-0.12) {%s};' % (w_tot / 2.0, note))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang3_p4_b2_c9_ds6(self):
    b1 = random.choice([10, 20])
    b2 = b1 + 10
    b3 = b2 + 10
    # Tao 16 so chia het cho 2 moi nhom de ve moi bieu tuong ung voi 2 so
    g1 = random.sample(range(b1, b2), random.choice([4, 6]))
    g2 = random.sample(range(b2, b3), random.choice([4, 6]))
    rem_cnt = 16 - len(g1) - len(g2)
    g3 = random.sample(range(b3, b3 + 10), rem_cnt)
    raw = g1 + g2 + g3
    random.shuffle(raw)
    n1, n2, n3 = len(g1), len(g2), len(g3)
    rows = [('Nhóm $I$', n1 // 2, False), ('Nhóm $II$', n2 // 2, False), ('Nhóm $III$', n3 // 2, False)]
    pic = _tikz_picto(rows, icon='square', note='(Mỗi $\\blacksquare$ ứng với $2$ số)', w_lbl=2.1)
    mx = max(n1, n2, n3)
    pct_mx = _fmt_dec((Decimal(mx * 100) / Decimal(16)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = (
        'Cho dãy gồm $16$ số tự nhiên:\\\\\n%s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân loại các số trên vào bảng thống kê gồm ba nhóm: Nhóm $I$ (từ $%d$ đến dưới $%d$), Nhóm $II$ (từ $%d$ đến dưới $%d$), Nhóm $III$ (từ $%d$ trở lên).\n'
        '\\item Dùng mỗi biểu tượng $\\blacksquare$ ứng với $2$ số, hãy vẽ biểu đồ tranh biểu diễn bảng vừa lập và tính tỉ lệ phần trăm của nhóm có nhiều số nhất so với cả $16$ số.\n'
        '\\end{enumEX}'
    ) % (raw_txt, b1, b2, b2, b3, b3)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê phân nhóm:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & Nhóm $I$ ($[%d;%d)$) & Nhóm $II$ ($[%d;%d)$) & Nhóm $III$ ($\\ge %d$) \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Biểu đồ tranh (với $%d : 2 = %d$, $%d : 2 = %d$, $%d : 2 = %d$ biểu tượng):\\\\\n%s\n'
        'Nhóm nhiều số nhất có $%d$ số, chiếm $\\dfrac{%d}{16} \\cdot 100\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (b1, b2, b2, b3, b3, n1, n2, n3, n1, n1 // 2, n2, n2 // 2, n3, n3 // 2, pic, mx, mx, pct_mx)
    return _p4_wrap(noidungcauhoi, loigiai)
