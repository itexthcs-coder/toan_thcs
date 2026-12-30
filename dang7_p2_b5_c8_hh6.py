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


def bt_dang7_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 3)
    pA, pB, pC = pts
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,0);\n'
        '\\coordinate (B) at (4.1,0);\n'
        '\\coordinate (C) at (2.8,2.1);\n'
        '\\draw[line width=1pt] (0,0)--(5.6,0);\n'
        '\\draw[line width=1pt] (A)--(C)--(B);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\node[left] at (0,0) {$%s$};\n'
        '\\node[right] at (5.6,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, r1, r2)
    noidungcauhoi = ('Cho đường thẳng $%s%s$, hai điểm phân biệt $%s, %s$ nằm trên đường thẳng $%s%s$ và điểm $%s$ không thuộc đường thẳng $%s%s$. Nối $%s%s$ và $%s%s$ như hình vẽ dưới đây:\\\\\n%s' % (r1, r2, pA, pB, r1, r2, pC, r1, r2, pC, pA, pC, pB, tikz))
    pair1 = (
        ('\\True Có $2$ góc bẹt trong hình vẽ là góc bẹt đỉnh $%s$ ($\\widehat{%s%s%s}$) và góc bẹt đỉnh $%s$ ($\\widehat{%s%s%s}$)' % (pA, r1, pA, r2, pB, r1, pB, r2),
         'Đúng. Tại mỗi điểm $%s, %s$ trên đường thẳng $%s%s$ đều có hai tia đối nhau tạo thành một góc bẹt.' % (pA, pB, r1, r2)),
        ('Chỉ có $1$ góc bẹt trong hình vẽ là góc $\\widehat{%s%s%s}$' % (pA, pC, pB),
         'Sai. $\\widehat{%s%s%s}$ không phải góc bẹt vì $%s, %s, %s$ không thẳng hàng; hình vẽ có $2$ góc bẹt là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pA, pC, pB, pA, pC, pB, r1, pA, r2, r1, pB, r2)),
    )
    pair2 = (
        ('\\True Có tất cả $3$ góc có đỉnh $%s$ (kể cả góc bẹt) là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pA, r1, pA, pC, pC, pA, r2, r1, pA, r2),
         'Đúng. Từ $%s$ có $3$ tia $%s%s, %s%s, %s%s$ tạo thành $3$ góc là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pA, pA, r1, pA, pC, pA, r2, r1, pA, pC, pC, pA, r2, r1, pA, r2)),
        ('Có tất cả $3$ góc có đỉnh $%s$ trên hình vẽ' % pC,
         'Sai. Từ $%s$ chỉ có $2$ đoạn thẳng/tia được vẽ là $%s%s$ và $%s%s$ nên chỉ có $1$ góc đỉnh $%s$ là $\\widehat{%s%s%s}$.' % (pC, pC, pA, pC, pB, pC, pA, pC, pB)),
    )
    pair3 = (
        ('\\True Tổng số góc (kể cả góc bẹt) có đỉnh là một trong ba điểm $%s, %s, %s$ trên hình vẽ là $7$ góc' % (pA, pB, pC),
         'Đúng. Đỉnh $%s$ có $3$ góc, đỉnh $%s$ có $3$ góc, đỉnh $%s$ có $1$ góc ($\\widehat{%s%s%s}$), tổng cộng $3 + 3 + 1 = 7$ góc.' % (pA, pB, pC, pA, pC, pB)),
        ('Tổng số góc (kể cả góc bẹt) có đỉnh là một trong ba điểm $%s, %s, %s$ bằng $6$ góc' % (pA, pB, pC),
         'Sai. Tổng số góc phải là $3 + 3 + 1 = 7$ góc (nếu đếm thiếu một góc đỉnh $%s$ hoặc một góc bẹt sẽ bị thiếu).' % pC),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau nên hai kí hiệu $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ chỉ cùng một góc' % (pA, pB, pA, r2, pC, pA, pB, pC, pA, r2),
         'Đúng. Vì $%s$ nằm trên tia $%s%s$ nên hai tia $%s%s$ và $%s%s$ trùng nhau, suy ra hai kí hiệu chỉ cùng một góc.' % (pB, pA, r2, pA, pB, pA, r2)),
        ('Mọi điểm nằm giữa $%s$ và $%s$ đều nằm trong góc $\\widehat{%s%s%s}$' % (pA, pB, r1, pA, pC),
         'Sai. Các điểm giữa $%s$ và $%s$ nằm trên tia $%s%s$ (nằm trên cạnh của góc $\\widehat{%s%s%s}$), không nằm trong góc $\\widehat{%s%s%s}$.' % (pA, pB, pA, r2, r1, pA, pC, r1, pA, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
