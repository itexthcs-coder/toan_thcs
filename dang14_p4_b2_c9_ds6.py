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


def bt_dang14_p4_b2_c9_ds6(self):
    k1 = random.choice([2, 3])
    k2 = random.choice([5, 6])
    # Tao 1 nhom trong Bieu do I co nhieu bieu tuong hon Bieu do II nhung gia tri lai nho hon!
    c1 = [random.randint(4, 5), random.randint(2, 4), random.randint(3, 5)]
    c2 = [random.randint(2, 3), random.randint(2, 4), random.randint(2, 4)]
    lbls = ['$X$', '$Y$', '$Z$']
    pic1 = _tikz_picto([(lbls[i], c1[i], False) for i in range(3)], icon='circle', note='(Biểu đồ $I$: Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k1, w_lbl=1.4)
    pic2 = _tikz_picto([(lbls[i], c2[i], False) for i in range(3)], icon='square', note='(Biểu đồ $II$: Mỗi $\\blacksquare$ ứng với $%d$ đơn vị)' % k2, w_lbl=1.4)
    v1 = [x * k1 for x in c1]
    v2 = [x * k2 for x in c2]
    t1, t2 = sum(v1), sum(v2)
    noidungcauhoi = (
        'Cho hai biểu đồ tranh dưới đây:\\\\\n%s\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chuyển số liệu của cả hai biểu đồ về chung một bảng thống kê gồm ba nhóm $X, Y, Z$.\n'
        '\\item Một bạn nhìn nhóm $X$ ở Biểu đồ $I$ vẽ $%d$ biểu tượng, nhiều hơn $%d$ biểu tượng của nhóm $X$ ở Biểu đồ $II$, nên kết luận $X$ ở Biểu đồ $I$ lớn hơn. Kết luận đó đúng hay sai? So sánh tổng giá trị hai biểu đồ.\n'
        '\\end{enumEX}'
    ) % (pic1, pic2, c1[0], c2[0])
    cmp_tot = 'Tổng của Biểu đồ $II$ ($%d$) lớn hơn tổng của Biểu đồ $I$ ($%d$) đúng $%d$ đơn vị.' % (t2, t1, t2 - t1) if t2 > t1 else ('Tổng của Biểu đồ $I$ ($%d$) lớn hơn tổng của Biểu đồ $II$ ($%d$) đúng $%d$ đơn vị.' % (t1, t2, t1 - t2) if t1 > t2 else 'Tổng giá trị của hai biểu đồ bằng nhau và bằng $%d$.' % t1)
    cmp_x = 'sai, vì $%d < %d$' % (v1[0], v2[0]) if v1[0] < v2[0] else ('sai nếu chỉ đếm biểu tượng mà không kiểm tra quy ước; ở đây cần tính cụ thể $%d$ và $%d$' % (v1[0], v2[0]))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê chung:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $X$ & $Y$ & $Z$ & Tổng cộng \\\\\n'
        '\\hline\n'
        'Biểu đồ $I$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Biểu đồ $II$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Kết luận của bạn đó là %s (không thể chỉ đếm số biểu tượng khi hai biểu đồ có quy ước đơn vị khác nhau: $%d$ so với $%d$).\\\\\n'
        '%s\n'
        '\\end{enumEX}'
    ) % (v1[0], v1[1], v1[2], t1, v2[0], v2[1], v2[2], t2, cmp_x, k1, k2, cmp_tot)
    return _p4_wrap(noidungcauhoi, loigiai)
