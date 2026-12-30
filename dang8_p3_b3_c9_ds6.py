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



def _tikz_tally_table(rows, w_lbl=2.2):
    n_rows = len(rows)
    max_boxes = max((c + 4) // 5 for _, c in rows)
    w_tot = w_lbl + max(2, max_boxes) * 0.50 + 0.30
    h_row = 0.62
    h_tot = n_rows * h_row
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]',
        '\\draw[line width=1pt] (0,0) rectangle (%.2f,%.2f);' % (w_tot, h_tot),
        '\\draw[line width=1pt] (%.2f,0)--(%.2f,%.2f);' % (w_lbl, w_lbl, h_tot),
    ]
    for r in range(1, n_rows):
        lines.append('\\draw[line width=1pt] (0,%.2f)--(%.2f,%.2f);' % (r * h_row, w_tot, r * h_row))
    for i, (lbl, cnt) in enumerate(rows):
        yc = h_tot - (i + 0.5) * h_row
        lines.append('\\node at (%.2f,%.2f) {%s};' % (w_lbl / 2.0, yc, lbl))
        full_b = cnt // 5
        rem = cnt % 5
        n_boxes = full_b + (1 if rem > 0 else 0)
        for b in range(n_boxes):
            x0 = w_lbl + 0.22 + b * 0.48
            y0 = yc - 0.16
            s = 0.32
            k_strokes = 5 if b < full_b else rem
            if k_strokes >= 1:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0, x0, y0 + s))
            if k_strokes >= 2:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0 + s))
            if k_strokes >= 3:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0 + s, x0 + s, y0))
            if k_strokes >= 4:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0 + s, y0, x0, y0))
            if k_strokes >= 5:
                lines.append('\\draw[line width=1pt] (%.2f,%.2f)--(%.2f,%.2f);' % (x0, y0 + s, x0 + s, y0))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)


def bt_dang8_p3_b3_c9_ds6(self):
    primes_pool = [5, 7, 11, 13, 17, 19]
    comps_pool = [4, 6, 8, 9, 10, 12, 14, 15, 16]
    np_c = random.choice([2, 3])
    picked = random.sample(primes_pool, np_c) + random.sample(comps_pool, 4 - np_c)
    random.shuffle(picked)
    lbls = ['$M_1$', '$M_2$', '$M_3$', '$M_4$']
    rows = [(lbls[i], picked[i]) for i in range(4)]
    pic = _tikz_tally_table(rows, w_lbl=1.6)
    primes_in = [v for v in picked if v in primes_pool]
    ans = sum(primes_in)
    kq_str = str(ans)
    noidungcauhoi = 'Bảng kiểm đếm dưới đây ghi lại số phần tử của bốn nhóm (mỗi nét gạch tạo thành cạnh ô vuông hoặc đường chéo ứng với $1$ phần tử):\\\\\n%s\nKhi chuyển bảng trên sang biểu đồ cột, hãy tính tổng chiều cao (giá trị) của tất cả các cột có giá trị là số nguyên tố.' % pic
    loigiai = 'Đọc từ bảng kiểm đếm, giá trị bốn nhóm lần lượt là $%d, %d, %d, %d$.\\\\\nCác giá trị là số nguyên tố gồm: $%s$.\\\\\nTổng của chúng là: $%s = %d$. Vậy đáp án là $%d$.' % (picked[0], picked[1], picked[2], picked[3], ', '.join(str(x) for x in primes_in), ' + '.join(str(x) for x in primes_in), ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
