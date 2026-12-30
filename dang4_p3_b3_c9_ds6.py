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



def _tikz_hbar(labels, values, ticks, x_title='', y_title=''):
    n = len(labels)
    max_x = max(ticks)
    w_plot = 3.8
    sx = w_plot / float(max_x)
    step_y = 0.65
    bar_h = 0.34
    y_end = 0.55 + (n - 1) * step_y + 0.65
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        xt = t * sx
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (%.2f,0)--(%.2f,%.2f);' % (xt, xt, y_end - 0.2))
        lines.append('\\draw[line width=0.8pt] (%.2f,-0.06)--(%.2f,0.06);' % (xt, xt))
        lines.append('\\node[below] at (%.2f,-0.08) {$%d$};' % (xt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (w_plot + 0.5, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (y_end, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        yc = 0.55 + i * step_y
        wv = v * sx
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (0,%.2f) rectangle (%.2f,%.2f);' % (yc - bar_h / 2.0, wv, yc + bar_h / 2.0))
        lines.append('\\node[left] at (-0.08,%.2f) {%s};' % (yc, lbl))
        lines.append('\\node[right, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (wv + 0.04, yc, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang4_p3_b3_c9_ds6(self):
    mn = random.choice([4, 5, 10])
    mx = random.randint(mn + 4, 3 * mn + 8)
    while mx % mn == 0 or mx > 45:
        mx = random.randint(mn + 3, 4 * mn - 1)
    mid1 = random.randint(mn + 1, mx - 2)
    mid2 = random.randint(mn + 2, mx - 1)
    vals = [mn, mid1, mid2, mx]
    random.shuffle(vals)
    lbls = ['$N_1$', '$N_2$', '$N_3$', '$N_4$']
    ticks = [0, 10, 20, 30, 40, 50]
    pic = _tikz_hbar(lbls, vals, ticks, x_title='Số liệu', y_title='Nhóm')
    ratio = Decimal(mx) / Decimal(mn)
    kq_str = _fmt_dec(ratio)
    noidungcauhoi = 'Cho biểu đồ thanh ngang sau đây:\\\\\n%s\nTính tỉ số giữa giá trị của thanh dài nhất và thanh ngắn nhất trên biểu đồ (viết kết quả dưới dạng số thập phân dùng dấu phẩy).' % pic
    loigiai = 'Thanh dài nhất có giá trị $%d$, thanh ngắn nhất có giá trị $%d$.\\\\\nTỉ số cần tìm là: $%d : %d = %s$. Vậy đáp án là $%s$.' % (mx, mn, mx, mn, kq_str, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
