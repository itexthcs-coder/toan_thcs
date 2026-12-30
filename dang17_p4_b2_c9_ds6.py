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


def bt_dang17_p4_b2_c9_ds6(self):
    # Chon so luong moi loai chia het cho 2 hoac le 1 (de ve bieu do tranh moi ● ung 2 hoc sinh)
    n_v = random.choice([2, 4])
    n_b = random.choice([3, 4])
    n_d = random.choice([2, 4])
    c_vang = random.sample(range(31, 40), n_v)
    c_bac = random.sample(range(24, 31), n_b)
    c_dong = random.sample(range(15, 24), n_d)
    scores = c_vang + c_bac + c_dong
    random.shuffle(scores)
    tot = len(scores)
    rows = [
        ('Vàng', n_v // 2, n_v % 2 == 1),
        ('Bạc', n_b // 2, n_b % 2 == 1),
        ('Đồng', n_d // 2, n_d % 2 == 1),
    ]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi hình tròn nguyên ứng với $2$ học sinh)', w_lbl=1.8)
    pct_vb = _fmt_dec((Decimal((n_v + n_b) * 100) / Decimal(tot)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    sc_txt = '; '.join('$%d$' % s for s in scores)
    noidungcauhoi = (
        'Trong một kì thi học sinh giỏi cấp trường, $%d$ thành viên của đội tuyển đạt các mức điểm sau:\\\\\n%s.\\\\\n'
        'Quy ước trao giải theo điểm: từ $15$ đến dưới $24$ điểm đạt Huy chương đồng; từ $24$ đến dưới $31$ điểm đạt Huy chương bạc; từ $31$ điểm trở lên đạt Huy chương vàng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy lập bảng thống kê số lượng học sinh đạt từng loại huy chương.\n'
        '\\item Vẽ biểu đồ tranh biểu diễn bảng thống kê với quy ước mỗi hình tròn nguyên ứng với $2$ học sinh (nửa hình tròn ứng với $1$ học sinh) và tính tỉ lệ phần trăm học sinh đạt từ Huy chương bạc trở lên.\n'
        '\\end{enumEX}'
    ) % (tot, sc_txt)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng thống kê huy chương:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Loại huy chương & Vàng & Bạc & Đồng & Tổng cộng \\\\\n'
        '\\hline\n'
        'Số học sinh & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Biểu đồ tranh:\\\\\n%s\n'
        'Số học sinh đạt từ Huy chương bạc trở lên là: $%d + %d = %d$ (bạn), chiếm $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (n_v, n_b, n_d, tot, pic, n_v, n_b, n_v + n_b, n_v + n_b, tot, pct_vb)
    return _p4_wrap(noidungcauhoi, loigiai)
