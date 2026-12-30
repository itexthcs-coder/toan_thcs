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
def _tikz_spinner(sectors, arrow_idx=None, r_outer=1.60, lbl_ratio=0.67):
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

def bt_dang19_p1_b6_c9_ds6(self):
    while True:
        secs = ['A', 'A', 'B', 'B', 'B', 'C', 'C', 'C']
        random.shuffle(secs)
        n = random.choice([40, 50, 80, 100])
        ca = random.randint(6, n // 3)
        cb = random.randint(8, n // 2)
        cc = n - ca - cb
        if cc >= 8:
            k_ab = ca + cb
            fr = Fraction(k_ab, n)
            fr_c = Fraction(cc, n)
            if fr != fr_c:
                break
    pic = _tikz_spinner(['$%s$' % s for s in secs], arrow_idx=None, r_outer=1.58, lbl_ratio=0.68)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\nKí hiệu & $A$ & $B$ & $C$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (ca, cb, cc)
    da = '$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator)
    fr_a = Fraction(ca, n)
    fr_b = Fraction(cb, n)
    cands = [
        '$\\dfrac{%d}{%d}$' % (fr_c.numerator, fr_c.denominator),
        '$\\dfrac{%d}{%d}$' % (fr_a.numerator, fr_a.denominator),
        '$\\dfrac{%d}{%d}$' % (fr_b.numerator, fr_b.denominator),
    ]
    uniq = []
    for c in cands:
        if c != da and c not in uniq:
            uniq.append(c)
    while len(uniq) < 3:
        uniq.append('$\\dfrac{%d}{%d}$' % (fr.numerator, fr.denominator + 1))
    ds = uniq[:3]
    noidungcauhoi = 'Quay tấm bìa chia $8$ hình quạt bằng nhau ghi các kí hiệu $A, B, C$ như hình vẽ qua $%d$ lần và thu được bảng kết quả:\\\\\n%s\n%s\nXác suất thực nghiệm (dạng phân số tối giản) của sự kiện “Mũi tên chỉ vào ô $A$ hoặc $B$” là:' % (n, pic, tbl)
    loigiai = 'Số lần mũi tên chỉ vào ô $A$ hoặc $B$ là: $%d + %d = %d$ (lần).\\\\\nXác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = \\dfrac{%d}{%d}$.' % (ca, cb, k_ab, k_ab, n, fr.numerator, fr.denominator)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
