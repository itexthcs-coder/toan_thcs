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
def _tikz_tally_table(headers, counts):
    n_cols = len(headers)
    cw = 2.9
    total_w = n_cols * cw
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,1.45);' % total_w,
        '\\draw[line width=0.8pt] (0,0.85)--(%.2f,0.85);' % total_w,
    ]
    for c in range(1, n_cols):
        lines.append('\\draw[line width=0.8pt] (%.2f,0)--(%.2f,1.45);' % (c * cw, c * cw))
    for idx, (hdr, cnt) in enumerate(zip(headers, counts)):
        xc = idx * cw
        lines.append('\\node at (%.2f,1.15) {%s};' % (xc + cw / 2.0, hdr))
        groups = cnt // 5
        rem = cnt % 5
        n_blocks = groups + (1 if rem > 0 else 0)
        start_x = xc + (cw - n_blocks * 0.62) / 2.0 + 0.08
        for g in range(groups):
            gx = start_x + g * 0.62
            for b in range(4):
                bx = gx + b * 0.11
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
            lines.append('\\draw[line width=0.9pt] (%.3f,0.22)--(%.3f,0.62);' % (gx - 0.06, gx + 0.39))
        if rem > 0:
            gx = start_x + groups * 0.62
            for b in range(rem):
                bx = gx + b * 0.11
                lines.append('\\draw[line width=0.8pt] (%.3f,0.18)--(%.3f,0.66);' % (bx, bx))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang4_p4_b6_c9_ds6(self):
    while True:
        c0 = random.randint(5, 16)
        c1 = random.randint(5, 16)
        c2 = random.randint(5, 16)
        n = c0 + c1 + c2
        if n in (20, 25, 30, 40) and len({c0, c1, c2}) == 3:
            break
    pic = _tikz_tally_table(['Loại $A$', 'Loại $B$', 'Loại $C$'], [c0, c1, c2])
    fa, fb, fc = Fraction(c0, n), Fraction(c1, n), Fraction(c2, n)
    fno_c = Fraction(c0 + c1, n)
    fmt = lambda f: '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)
    noidungcauhoi = (
        'Một thí nghiệm rút ngẫu nhiên $1$ tấm thẻ có hoàn lại từ hộp gồm $3$ loại thẻ $A, B, C$ và ghi kết quả bằng bảng kiểm đếm (mỗi bó $5$ gạch ứng với $5$ lần) như hình vẽ:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết số lần rút được mỗi loại thẻ $A, B, C$ và tổng số lần thực hiện thí nghiệm.\n'
        '\\item Tính xác suất thực nghiệm của từng loại thẻ $A, B, C$ (viết dạng phân số tối giản) và kiểm tra tổng ba xác suất đó.\n'
        '\\item Tính xác suất thực nghiệm của sự kiện “Không rút được thẻ loại $C$”.\n'
        '\\end{enumEX}'
    ) % pic
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm từ bảng kiểm đếm: loại $A$ có $%d$ lần, loại $B$ có $%d$ lần, loại $C$ có $%d$ lần.\\\\\n'
        'Tổng số lần thực hiện thí nghiệm là $%d + %d + %d = %d$ (lần).\n'
        '\\item Xác suất thực nghiệm của từng loại thẻ:\\\\\n'
        '- Thẻ $A$: $\\dfrac{%d}{%d} = %s$; thẻ $B$: $\\dfrac{%d}{%d} = %s$; thẻ $C$: $\\dfrac{%d}{%d} = %s$.\\\\\n'
        'Kiểm tra tổng: $\\dfrac{%d}{%d} + \\dfrac{%d}{%d} + \\dfrac{%d}{%d} = \\dfrac{%d}{%d} = 1$.\n'
        '\\item Số lần không rút được thẻ loại $C$ là $%d + %d = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm cần tìm là $\\dfrac{%d}{%d} = %s$.\n'
        '\\end{enumEX}'
    ) % (
        c0, c1, c2, c0, c1, c2, n,
        c0, n, fmt(fa), c1, n, fmt(fb), c2, n, fmt(fc),
        c0, n, c1, n, c2, n, n, n,
        c0, c1, c0 + c1, c0 + c1, n, fmt(fno_c)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
