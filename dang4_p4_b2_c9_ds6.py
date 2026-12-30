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


def bt_dang4_p4_b2_c9_ds6(self):
    g = random.choice([4, 5, 6, 8])
    mults = random.choice([(1, 3, 4, 5), (2, 3, 4, 5), (1, 2, 4, 5), (2, 3, 5, 6)])
    vals = [g * m for m in mults]
    rows = [('$M_1$', mults[0], False), ('$M_2$', mults[1], False), ('$M_3$', mults[2], False), ('$M_4$', mults[3], False)]
    pic = _tikz_picto(rows, icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % g, w_lbl=1.6)
    bad_k = g + 1 if g % 2 == 0 else g + 2
    noidungcauhoi = (
        'Cho bảng thống kê số phần tử của bốn tập hợp $M_1, M_2, M_3, M_4$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Tập hợp & $M_1$ & $M_2$ & $M_3$ & $M_4$ \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Muốn vẽ biểu đồ tranh chỉ dùng các biểu tượng nguyên (không dùng nửa biểu tượng) mà số lượng biểu tượng ít nhất, ta nên chọn mỗi biểu tượng ứng với bao nhiêu phần tử? Có thể chọn mỗi biểu tượng ứng với $%d$ phần tử được không, vì sao?\n'
        '\\item Hãy vẽ biểu đồ tranh theo quy ước tối ưu tìm được ở câu a).\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], bad_k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để chỉ dùng biểu tượng nguyên với số lượng ít nhất, giá trị mỗi biểu tượng là ước chung lớn nhất của bốn số liệu:\\\\\n'
        '$\\text{ƯCLN}(%d, %d, %d, %d) = %d$. Vậy mỗi biểu tượng nên ứng với $%d$ phần tử.\\\\\n'
        'Không thể chọn mỗi biểu tượng nguyên ứng với $%d$ phần tử vì các số liệu không cùng chia hết cho $%d$.\n'
        '\\item Số biểu tượng $\\bullet$ cần vẽ lần lượt là: $M_1$: $%d$, $M_2$: $%d$, $M_3$: $%d$, $M_4$: $%d$.\\\\\n'
        'Biểu đồ tranh:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], g, g, bad_k, bad_k, mults[0], mults[1], mults[2], mults[3], pic)
    return _p4_wrap(noidungcauhoi, loigiai)
