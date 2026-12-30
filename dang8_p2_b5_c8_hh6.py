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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang8_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'O'], 5)
    pA, pB, pC, pD, pO = pts
    # Rectangle A(top-left), B(bottom-left), C(bottom-right), D(top-right), center O
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.4);\n'
        '\\coordinate (O) at (2.1,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (O) circle (1.2pt) node[above=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pO)
    noidungcauhoi = ('Quan sát hình chữ nhật $%s%s%s%s$ có hai đường chéo cắt nhau tại $%s$ như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pC, pD, pO, tikz))
    pair1 = (
        ('\\True Có tất cả $3$ góc có đỉnh $%s$ tạo bởi các đoạn thẳng có trong hình vẽ là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pA, pB, pA, pC, pC, pA, pD, pB, pA, pD),
         'Đúng. Từ $%s$ có $3$ đoạn thẳng (tia) là $%s%s, %s%s, %s%s$, tạo thành $3$ góc đỉnh $%s$.' % (pA, pA, pB, pA, pC, pA, pD, pA)),
        ('Tại mỗi đỉnh $%s, %s, %s, %s$ của hình chữ nhật chỉ có đúng $2$ góc' % (pA, pB, pC, pD),
         'Sai. Tại mỗi đỉnh có $3$ cạnh/đường chéo xuất phát nên có $3$ góc (ví dụ đỉnh $%s$ có $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$).' % (pA, pB, pA, pC, pC, pA, pD, pB, pA, pD)),
    )
    pair2 = (
        ('\\True Tại giao điểm $%s$, có đúng $2$ góc bẹt là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pO, pA, pO, pC, pB, pO, pD),
         'Đúng. Hai tia $%s%s, %s%s$ đối nhau tạo góc bẹt $\\widehat{%s%s%s}$ và hai tia $%s%s, %s%s$ đối nhau tạo góc bẹt $\\widehat{%s%s%s}$.' % (pO, pA, pO, pC, pA, pO, pC, pO, pB, pO, pD, pB, pO, pD)),
        ('Tại giao điểm $%s$ chỉ có $4$ góc và không có góc bẹt nào' % pO,
         'Sai. Tại $%s$ có $4$ tia $%s%s, %s%s, %s%s, %s%s$ tạo thành $6$ góc, trong đó có $2$ góc bẹt $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pO, pO, pA, pO, pB, pO, pC, pO, pD, pA, pO, pC, pB, pO, pD)),
    )
    pair3 = (
        ('\\True Kể cả góc bẹt, tại đỉnh $%s$ có tất cả $6$ góc tạo bởi hai trong bốn tia $%s%s, %s%s, %s%s, %s%s$' % (pO, pO, pA, pO, pB, pO, pC, pO, pD),
         'Đúng. Bốn tia chung gốc $%s$ tạo thành $\\dfrac{4 \\cdot 3}{2} = 6$ góc (gồm $4$ góc không bẹt và $2$ góc bẹt).' % pO),
        ('Kể cả góc bẹt, tổng số góc có đỉnh $%s$ là $8$ góc' % pO,
         'Sai. Từ $4$ tia chung gốc $%s$ chỉ tạo được $\\dfrac{4 \\cdot 3}{2} = 6$ góc.' % pO),
    )
    pair4 = (
        ('\\True Hai kí hiệu $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ chỉ cùng một góc đỉnh $%s$' % (pD, pA, pC, pD, pA, pO, pA),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên tia $%s%s$ trùng với tia $%s%s$, suy ra $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là cùng một góc.' % (pO, pA, pC, pA, pO, pA, pC, pD, pA, pC, pD, pA, pO)),
        ('Điểm $%s$ không nằm trong góc $\\widehat{%s%s%s}$' % (pO, pB, pA, pD),
         'Sai. Giao điểm $%s$ nằm bên trong hình chữ nhật nên là điểm trong của cả bốn góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$.' % (pO, pB, pA, pD, pA, pB, pC, pB, pC, pD, pC, pD, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
