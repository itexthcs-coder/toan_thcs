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


def bt_dang7_p4_b2_c9_ds6(self):
    k = random.choice([2, 3, 5])
    true_icons = [random.randint(2, 5) for _ in range(4)]
    vals_tbl = [n * k for n in true_icons]
    bad1, bad2 = random.sample([0, 1, 2, 3], 2)
    draw_icons = list(true_icons)
    draw_icons[bad1] = true_icons[bad1] + 1
    draw_icons[bad2] = max(1, true_icons[bad2] - 1)
    if draw_icons[bad2] == true_icons[bad2]:
        draw_icons[bad2] += 2
    lbls = ['$P$', '$Q$', '$R$', '$S$']
    pic_bad = _tikz_picto([(lbls[i], draw_icons[i], False) for i in range(4)], icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k, w_lbl=1.5)
    pic_good = _tikz_picto([(lbls[i], true_icons[i], False) for i in range(4)], icon='circle', note='(Mỗi $\\bullet$ ứng với $%d$ đơn vị)' % k, w_lbl=1.5)
    noidungcauhoi = (
        'Bảng thống kê chuẩn của bốn nhóm $P, Q, R, S$ được cho như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $P$ & $Q$ & $R$ & $S$ \\\\\n'
        '\\hline\n'
        'Số liệu & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Một học sinh vẽ biểu đồ tranh dưới đây nhưng bị sai ở hai hàng:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra hai hàng bị vẽ sai, giải thích vì sao sai và tính độ chênh lệch ở từng hàng sai.\n'
        '\\item Vẽ lại biểu đồ tranh chính xác cho bảng thống kê đã cho.\n'
        '\\end{enumEX}'
    ) % (vals_tbl[0], vals_tbl[1], vals_tbl[2], vals_tbl[3], pic_bad)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số biểu tượng đúng cần vẽ theo bảng là: $P$: $%d$, $Q$: $%d$, $R$: $%d$, $S$: $%d$.\\\\\n'
        'Hai hàng bị vẽ sai là:\\\\\n'
        '- Hàng %s: vẽ $%d$ biểu tượng (ứng $%d$) thay vì $%d$ biểu tượng (ứng $%d$), lệch $%d$ đơn vị;\\\\\n'
        '- Hàng %s: vẽ $%d$ biểu tượng (ứng $%d$) thay vì $%d$ biểu tượng (ứng $%d$), lệch $%d$ đơn vị.\n'
        '\\item Biểu đồ tranh đúng:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (true_icons[0], true_icons[1], true_icons[2], true_icons[3], lbls[bad1], draw_icons[bad1], draw_icons[bad1] * k, true_icons[bad1], vals_tbl[bad1], abs(draw_icons[bad1] - true_icons[bad1]) * k, lbls[bad2], draw_icons[bad2], draw_icons[bad2] * k, true_icons[bad2], vals_tbl[bad2], abs(draw_icons[bad2] - true_icons[bad2]) * k, pic_good)
    return _p4_wrap(noidungcauhoi, loigiai)
