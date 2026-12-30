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


def bt_dang4_p3_b2_c9_ds6(self):
    k = random.choice([2, 4])
    # min row: 1 full (val = k) or 1 full + half (if k=4 -> 6) -> chon min = 1 full (val = k) hoac 2 full (val = 2*k)
    # max row: 3 full + half hoac 4 full + half (ratio = 3.5 hoac 4.5 hoac 2.5 hoac 2.25)
    mode = random.choice([1, 2])
    if mode == 1:
        # min = 1 full (k), max = q full + half -> ratio = q + 0.5
        q_mx = random.choice([2, 3, 4, 5])
        c_list = [1, 2, 3, q_mx]
        halves = [False, False, False, True]
    else:
        # min = 2 full (2k), max = q_mx full + half (q_mx in {3, 5}) -> (q_mx + 0.5)/2 = 1.75 or 2.75
        q_mx = random.choice([3, 5])
        c_list = [2, 3, 4, q_mx]
        halves = [False, False, False, True]
    perm = list(range(4))
    random.shuffle(perm)
    lbls = ['$M_1$', '$M_2$', '$M_3$', '$M_4$']
    rows = [(lbls[i], c_list[perm[i]], halves[perm[i]]) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi hình tròn nguyên ứng với $%d$ đơn vị)' % k, w_lbl=1.6)
    vals = [c_list[perm[i]] * k + (k // 2 if halves[perm[i]] else 0) for i in range(4)]
    mx, mn = max(vals), min(vals)
    ratio = Decimal(mx) / Decimal(mn)
    kq_str = _fmt_dec(ratio)
    noidungcauhoi = 'Cho biểu đồ tranh dưới đây (nửa hình tròn ứng với một nửa giá trị của hình tròn nguyên):\\\\\n%s\nTính tỉ số giữa giá trị lớn nhất và giá trị nhỏ nhất trong biểu đồ tranh trên (viết kết quả dưới dạng số thập phân dùng dấu phẩy).' % pic
    loigiai = 'Giá trị từng nhóm là $%d, %d, %d, %d$.\\\\\nGiá trị lớn nhất là $%d$, nhỏ nhất là $%d$.\\\\\nTỉ số giữa giá trị lớn nhất và nhỏ nhất là: $%d : %d = %s$. Vậy đáp án là $%s$.' % (vals[0], vals[1], vals[2], vals[3], mx, mn, mx, mn, kq_str, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
