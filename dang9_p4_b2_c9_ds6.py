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


def bt_dang9_p4_b2_c9_ds6(self):
    # Nhom A (2 uoc - nguyen to): 2 so hoac 4 so; Nhom B (3 hoac 4 uoc): 2 so hoac 4 so; Nhom C (>=5 uoc): 2 so
    g_p = [2, 3, 5, 7, 11, 13, 17, 19]
    g_34 = [4, 6, 8, 9, 10, 14, 15, 21]
    g_5p = [12, 16, 18, 20, 24]
    n_p = random.choice([2, 4])
    n_34 = 6 - n_p
    n_5p = 2
    picked = random.sample(g_p, n_p) + random.sample(g_34, n_34) + random.sample(g_5p, n_5p)
    random.shuffle(picked)
    def count_div(m):
        return sum(1 for d in range(1, m + 1) if m % d == 0)
    divs = {m: count_div(m) for m in picked}
    rows = [('Đúng $2$ ước', n_p // 2, False), ('$3$ hoặc $4$ ước', n_34 // 2, False), ('Từ $5$ ước trở lên', n_5p // 2, False)]
    pic = _tikz_picto(rows, icon='square', note='(Mỗi $\\blacksquare$ ứng với $2$ số)', w_lbl=2.8)
    raw_txt = '; '.join('$%d$' % x for x in picked)
    noidungcauhoi = (
        'Cho tập hợp gồm $8$ số tự nhiên: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy đếm số ước tự nhiên của từng số rồi lập bảng thống kê phân loại $8$ số trên thành ba nhóm: ``Có đúng $2$ ước\'\', ``Có $3$ hoặc $4$ ước\'\', ``Có từ $5$ ước trở lên\'\'.\n'
        '\\item Vẽ biểu đồ tranh biểu diễn bảng thống kê vừa lập với quy ước mỗi biểu tượng $\\blacksquare$ ứng với $2$ số.\n'
        '\\end{enumEX}'
    ) % raw_txt
    div_desc = '; '.join('$%d$ có $%d$ ước' % (m, divs[m]) for m in picked)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số ước tự nhiên của từng số là: %s.\\\\\n'
        'Bảng thống kê phân loại:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Nhóm số lượng ước & Đúng $2$ ước & $3$ hoặc $4$ ước & Từ $5$ ước trở lên \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Số biểu tượng $\\blacksquare$ lần lượt là $%d, %d, %d$. Biểu đồ tranh:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (div_desc, n_p, n_34, n_5p, n_p // 2, n_34 // 2, n_5p // 2, pic)
    return _p4_wrap(noidungcauhoi, loigiai)
