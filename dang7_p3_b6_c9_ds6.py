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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_spinner(sectors, r_outer=1.70, lbl_ratio=0.72):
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

def bt_dang7_p3_b6_c9_ds6(self):
    # group counts by values 1..12 using a clean 12-column table or 2-row table
    vals = list(range(1, 13))
    secs = list(vals)
    random.shuffle(secs)
    while True:
        n = random.choice([50, 80, 100])
        cnts = [random.randint(2, n // 8) for _ in range(11)]
        c12 = n - sum(cnts)
        cnts.append(c12)
        if c12 >= 2:
            mode = random.choice([1, 2])
            if mode == 1:
                cond_txt = 'Mũi tên chỉ vào ô ghi số chẵn và là ước của $12$'
                targets = [2, 4, 6, 12]
            else:
                cond_txt = 'Mũi tên chỉ vào ô ghi số nguyên tố lớn hơn $2$'
                targets = [3, 5, 7, 11]
            k = sum(cnts[t - 1] for t in targets)
            dec = Decimal(k) / Decimal(n)
            kq_str = _fmt_dec(dec)
            sd = format(dec.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
                break
    pic = _tikz_spinner(['$%d$' % v for v in secs], r_outer=1.72, lbl_ratio=0.73)
    hdr = ' & '.join('$%d$' % v for v in vals)
    row = ' & '.join('$%d$' % c for c in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nÔ số & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr, row)
    terms = ' + '.join(str(cnts[t - 1]) for t in targets)
    noidungcauhoi = (
        'Quay tấm bìa chia $12$ hình quạt bằng nhau ghi các số từ $1$ đến $12$ (như hình vẽ) qua $%d$ lần và ghi bảng kết quả:\\\\\n%s\n%s\n'
        'Tính xác suất thực nghiệm (viết dạng số thập phân) của sự kiện “%s”.'
    ) % (n, pic, tbl, cond_txt)
    loigiai = (
        'Các ô thỏa mãn điều kiện gồm $%s$.\\\\\n'
        'Số lần mũi tên dừng vào các ô này là: $%s = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm cần tìm là: $\\dfrac{%d}{%d} = %s$.'
    ) % ('; '.join(str(t) for t in targets), terms, k, k, n, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
