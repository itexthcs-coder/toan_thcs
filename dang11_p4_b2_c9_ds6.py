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


def bt_dang11_p4_b2_c9_ds6(self):
    k = random.choice([3, 4, 5, 6])
    # tong so bieu tuong = 10 hoac 20 de % dep -> chon 10 bieu tuong voi 4 hang (1, 2, 3, 4) hoac (2, 2, 3, 3)
    quad = list(random.choice([(1, 2, 3, 4), (1, 2, 2, 5), (2, 3, 1, 4)]))
    random.shuffle(quad)
    lbls = ['$H_1$', '$H_2$', '$H_3$', '$H_4$']
    rows = [(lbls[i], quad[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='circle', note='(Chưa ghi giá trị $k$ của mỗi $\\bullet$)', w_lbl=1.6)
    vals = [c * k for c in quad]
    s12 = vals[0] + vals[1]
    tot = sum(vals)
    pcts = [v * 100 // tot for v in vals]
    noidungcauhoi = (
        'Cho biểu đồ tranh dưới đây (mỗi $\\bullet$ ứng với cùng một số đơn vị $k$). Biết tổng giá trị của hai nhóm đầu $H_1$ và $H_2$ bằng $%d$:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị $k$ của mỗi biểu tượng $\\bullet$ và lập bảng thống kê tương ứng cho bốn nhóm.\n'
        '\\item Tính tổng giá trị cả bốn nhóm và tỉ lệ phần trăm của từng nhóm so với tổng.\n'
        '\\end{enumEX}'
    ) % (s12, pic)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hai nhóm đầu $H_1$ và $H_2$ có tất cả $%d + %d = %d$ biểu tượng $\\bullet$.\\\\\n'
        'Vậy mỗi biểu tượng ứng với $k = %d : %d = %d$ (đơn vị).\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $H_1$ & $H_2$ & $H_3$ & $H_4$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Tổng giá trị của cả bốn nhóm là: $%d + %d + %d + %d = %d$.\\\\\n'
        'Tỉ lệ phần trăm từng nhóm: $H_1$: $%d\\%%$, $H_2$: $%d\\%%$, $H_3$: $%d\\%%$, $H_4$: $%d\\%%$.\n'
        '\\end{enumEX}'
    ) % (quad[0], quad[1], quad[0] + quad[1], s12, quad[0] + quad[1], k, vals[0], vals[1], vals[2], vals[3], vals[0], vals[1], vals[2], vals[3], tot, pcts[0], pcts[1], pcts[2], pcts[3])
    return _p4_wrap(noidungcauhoi, loigiai)
