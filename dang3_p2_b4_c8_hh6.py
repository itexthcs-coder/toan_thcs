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


def bt_dang3_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q', 'I'], 3)
    pA, pB, pM = pts
    a_val = random.choice([1, 2])
    length = random.choice([4, 6, 8])
    b_val = a_val + length
    mid_val = (a_val + b_val) // 2
    half_len = length // 2
    # Fixed ruler ticks from 0 to 10 visually
    xA = a_val * 0.7
    xB = b_val * 0.7
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-0.4,-0.55) rectangle (7.8,0);\n'
        '\\foreach \\k in {0,1,2,3,4,5,6,7,8,9,10} {\n'
        '  \\draw[line width=1pt] (\\k*0.7, 0)--(\\k*0.7, -0.2);\n'
        '  \\node[below] at (\\k*0.7, -0.18) {\\k};\n'
        '}\n'
        '\\node at (7.48, -0.35) {cm};\n'
        '\\coordinate (A) at (%s,0.55);\n'
        '\\coordinate (B) at (%s,0.55);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(%s,0);\n'
        '\\draw[line width=1pt, dashed] (B)--(%s,0);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(round(xA, 2)), str(round(xB, 2)), str(round(xA, 2)), str(round(xB, 2)), pA, pB)
    noidungcauhoi = ('Quan sát đoạn thẳng $%s%s$ đặt dọc theo thước thẳng chia vạch xăng-ti-mét dưới đây. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.\\\n%s' % (pA, pB, pM, pA, pB, tikz))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, length),
         'Đúng. Đầu $%s$ ở vạch $%d\\text{ cm}$, đầu $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, a_val, pB, b_val, pA, pB, b_val, a_val, length)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, b_val),
         'Sai. Đầu $%s$ đặt tại vạch $%d\\text{ cm}$ (không phải vạch $0$) nên $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, a_val, pA, pB, b_val, a_val, length)),
    )
    pair2 = (
        ('\\True Điểm $%s$ trùng với vạch $%d\\text{ cm}$ trên thước thẳng' % (pM, mid_val),
         'Đúng. Ta có $%s%s = \\dfrac{%s%s}{2} = %d\\text{ cm}$, nên điểm $%s$ trùng với vạch $%d + %d = %d\\text{ cm}$.' % (pA, pM, pA, pB, half_len, pM, a_val, half_len, mid_val)),
        ('Điểm $%s$ trùng với vạch $%d\\text{ cm}$ trên thước thẳng' % (pM, half_len),
         'Sai. Khoảng cách $%s%s = %d\\text{ cm}$ tính từ đầu $%s$ (vạch $%d\\text{ cm}$) nên $%s$ trùng với vạch $%d + %d = %d\\text{ cm}$.' % (pA, pM, half_len, pA, a_val, pM, a_val, half_len, mid_val)),
    )
    pair3 = (
        ('\\True Độ dài mỗi đoạn thẳng $%s%s$ và $%s%s$ đều bằng $%d\\text{ cm}$' % (pM, pA, pM, pB, half_len),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (pM, pA, pB, pM, pA, pM, pB, length, half_len)),
        ('Điểm đặt ở vạch $%d\\text{ cm}$ trên thước là trung điểm của $%s%s$' % (mid_val + 1, pA, pB),
         'Sai. Điểm ở vạch $%d\\text{ cm}$ cách $%s$ là $%d\\text{ cm}$ và cách $%s$ là $%d\\text{ cm}$ ($%d \\neq %d$) nên không là trung điểm.' % (mid_val + 1, pA, half_len + 1, pB, half_len - 1, half_len + 1, half_len - 1)),
    )
    pair4 = (
        ('\\True Điểm đặt tại vạch $%d\\text{ cm}$ trên thước nằm giữa hai điểm $%s$ và $%s$' % (mid_val - 1, pA, pM),
         'Đúng. Vì $%d < %d < %d$ nên điểm ở vạch $%d\\text{ cm}$ nằm giữa $%s$ (vạch $%d\\text{ cm}$) và $%s$ (vạch $%d\\text{ cm}$).' % (a_val, mid_val - 1, mid_val, mid_val - 1, pA, a_val, pM, mid_val)),
        ('Điểm đặt tại vạch $%d\\text{ cm}$ trên thước nằm giữa hai điểm $%s$ và $%s$' % (mid_val + 1, pA, pM),
         'Sai. Vì vạch $%d\\text{ cm}$ lớn hơn vạch $%d\\text{ cm}$ của $%s$ nên điểm này nằm giữa $%s$ và $%s$, không nằm giữa $%s$ và $%s$.' % (mid_val + 1, mid_val, pM, pM, pB, pA, pM)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
