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

def _hatch_rect(lines, x1, y1, x2, y2):
    lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    lines.append('\\begin{scope}')
    lines.append('\\clip (%.2f,%.2f) rectangle (%.2f,%.2f);' % (x1, y1, x2, y2))
    w = x2 - x1
    h = y2 - y1
    d = 0.0
    while d < w + h + 0.14:
        lines.append('\\draw[line width=0.55pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x1 + d, y1, x1 + d - h, y1 + h))
        d += 0.13
    lines.append('\\end{scope}')


def _tikz_double_hbar(labels, v1, v2, ticks, leg1='Dãy $I$', leg2='Dãy $II$', x_title='', y_title=''):
    n = len(labels)
    max_x = max(ticks)
    w_plot = 3.8
    sx = w_plot / float(max_x)
    step_y = 0.90
    bar_h = 0.28
    y_end = 0.70 + (n - 1) * step_y + 0.70
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        xt = t * sx
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (%.2f,0)--(%.2f,%.2f);' % (xt, xt, y_end - 0.15))
        lines.append('\\draw[line width=0.8pt] (%.2f,-0.06)--(%.2f,0.06);' % (xt, xt))
        lines.append('\\node[below] at (%.2f,-0.08) {$%d$};' % (xt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (w_plot + 0.55, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (y_end, y_title))
    lx1 = 1.45
    ly = y_end + 0.05
    lines.append('\\filldraw[fill=white, draw=black, line width=0.9pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (lx1, ly, lx1 + 0.24, ly + 0.20))
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx1 + 0.28, ly + 0.10, leg1))
    lx2 = lx1 + 1.75
    _hatch_rect(lines, lx2, ly, lx2 + 0.24, ly + 0.20)
    lines.append('\\node[right] at (%.2f,%.2f) {%s};' % (lx2 + 0.28, ly + 0.10, leg2))
    for i, (lbl, a, b) in enumerate(zip(labels, v1, v2)):
        yc = 0.70 + i * step_y
        wa = a * sx
        wb = b * sx
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,%.2f) rectangle (%.2f,%.2f);' % (yc, wa, yc + bar_h))
        _hatch_rect(lines, 0.0, yc - bar_h, wb, yc)
        lines.append('\\node[left] at (-0.08,%.2f) {%s};' % (yc, lbl))
        lines.append('\\node[right, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (wa + 0.05, yc + bar_h / 2.0, a))
        lines.append('\\node[right, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (wb + 0.05, yc - bar_h / 2.0, b))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang2_p3_b4_c9_ds6(self):
    # Ensure exact decimal ratio with denominator 4, 5, 10, 20, or 25 and ratio in (1, 9.99]
    den_sum = random.choice([20, 25, 40, 50])
    while True:
        v2 = [random.randint(3, 18) for _ in range(4)]
        if sum(v2) == den_sum and len(set(v2)) >= 3 and max(v2) <= 22:
            break
    while True:
        v1 = [random.randint(6, 22) for _ in range(4)]
        if sum(v1) > den_sum and sum(v1) <= 9 * den_sum and len(set(v1)) >= 3:
            ratio_d = Decimal(sum(v1)) / Decimal(den_sum)
            s_r = _fmt_dec(ratio_d)
            if len(s_r) <= 4 and ratio_d <= Decimal('9.99'):
                break
    lbls = ['$A$', '$B$', '$C$', '$D$']
    ticks = [0, 5, 10, 15, 20, 25]
    pic = _tikz_double_hbar(lbls, v1, v2, ticks, x_title='Giá trị', y_title='Nhóm')
    s1, s2 = sum(v1), sum(v2)
    kq_str = s_r
    noidungcauhoi = 'Quan sát biểu đồ thanh ngang kép dưới đây:\\\\\n%s\nTính tỉ số giữa tổng tất cả giá trị của dãy $I$ và tổng tất cả giá trị của dãy $II$ (viết kết quả dưới dạng số thập phân dùng dấu phẩy nếu cần).' % pic
    loigiai = 'Tổng dãy $I$ là $%d + %d + %d + %d = %d$. Tổng dãy $II$ là $%d + %d + %d + %d = %d$.\\\\\nTỉ số cần tìm là $\\dfrac{%d}{%d} = %s$. Vậy đáp án là $%s$.' % (
        v1[0], v1[1], v1[2], v1[3], s1, v2[0], v2[1], v2[2], v2[3], s2, s1, s2, kq_str, kq_str
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
