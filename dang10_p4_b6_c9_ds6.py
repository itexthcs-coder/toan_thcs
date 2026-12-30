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

def bt_dang10_p4_b6_c9_ds6(self):
    labels = ['$1$', '$2$', '$3$', '$4$', '$5$']
    step = 5
    while True:
        mults = [random.randint(2, 6) for _ in range(5)]
        vals = [k * step for k in mults]
        n = sum(vals)
        if n in (80, 100):
            break
    ticks = [k * step for k in range(8)]
    pic = _tikz_single_bar(labels, vals, ticks, x_title='Thẻ số')
    k_odd = vals[0] + vals[2] + vals[4]
    k_ge3 = vals[2] + vals[3] + vals[4]
    k_no5 = n - vals[4]
    def fmt(k):
        fr = Fraction(k, n)
        return '\\dfrac{%d}{%d}' % (fr.numerator, fr.denominator), _fmt_dec(Decimal(k * 100) / Decimal(n))
    f_o, p_o = fmt(k_odd)
    f_3, p_3 = fmt(k_ge3)
    f_n5, p_n5 = fmt(k_no5)
    noidungcauhoi = (
        'Thực hiện thí nghiệm rút ngẫu nhiên $1$ thẻ có hoàn lại từ hộp chứa các thẻ ghi số $1; 2; 3; 4; 5$ nhiều lần và vẽ biểu đồ cột sau:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng thống kê số lần rút được mỗi loại thẻ và tính tổng số lần thực hiện thí nghiệm.\n'
        '\\item Tính xác suất thực nghiệm (phân số tối giản và phần trăm) của các sự kiện: “Rút được thẻ số lẻ”; “Rút được thẻ có số không nhỏ hơn $3$”; “Rút được thẻ không phải số $5$”.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đọc số lần từ biểu đồ: thẻ $1$: $%d$; thẻ $2$: $%d$; thẻ $3$: $%d$; thẻ $4$: $%d$; thẻ $5$: $%d$.\\\\\n'
        'Tổng số lần thực hiện thí nghiệm là $%d + %d + %d + %d + %d = %d$ (lần).\n'
        '\\item Tính xác suất thực nghiệm:\\\\\n'
        '- Thẻ số lẻ ($1; 3; 5$): $%d + %d + %d = %d$ lần $\\Rightarrow \\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Thẻ không nhỏ hơn $3$ ($3; 4; 5$): $%d + %d + %d = %d$ lần $\\Rightarrow \\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Thẻ không phải số $5$: $%d - %d = %d$ lần $\\Rightarrow \\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        vals[0], vals[1], vals[2], vals[3], vals[4],
        vals[0], vals[1], vals[2], vals[3], vals[4], n,
        vals[0], vals[2], vals[4], k_odd, k_odd, n, f_o, p_o,
        vals[2], vals[3], vals[4], k_ge3, k_ge3, n, f_3, p_3,
        n, vals[4], k_no5, k_no5, n, f_n5, p_n5
    )
    return _p4_wrap(noidungcauhoi, loigiai)
