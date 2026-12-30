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


def bt_dang20_p4_b2_c9_ds6(self):
    k = random.choice([2, 3])
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu']
    counts = [random.randint(1, 5) for _ in range(5)]
    while len(set(counts)) < 3:
        counts = [random.randint(1, 5) for _ in range(5)]
    vals = [c * k for c in counts]
    tot = sum(vals)
    avg = _fmt_dec((Decimal(tot) / Decimal(5)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    mx, mn = max(vals), min(vals)
    mx_d, mn_d = days[vals.index(mx)], days[vals.index(mn)]
    rows = [(days[i], counts[i], False) for i in range(5)]
    pic = _tikz_picto(rows, icon='square', note='(Mỗi $\\blacksquare$ ứng với $%d$ tin nhắn)' % k, w_lbl=2.0)
    noidungcauhoi = (
        'Bảng thống kê sau cho biết số lượng tin nhắn công việc một nhân viên nhận được vào các ngày làm việc trong tuần:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Ngày & Thứ Hai & Thứ Ba & Thứ Tư & Thứ Năm & Thứ Sáu \\\\\n'
        '\\hline\n'
        'Số tin nhắn & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dùng mỗi biểu tượng $\\blacksquare$ ứng với $%d$ tin nhắn, hãy vẽ biểu đồ tranh biểu diễn bảng thống kê trên.\n'
        '\\item Tính tổng số tin nhắn cả năm ngày, số tin nhắn trung bình mỗi ngày và cho biết ngày nhiều tin nhắn nhất hơn ngày ít nhất bao nhiêu tin nhắn.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], vals[4], k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số biểu tượng $\\blacksquare$ cần vẽ từ Thứ Hai đến Thứ Sáu lần lượt là: $%d, %d, %d, %d, %d$.\\\\\n'
        'Biểu đồ tranh:\\\\\n%s\n'
        '\\item Tổng số tin nhắn trong cả tuần là: $%d + %d + %d + %d + %d = %d$ (tin nhắn).\\\\\n'
        'Trung bình mỗi ngày nhận được: $%d : 5 = %s$ (tin nhắn).\\\\\n'
        'Ngày nhiều nhất (%s: $%d$ tin nhắn) hơn ngày ít nhất (%s: $%d$ tin nhắn) đúng $%d - %d = %d$ tin nhắn.\n'
        '\\end{enumEX}'
    ) % (counts[0], counts[1], counts[2], counts[3], counts[4], pic, vals[0], vals[1], vals[2], vals[3], vals[4], tot, tot, avg, mx_d, mx, mn_d, mn, mx, mn, mx - mn)
    return _p4_wrap(noidungcauhoi, loigiai)
