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
def _tikz_wheel_3(deg_green, deg_red, deg_yellow):
    r_outer = 1.65
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) circle (%.2f);' % r_outer,
    ]
    a1 = 90.0
    a2 = a1 + deg_green
    a3 = a2 + deg_red
    for ang, lbl, span in [(a1, 'Xanh', deg_green), (a2, 'Đỏ', deg_red), (a3, 'Vàng', deg_yellow)]:
        ra = math.radians(ang)
        lines.append('\\draw[line width=0.9pt] (0,0)--(%.3f,%.3f);' % (r_outer * math.cos(ra), r_outer * math.sin(ra)))
        mid = math.radians(ang + span / 2.0)
        lines.append('\\node at (%.3f,%.3f) {%s};' % (0.58 * r_outer * math.cos(mid), 0.58 * r_outer * math.sin(mid), lbl))
    lines.append('\\filldraw[fill=black, draw=black] (0,0) circle (0.08);')
    lines.append('\\draw[->, line width=1.4pt] (0,0)--(%.3f,%.3f);' % (0.55 * math.cos(math.radians(a1 + deg_green * 0.45)), 0.55 * math.sin(math.radians(a1 + deg_green * 0.45))))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang16_p2_b6_c9_ds6(self):
    deg_g, deg_r, deg_y = random.choice([(180, 120, 60), (180, 90, 90), (150, 120, 90)])
    while True:
        n = random.choice([40, 50, 80, 100])
        cg = random.randint(int(0.30 * n), int(0.60 * n))
        cr = random.randint(int(0.15 * n), int(0.40 * n))
        cy = n - cg - cr
        if cy >= 5 and len({cg, cr, cy}) == 3:
            break
    pic = _tikz_wheel_3(deg_g, deg_r, deg_y)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\nMàu ô & Xanh & Đỏ & Vàng \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cg, cr, cy)
    fg = Fraction(cg, n)
    fy = Fraction(cy, n)
    fno_r = Fraction(n - cr, n)
    s_fg = '\\dfrac{%d}{%d}' % (fg.numerator, fg.denominator)
    s_fy = '\\dfrac{%d}{%d}' % (fy.numerator, fy.denominator)
    s_fnor = '\\dfrac{%d}{%d}' % (fno_r.numerator, fno_r.denominator)
    pct_y = _fmt_dec(Decimal(cy * 100) / Decimal(n))
    noidungcauhoi = 'Trong trò chơi “Vòng quay may mắn” với miếng bìa chia ba ô màu Xanh, Đỏ, Vàng (như hình vẽ), người chơi quay $%d$ lần và thống kê kết quả như bảng sau:\\\\\n%s\n%s\nXét tính đúng sai của các khẳng định sau:' % (n, pic, tbl)
    pairs = [
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Mũi tên chỉ vào ô màu Vàng” là $%s$ (hay $%s\\%%$)' % (s_fy, pct_y),
             'Đúng. Số lần vào ô Vàng là $%d$ trong $%d$ lần quay nên $\\dfrac{%d}{%d} = %s = %s\\%%$.' % (cy, n, cy, n, s_fy, pct_y)),
            ('Xác suất thực nghiệm của sự kiện “Mũi tên chỉ vào ô màu Vàng” là $\\dfrac{1}{3}$ vì có $3$ màu',
             'Sai. Phải tính theo kết quả thực nghiệm $\\dfrac{%d}{%d} = %s$ (hơn nữa $3$ phần trên vòng quay cũng không bằng nhau).' % (cy, n, s_fy)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Mũi tên chỉ vào ô màu Xanh” là $%s$' % s_fg,
             'Đúng. $\\dfrac{%d}{%d} = %s$.' % (cg, n, s_fg)),
            ('Xác suất thực nghiệm của sự kiện “Mũi tên chỉ vào ô màu Xanh” là $\\dfrac{%d}{%d}$' % (cr, n),
             'Sai. $\\dfrac{%d}{%d}$ là của ô màu Đỏ; ô màu Xanh là $%s$.' % (cr, n, s_fg)),
        ],
        [
            ('\\True Xác suất thực nghiệm của sự kiện “Mũi tên không chỉ vào ô màu Đỏ” là $%s$' % s_fnor,
             'Đúng. Số lần không vào ô Đỏ là $%d + %d = %d$, tỉ số là $\\dfrac{%d}{%d} = %s$.' % (cg, cy, n - cr, n - cr, n, s_fnor)),
            ('Xác suất thực nghiệm của sự kiện “Mũi tên không chỉ vào ô màu Đỏ” nhỏ hơn $\\dfrac{%d}{%d}$' % (Fraction(cr, n).numerator, Fraction(cr, n).denominator) if n - cr > cr else 'Xác suất thực nghiệm vào ô màu Đỏ lớn hơn $1$',
             'Sai. Phần bù không vào ô Đỏ có xác suất bằng $%s$.' % s_fnor),
        ],
        [
            ('\\True Trong thí nghiệm trên, khả năng mũi tên dừng ở ô Xanh cao hơn ô Vàng' if cg > cy else '\\True Xác suất thực nghiệm của ba màu có tổng bằng $1$',
             'Đúng. Theo kết quả thu được điều này hoàn toàn chính xác.'),
            ('Trong thí nghiệm trên, xác suất thực nghiệm vào ô Vàng lớn hơn ô Xanh' if cg > cy else 'Trong thí nghiệm trên, tổng ba xác suất nhỏ hơn $1$',
             'Sai. Số liệu thực nghiệm bác bỏ khẳng định này.'),
        ],
    ]
    return _build_tfn_content(noidungcauhoi, pairs)
