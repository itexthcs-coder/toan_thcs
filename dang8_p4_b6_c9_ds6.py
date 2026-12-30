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
def _tikz_spinner(sectors, r_outer=1.65, lbl_ratio=0.70):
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
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang8_p4_b6_c9_ds6(self):
    while True:
        others = sorted(random.sample([1, 3, 4, 5, 6, 7, 8, 9], 4))
        vals = sorted([2] + others)
        secs = vals + [random.choice(vals) for _ in range(5)]
        random.shuffle(secs)
        n = random.choice([50, 80, 100])
        c = [random.randint(6, n // 3) for _ in range(4)]
        c5 = n - sum(c)
        cnts = c + [c5]
        if c5 >= 6:
            k_pr = sum(cnts[i] for i in range(5) if vals[i] in (2, 3, 5, 7))
            k_ev = sum(cnts[i] for i in range(5) if vals[i] % 2 == 0)
            k2 = cnts[vals.index(2)]
            if k_pr >= 8 and k_ev >= 8 and k_pr + k_ev > n:
                # ensure sum > n or != n cleanly
                break
            if k_pr >= 8 and k_ev >= 8 and (k_pr + k_ev != n):
                break
    pic = _tikz_spinner(['$%d$' % v for v in secs], r_outer=1.62, lbl_ratio=0.72)
    hdr = ' & '.join('$%d$' % v for v in vals)
    row = ' & '.join('$%d$' % x for x in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\nGiá trị & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr, row)
    pct_list = '; '.join('$%d$: $%s\\%%$' % (v, _fmt_dec(Decimal(c * 100) / Decimal(n))) for v, c in zip(vals, cnts))
    fpr, fev = Fraction(k_pr, n), Fraction(k_ev, n)
    fsum = fpr + fev
    s_fpr = '\\dfrac{%d}{%d}' % (fpr.numerator, fpr.denominator)
    s_fev = '\\dfrac{%d}{%d}' % (fev.numerator, fev.denominator)
    s_fsum = '\\dfrac{%d}{%d}' % (fsum.numerator, fsum.denominator)
    cmp_txt = 'lớn hơn $1$' if fsum > 1 else 'nhỏ hơn $1$'
    why_txt = 'số $2$ vừa là số nguyên tố vừa là số chẵn nên các lượt dừng ở ô $2$ được cộng hai lần (và tổng vượt $1$)' if fsum > 1 else 'có các số lẻ không phải nguyên tố (hoặc số $1$) không thuộc cả hai sự kiện'
    noidungcauhoi = (
        'Quay tấm bìa chia $10$ hình quạt bằng nhau ghi các giá trị $%s$ (như hình vẽ) qua $%d$ lần và ghi bảng thống kê:\\\\\n%s\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập các kết quả có thể phân biệt và tính xác suất thực nghiệm (theo phần trăm) của từng giá trị đó.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện $E_1$: “Mũi tên chỉ vào ô ghi số nguyên tố” và sự kiện $E_2$: “Mũi tên chỉ vào ô ghi số chẵn”.\n'
        '\\item Tổng hai xác suất thực nghiệm ở câu b lớn hơn, nhỏ hơn hay bằng $1$? Giải thích nguyên nhân.\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(x) for x in vals), n, pic, tbl)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tập các giá trị có thể phân biệt là $\\{%s\\}$ ($5$ kết quả). Xác suất thực nghiệm lần lượt là: %s.\n'
        '\\item - Các số nguyên tố trên đĩa cho $%d$ lần, nên xác suất thực nghiệm của $E_1$ là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        '- Các số chẵn trên đĩa cho $%d$ lần, nên xác suất thực nghiệm của $E_2$ là $\\dfrac{%d}{%d} = %s$.\n'
        '\\item Tổng hai xác suất ở câu b là $%s + %s = %s$, nên %s. Nguyên nhân là vì %s.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(str(x) for x in vals), pct_list,
        k_pr, k_pr, n, s_fpr,
        k_ev, k_ev, n, s_fev,
        s_fpr, s_fev, s_fsum, cmp_txt, why_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
