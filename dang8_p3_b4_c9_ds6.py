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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def _tikz_double_tally(rows, w_lbl=1.6):
    n_rows = len(rows) + 1
    max_b1 = max((c1 + 4) // 5 for _, c1, _ in rows)
    max_b2 = max((c2 + 4) // 5 for _, _, c2 in rows)
    w_c1 = max(2, max_b1) * 0.48 + 0.35
    w_c2 = max(2, max_b2) * 0.48 + 0.35
    w_tot = w_lbl + w_c1 + w_c2
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl + w_c1, w_lbl + w_c1, h_tot),
    ]
    for r in range(1, n_rows):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    yh = h_tot - 0.5 * h_row
    lines.append('\\node at (%.2f,%.2f) {Nhóm};' % (w_lbl / 2.0, yh))
    lines.append('\\node at (%.2f,%.2f) {Dãy $I$};' % (w_lbl + w_c1 / 2.0, yh))
    lines.append('\\node at (%.2f,%.2f) {Dãy $II$};' % (w_lbl + w_c1 + w_c2 / 2.0, yh))
    for i, (lbl, c1, c2) in enumerate(rows):
        yc = h_tot - (i + 1.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        for col_x, cnt in [(w_lbl, c1), (w_lbl + w_c1, c2)]:
            full_b = cnt // 5
            rem = cnt % 5
            n_b = full_b + (1 if rem > 0 else 0)
            for b in range(n_b):
                x0 = col_x + 0.18 + b * 0.46
                y0 = yc - 0.16
                s = 0.32
                k_s = 5 if b < full_b else rem
                if k_s >= 1:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0, x0, y0 + s))
                if k_s >= 2:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0 + s))
                if k_s >= 3:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0 + s, x0 + s, y0))
                if k_s >= 4:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0, x0, y0))
                if k_s >= 5:
                    lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang8_p3_b4_c9_ds6(self):
    while True:
        v1 = [random.randint(5, 16) for _ in range(4)]
        v2 = [random.randint(5, 16) for _ in range(4)]
        good = [k for k in range(4) if (v1[k] + v2[k]) % 3 == 0]
        if len(good) in [2, 3]:
            break
    lbls = ['$A$', '$B$', '$C$', '$D$']
    rows = [(lbls[i], v1[i], v2[i]) for i in range(4)]
    pic = _tikz_double_tally(rows, w_lbl=1.4)
    ans = sum(v1[k] + v2[k] for k in good)
    kq_str = str(ans)
    noidungcauhoi = 'Bảng kiểm đếm dưới đây ghi lại số phần tử của bốn nhóm thuộc hai dãy $I$ và $II$ (mỗi cạnh hoặc đường chéo của ô vuông ứng với $1$ phần tử):\\\\\n%s\nKhi chuyển bảng trên thành biểu đồ cột kép, hãy tính tổng chiều cao cả hai cột tại tất cả các nhóm mà tổng hai cột của nhóm đó chia hết cho $3$.' % pic
    loigiai = 'Đọc từ bảng kiểm đếm, tổng hai cột tại $A, B, C, D$ lần lượt là %s.\\\\\nCác nhóm có tổng chia hết cho $3$ gồm: %s.\\\\\nTổng cần tìm là $%s = %d$. Vậy đáp án là $%d$.' % (
        ', '.join('$%d + %d = %d$' % (v1[k], v2[k], v1[k] + v2[k]) for k in range(4)),
        ', '.join(lbls[k] for k in good),
        ' + '.join(str(v1[k] + v2[k]) for k in good),
        ans, ans
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
