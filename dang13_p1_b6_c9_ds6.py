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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Need 3 distinct distractors, got ' + str(unique_ds)
    opts = ['\\True ' + str(da), str(unique_ds[0]), str(unique_ds[1]), str(unique_ds[2])]
    random.shuffle(opts)
    dapan = '\\choice \n{' + opts[0] + '}\n{' + opts[1] + '}\n{' + opts[2] + '}\n{' + opts[3] + '}\n'
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_tally_table(headers, counts):
    n_cols = len(headers)
    cw = 2.9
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
        start_x = xc + (cw - n_blocks * 0.62) / 2.0 + 0.08
        for g in range(groups):
            gx = start_x + g * 0.62
            for b in range(4):
                bx = gx + b * 0.11
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
            lines.append('\\draw[line width=0.9pt] (%.3f,0.22)--(%.3f,0.62);' % (gx - 0.06, gx + 0.39))
        if rem > 0:
            gx = start_x + groups * 0.62
            for b in range(rem):
                bx = gx + b * 0.11
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang13_p1_b6_c9_ds6(self):
    syms = ['A', 'B', 'C']
    while True:
        c0 = random.randint(5, 16)
        c1 = random.randint(5, 16)
        c2 = random.randint(5, 16)
        n = c0 + c1 + c2
        if n in (20, 24, 25, 30, 32, 36, 40) and len({c0, c1, c2}) == 3:
            break
    cnts = [c0, c1, c2]
    idx = random.randint(0, 2)
    k = cnts[idx]
    fr = Fraction(k, n)
    da = '$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator)
    cands = []
    for j in range(3):
        if j != idx:
            fj = Fraction(cnts[j], n)
            s_fj = '$\\dfrac{%d}{%d}$' % (fj.numerator, fj.denominator)
            if s_fj != da and s_fj not in cands:
                cands.append(s_fj)
    f_not = Fraction(n - k, n)
    s_not = '$\\dfrac{%d}{%d}$' % (f_not.numerator, f_not.denominator)
    if s_not != da and s_not not in cands:
        cands.append(s_not)
    while len(cands) < 3:
        cands.append('$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator + 1))
    ds = cands[:3]
    pic = _tikz_tally_table(['Loại $A$', 'Loại $B$', 'Loại $C$'], cnts)
    noidungcauhoi = 'Thực hiện phép thử chọn ngẫu nhiên một phần tử từ tập $\\{A; B; C\\}$ nhiều lần và ghi lại kết quả bằng vạch kiểm đếm (mỗi bó $5$ gạch ứng với $5$ lần) như hình vẽ:\\\\\n%s\nXác suất thực nghiệm (dạng phân số tối giản) của sự kiện “Thu được kết quả $%s$” là:' % (pic, syms[idx])
    loigiai = 'Đếm các vạch kiểm đếm:\\\\\n- Loại $A$: $%d$ lần; loại $B$: $%d$ lần; loại $C$: $%d$ lần.\\\\\nTổng số lần thực hiện phép thử là $%d + %d + %d = %d$.\\\\\nXác suất thực nghiệm của sự kiện thu được kết quả $%s$ là $\\dfrac{%d}{%d} = \\dfrac{%d}{%d}$.' % (c0, c1, c2, c0, c1, c2, n, syms[idx], k, n, fr.numerator, fr.denominator)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
