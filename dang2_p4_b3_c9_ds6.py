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

def _tikz_broken_bar(labels, values, base, step, n_steps, x_title='', y_title='', step_x=1.08, col_w=0.52):
    n = len(labels)
    h_plot = 3.0
    dy = h_plot / float(n_steps + 1)
    x_end = 0.75 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=0.8pt] (-0.06,0)--(0.06,0);',
        '\\node[left] at (-0.08,0) {$0$};',
    ]
    for k in range(n_steps + 1):
        val_t = base + k * step
        yt = (k + 1) * dy
        lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, val_t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.42, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.75 + i * step_x
        hv = dy + (v - base) / float(step) * dy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
        lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, hv + 0.04, v))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang2_p4_b3_c9_ds6(self):
    base = random.choice([120, 150, 200])
    step = random.choice([5, 10])
    ex_u = random.sample([2, 4, 6, 8, 10, 12], 4)
    vals = [base + e * step // 2 for e in ex_u]
    n_steps = 6
    lbls = ['$M$', '$N$', '$P$', '$Q$']
    pic = _tikz_broken_bar(lbls, vals, base, step, n_steps, x_title='Nhóm', y_title='Giá trị')
    diff_max_min = max(vals) - min(vals)
    sum_ex = sum(v - base for v in vals)
    noidungcauhoi = (
        'Cho bảng thống kê giá trị của bốn nhóm $M, N, P, Q$ như sau:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $M$ & $N$ & $P$ & $Q$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao khi vẽ biểu đồ cột cho bảng số liệu trên ta nên thu gọn đoạn từ gốc $0$ đến mốc $%d$ trên trục đứng.\n'
        '\\item Vẽ biểu đồ cột với đoạn trục đứng thu gọn từ $0$ đến $%d$ (mỗi vạch tiếp theo cách nhau $%d$ đơn vị) và tính tổng phần giá trị vượt trên mốc $%d$ của cả bốn nhóm.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3], base, base, step, base)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các giá trị $%d, %d, %d, %d$ đều khá lớn nhưng chênh lệch giữa giá trị lớn nhất và nhỏ nhất chỉ là $%d$. Nếu chia đều trục đứng từ $0$ theo từng đơn vị nhỏ thì biểu đồ rất cao và phần chênh lệch giữa các đầu cột rất khó quan sát; do đó cần thu gọn khoảng từ $0$ đến $%d$.\n'
        '\\item Biểu đồ cột với trục đứng thu gọn từ $0$ đến $%d$ (bước chia $%d$ đơn vị):\\\\\n%s\n'
        'Phần vượt trên mốc $%d$ của các nhóm lần lượt là: $%d, %d, %d, %d$.\\\\\n'
        'Tổng phần vượt là: $%d + %d + %d + %d = %d$.\n'
        '\\end{enumEX}'
    ) % (
        vals[0], vals[1], vals[2], vals[3], diff_max_min, base,
        base, step, pic, base,
        vals[0] - base, vals[1] - base, vals[2] - base, vals[3] - base,
        vals[0] - base, vals[1] - base, vals[2] - base, vals[3] - base, sum_ex
    )
    return _p4_wrap(noidungcauhoi, loigiai)
