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


def bt_dang13_p4_b2_c9_ds6(self):
    # Chon 4 da giac deu co do dai canh la boi chung de UCLN chu vi >= 4
    side_len = random.choice([2, 3, 4, 5])
    # Tam giac deu (3), Hinh vuong (4), Ngu giac deu (5), Luc giac deu (6)
    sides = [3, 4, 5, 6]
    # Chu vi: 3*k, 4*k, 5*k, 6*k -> UCLN = side_len!
    perims = [s * side_len for s in sides]
    names = ['Tam giác đều', 'Hình vuông', 'Ngũ giác đều', 'Lục giác đều']
    rows = [(names[i], sides[i], False) for i in range(4)]
    pic = _tikz_picto(rows, icon='square', note='(Mỗi $\\blacksquare$ ứng với $%d\\text{ cm}$ chu vi)' % side_len, w_lbl=2.6)
    noidungcauhoi = (
        'Xét bốn đa giác đều có cùng độ dài mỗi cạnh bằng $%d\\text{ cm}$: Tam giác đều ($3$ cạnh), Hình vuông ($4$ cạnh), Ngũ giác đều ($5$ cạnh) và Lục giác đều ($6$ cạnh).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi của từng hình và lập bảng thống kê.\n'
        '\\item Tìm ước chung lớn nhất của bốn giá trị chu vi vừa tính, rồi vẽ biểu đồ tranh biểu diễn chu vi bốn hình với quy ước mỗi biểu tượng $\\blacksquare$ ứng với $\\text{ƯCLN}$ đó.\n'
        '\\end{enumEX}'
    ) % side_len
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi các hình lần lượt là: $%d\\text{ cm}$, $%d\\text{ cm}$, $%d\\text{ cm}$, $%d\\text{ cm}$.\\\\\n'
        'Bảng thống kê chu vi:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Hình & Tam giác đều & Hình vuông & Ngũ giác đều & Lục giác đều \\\\\n'
        '\\hline\n'
        'Chu vi ($\\text{cm}$) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Ta có $\\text{ƯCLN}(%d, %d, %d, %d) = %d$.\\\\\n'
        'Biểu đồ tranh:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (perims[0], perims[1], perims[2], perims[3], perims[0], perims[1], perims[2], perims[3], perims[0], perims[1], perims[2], perims[3], side_len, pic)
    return _p4_wrap(noidungcauhoi, loigiai)
