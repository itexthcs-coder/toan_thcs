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


def bt_dang2_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N', 'P'], 9)
    pA, pM, pB, pC, pN, pD, pE, pP, pF = pts
    d1 = random.choice([4, 6, 8])
    h1 = d1 // 2
    n1 = random.choice([2, 3])
    n2 = n1 + random.choice([2, 3])
    d3 = random.choice([6, 8, 10])
    h3 = d3 // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (M) at (2,2.2);\n'
        '\\coordinate (B) at (4,2.2);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\draw[line width=1pt] (0.95,2.1)--(1.05,2.3);\n'
        '\\draw[line width=1pt] (2.95,2.1)--(3.05,2.3);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\coordinate (C) at (0,1.1);\n'
        '\\coordinate (N) at (1.5,1.1);\n'
        '\\coordinate (D) at (4.2,1.1);\n'
        '\\draw[line width=1pt] (C)--(D);\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\node[below] at (0.75,1.1) {$%d\\text{ cm}$};\n'
        '\\node[below] at (2.85,1.1) {$%d\\text{ cm}$};\n'
        '\\coordinate (E) at (0,0);\n'
        '\\coordinate (P) at (2,0);\n'
        '\\coordinate (F) at (4,0);\n'
        '\\draw[line width=1pt] (E)--(F);\n'
        '\\draw[line width=1pt] (0.92,-0.1)--(1.02,0.1);\n'
        '\\draw[line width=1pt] (1.02,-0.1)--(1.12,0.1);\n'
        '\\draw[line width=1pt] (2.92,-0.1)--(3.02,0.1);\n'
        '\\draw[line width=1pt] (3.02,-0.1)--(3.12,0.1);\n'
        '\\fill (E) circle (1pt) node[above] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above] {$%s$};\n'
        '\\fill (F) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pB, pC, pN, pD, n1, n2, pE, pP, pF)
    noidungcauhoi = ('Quan sát ba hình vẽ các đoạn thẳng $%s%s = %d\\text{ cm}$, $%s%s$ và $%s%s = %d\\text{ cm}$ (các đoạn có cùng kí hiệu gạch thì bằng nhau) dưới đây:\\\n%s' % (pA, pB, d1, pC, pD, pE, pF, d3, tikz))
    pair1 = (
        ('\\True Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s%s = %d\\text{ cm}$' % (pM, pA, pB, pM, pA, h1),
         'Đúng. Trên hình vẽ, $%s$ nằm giữa $%s, %s$ và có cùng kí hiệu gạch nên $%s%s = %s%s = \\dfrac{%s%s}{2} = %d\\text{ (cm)}$.' % (pM, pA, pB, pM, pA, pM, pB, pA, pB, h1)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ nhưng $%s%s = %d\\text{ cm}$' % (pM, pA, pB, pA, pM, d1 * 2),
         'Sai. $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (pM, pA, pB, pA, pM, pA, pB, d1, h1)),
    )
    pair2 = (
        ('\\True Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$' % (pN, pC, pD),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nhưng $%s%s = %d\\text{ cm} \\neq %d\\text{ cm} = %s%s$ nên $%s$ không phải trung điểm của $%s%s$.' % (pN, pC, pD, pN, pC, n1, n2, pN, pD, pN, pC, pD)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ vì nằm giữa $%s$ và $%s$' % (pN, pC, pD, pC, pD),
         'Sai. Tuy $%s$ nằm giữa $%s, %s$ nhưng $%s%s = %d\\text{ cm} < %d\\text{ cm} = %s%s$ nên $%s$ không cách đều $%s$ và $%s$.' % (pN, pC, pD, pN, pC, n1, n2, pN, pD, pN, pC, pD)),
    )
    pair3 = (
        ('\\True Đoạn thẳng $%s%s$ có độ dài bằng $%d\\text{ cm}$ và $%s%s = %d\\text{ cm}$' % (pC, pD, n1 + n2, pE, pP, h3),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s = %d + %d = %d\\text{ cm}$; còn $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$.' % (pN, pC, pD, pC, pD, n1, n2, n1 + n2, pP, pE, pF, pE, pP, d3, h3)),
        ('Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$' % (pP, pE, pF),
         'Sai. Điểm $%s$ nằm giữa $%s, %s$ và có cùng kí hiệu hai gạch nên $%s%s = %s%s$, tức $%s$ là trung điểm của $%s%s$.' % (pP, pE, pF, pP, pE, pP, pF, pP, pE, pF)),
    )
    pair4 = (
        ('\\True Nếu lấy điểm $K$ trên đoạn thẳng $%s%s$ sao cho $%sK = %s$ với độ dài $%s\\text{ cm}$ thì $K$ là trung điểm của $%s%s$' % (pC, pD, pC, _fmt_dec(Decimal(str(n1 + n2)) / Decimal('2')), _fmt_dec(Decimal(str(n1 + n2)) / Decimal('2')), pC, pD),
         'Đúng. Trung điểm của đoạn $%s%s$ dài $%d\\text{ cm}$ phải nằm giữa $%s, %s$ và cách $%s$ một khoảng bằng $\\dfrac{%d}{2} = %s\\text{ cm}$.' % (pC, pD, n1 + n2, pC, pD, pC, n1 + n2, _fmt_dec(Decimal(str(n1 + n2)) / Decimal('2')))),
        ('Tổng độ dài hai nửa đoạn thẳng $%s%s + %s%s$ bằng $%d\\text{ cm}$' % (pA, pM, pE, pP, d1 + d3),
         'Sai. Ta có $%s%s + %s%s = %d + %d = %d\\text{ cm} \\neq %d\\text{ cm}$.' % (pA, pM, pE, pP, h1, h3, h1 + h3, d1 + d3)),
    )
    # Wait: clean pair4 True text so it reads naturally without weird $C$4,5
    mid_cd = _fmt_dec(Decimal(str(n1 + n2)) / Decimal('2'))
    pair4 = (
        ('\\True Trung điểm của đoạn thẳng $%s%s$ cách đầu mút $%s$ một khoảng bằng $%s\\text{ cm}$' % (pC, pD, pC, mid_cd),
         'Đúng. Vì $%s%s = %d + %d = %d\\text{ cm}$ nên trung điểm của $%s%s$ cách mỗi đầu mút $\\dfrac{%d}{2} = %s\\text{ (cm)}$.' % (pC, pD, n1, n2, n1 + n2, pC, pD, n1 + n2, mid_cd)),
        ('Tổng độ dài $%s%s + %s%s$ bằng $%d\\text{ cm}$' % (pA, pM, pE, pP, d1 + d3),
         'Sai. Ta có $%s%s + %s%s = %d + %d = %d\\text{ cm} \\neq %d\\text{ cm}$.' % (pA, pM, pE, pP, h1, h3, h1 + h3, d1 + d3)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
