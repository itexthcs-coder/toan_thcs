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
def _tikz_single_bar(labels, vals, ticks, y_title='Số lần', x_title='Kết quả'):
    n = len(labels)
    h_plot = 3.0
    max_y = max(ticks)
    sy = h_plot / float(max_y)
    step_x = 1.35
    col_w = 0.60
    x_end = 0.90 + (n - 1) * step_x + 1.05
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
    ]
    for t in ticks:
        yt = float(t) * sy
        if t > 0:
            lines.append('\\draw[line width=0.5pt, dashed] (0,%.2f)--(%.2f,%.2f);' % (yt, x_end - 0.25, yt))
        lines.append('\\draw[line width=0.8pt] (-0.06,%.2f)--(0.06,%.2f);' % (yt, yt))
        lines.append('\\node[left] at (-0.08,%.2f) {$%d$};' % (yt, t))
    lines.append('\\draw[->, line width=1pt] (0,0)--(%.2f,0) node[right] {%s};' % (x_end, x_title))
    lines.append('\\draw[->, line width=1pt] (0,0)--(0,%.2f) node[above] {%s};' % (h_plot + 0.35, y_title))
    for i, (lbl, v) in enumerate(zip(labels, vals)):
        xc = 0.90 + i * step_x
        hv = float(v) * sy
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (%.2f,0) rectangle (%.2f,%.2f);' % (xc - col_w / 2.0, xc + col_w / 2.0, hv))
        lines.append('\\node[above, fill=white, inner sep=0.8pt] at (%.2f,%.2f) {\\scriptsize $%d$};' % (xc, hv + 0.04, v))
        lines.append('\\node[below] at (%.2f,-0.08) {%s};' % (xc, lbl))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang18_p4_b6_c9_ds6(self):
    labels = ['Xanh', 'Đỏ', 'Tím', 'Vàng']
    step = 5
    while True:
        mults = [random.randint(2, 7) for _ in range(4)]
        vals = [k * step for k in mults]
        n = sum(vals)
        if n in (80, 100):
            break
    ticks = [k * step for k in range(8)]
    pic = _tikz_single_bar(labels, vals, ticks, x_title='Màu bóng')
    cx, cd, ct, cv = vals
    fmt = lambda k: ('\\dfrac{%d}{%d}' % (Fraction(k, n).numerator, Fraction(k, n).denominator), _fmt_dec(Decimal(k * 100) / Decimal(n)))
    fx, px = fmt(cx)
    fd, pd_s = fmt(cd)
    ft, pt = fmt(ct)
    fv, pv = fmt(cv)
    fnod, pnod = fmt(n - cd)
    fxv, pxv = fmt(cx + cv)
    noidungcauhoi = (
        'Trong một chiếc thùng kín có các quả bóng cùng kích thước gồm $4$ màu: xanh, đỏ, tím, vàng. '
        'An rút ngẫu nhiên $1$ quả bóng, xem màu rồi trả lại vào thùng qua nhiều lần và biểu diễn kết quả bằng biểu đồ cột sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê số lần lấy được mỗi màu và tính xác suất thực nghiệm (phân số tối giản và phần trăm) của từng màu bóng.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Quả bóng lấy ra không phải màu đỏ” và sự kiện “Quả bóng lấy ra có màu xanh hoặc màu vàng”.\n'
        '\\item Xác suất thực nghiệm của sự kiện “Lấy được quả bóng màu đen” bằng bao nhiêu? Giải thích.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đọc số lần từ biểu đồ: Xanh: $%d$, Đỏ: $%d$, Tím: $%d$, Vàng: $%d$. Tổng số lần thử là $%d + %d + %d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm từng màu:\\\\\n'
        '- Xanh: $\\dfrac{%d}{%d} = %s = %s\\%%$; Đỏ: $\\dfrac{%d}{%d} = %s = %s\\%%$;\\\\\n'
        '- Tím: $\\dfrac{%d}{%d} = %s = %s\\%%$; Vàng: $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item - Không phải màu đỏ: $%d - %d = %d$ lần $\\Rightarrow \\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Màu xanh hoặc vàng: $%d + %d = %d$ lần $\\Rightarrow \\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Bằng $0$, vì trong thùng chỉ có bốn màu xanh, đỏ, tím, vàng (không có bóng màu đen nên sự kiện này không bao giờ xảy ra).\n'
        '\\end{enumEX}'
    ) % (
        cx, cd, ct, cv, cx, cd, ct, cv, n,
        cx, n, fx, px, cd, n, fd, pd_s,
        ct, n, ft, pt, cv, n, fv, pv,
        n, cd, n - cd, n - cd, n, fnod, pnod,
        cx, cv, cx + cv, cx + cv, n, fxv, pxv
    )
    return _p4_wrap(noidungcauhoi, loigiai)
