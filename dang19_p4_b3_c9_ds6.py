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

def _tikz_negbar(labels, values, ticks, x_title='', y_title='', step_x=1.22, scale=1.0):
    n = len(labels)
    y_min = min(ticks)
    y_max = max(ticks)
    h_plot = 3.2
    sy = h_plot / float(y_max - y_min)
    y0 = -y_min * sy
    col_w = 0.52
    x_end = 0.8 + (n - 1) * step_x + 0.85
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=%.2f, font=\\footnotesize, line join=round, line cap=round, >=stealth]' % scale,
    ]
    for t in ticks:
        yt = y0 + t * sy
        if t != 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,%.2f)--(%.2f,%.2f) node[right] {%s};' % (y0, x_end, y0, x_title))
    lines.append('\\draw[->, line width=1pt] (0,-0.12)--(0,%.2f) node[above] {%s};' % (h_plot + 0.45, y_title))
    for i, (lbl, v) in enumerate(zip(labels, values)):
        xc = 0.8 + i * step_x
        yv = y0 + v * sy
        if v >= 0:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, y0, xc + col_w / 2.0, yv))
            lines.append('\\node[above, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv + 0.04, v))
        else:
            lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,%.2f) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, yv, xc + col_w / 2.0, y0))
            lines.append('\\node[below, fill=white, inner sep=1pt] at (%.2f,%.2f) {$%d$};' % (xc, yv - 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.48) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang19_p4_b3_c9_ds6(self):
    while True:
        m1 = random.choice([-12, -10, -8, -6])
        m2 = random.choice([-7, -5, -4, -3])
        m3 = random.choice([5, 7, 9, 11])
        m4 = random.choice([8, 10, 12, 14])
        vals = [m1, m2, m3, m4]
        tot = sum(vals)
        if tot != 0:
            break
    months = ['Tháng 1', 'Tháng 2', 'Tháng 3', 'Tháng 4']
    ticks = [-12, -8, -4, 0, 4, 8, 12, 16]
    pic = _tikz_negbar(months, vals, ticks, x_title='Tháng', y_title='Triệu đồng', step_x=1.48)
    avg_dec = (Decimal(tot) / Decimal(4)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    status = 'có lãi' if tot > 0 else 'bị lỗ'
    noidungcauhoi = (
        'Bảng thống kê dưới đây ghi lại lợi nhuận (đơn vị: triệu đồng) của một cửa hàng trong bốn tháng đầu năm:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Tháng & $1$ & $2$ & $3$ & $4$ \\\\\n'
        '\\hline\n'
        'Lợi nhuận (triệu đồng) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ biểu đồ cột biểu diễn bảng thống kê trên (các số âm vẽ cột hướng xuống dưới trục ngang) và giải thích ý nghĩa thực tế của các cột nằm dưới trục ngang.\n'
        '\\item Tính tổng lợi nhuận trong bốn tháng, lợi nhuận trung bình mỗi tháng (làm tròn đến hàng phần mười) và kết luận chung cả bốn tháng cửa hàng lãi hay lỗ bao nhiêu triệu đồng.\n'
        '\\end{enumEX}'
    ) % (vals[0], vals[1], vals[2], vals[3])
    avg_op = '=' if (tot * 10) % 4 == 0 else '\\approx'
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biểu đồ cột biểu diễn lợi nhuận bốn tháng:\\\\\n%s\n'
        'Ý nghĩa: Các cột nằm phía dưới trục ngang (Tháng $1$: $%d$ triệu đồng, Tháng $2$: $%d$ triệu đồng) thể hiện những tháng cửa hàng bị thua lỗ (thu không đủ bù chi).\n'
        '\\item Tổng lợi nhuận cả bốn tháng là: $(%d) + (%d) + %d + %d = %d$ (triệu đồng).\\\\\n'
        'Lợi nhuận trung bình mỗi tháng là: $(%d) : 4 %s %s$ (triệu đồng).\\\\\n'
        'Kết luận: Tổng kết bốn tháng đầu năm, cửa hàng %s $%d$ triệu đồng.\n'
        '\\end{enumEX}'
    ) % (pic, vals[0], vals[1], vals[0], vals[1], vals[2], vals[3], tot, tot, avg_op, _fmt_dec(avg_dec), status, abs(tot))
    return _p4_wrap(noidungcauhoi, loigiai)
