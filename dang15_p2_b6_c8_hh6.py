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


def bt_dang15_p2_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'Q')])
    pA, pB, pC, pD = pts
    a = random.choice([62, 65, 68])
    b = random.choice([125, 130, 135])
    c = random.choice([105, 110, 115])
    d = 360 - a - b - c
    # Kiem tra 0 < d < 90: max a+b+c = 68+135+115=318 => d>=42; min=62+125+105=292 => d<=68
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (D) at (4.0,0);\n'
        '\\coordinate (B) at (1.0,1.4);\n'
        '\\coordinate (C) at (2.3,2.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Thực hành đo các góc của tứ giác $%s%s%s%s$ (như hình vẽ), thu được kết quả $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$.\\\\\n%s' % (pA, pB, pC, pD, pA, a, pB, b, pC, c, pD, d, tikz))
    p1 = (
        ('\\True Tổng số đo bốn góc của tứ giác $%s%s%s%s$ bằng $360^\\circ$' % (pA, pB, pC, pD),
         'Đúng. $\\widehat{%s} + \\widehat{%s} + \\widehat{%s} + \\widehat{%s} = %d^\\circ + %d^\\circ + %d^\\circ + %d^\\circ = 360^\\circ$.' % (pA, pB, pC, pD, a, b, c, d)),
        ('Tổng số đo bốn góc của tứ giác $%s%s%s%s$ bằng $180^\\circ$' % (pA, pB, pC, pD),
         'Sai. Tổng số đo bốn góc là $%d^\\circ + %d^\\circ + %d^\\circ + %d^\\circ = 360^\\circ$ (gấp đôi $180^\\circ$).' % (a, b, c, d)),
    )
    p2 = (
        ('\\True Tứ giác $%s%s%s%s$ có đúng $2$ góc nhọn và $2$ góc tù' % (pA, pB, pC, pD),
         'Đúng. Hai góc nhọn là $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$; hai góc tù là $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$.' % (pA, a, pD, d, pB, b, pC, c)),
        ('Tứ giác $%s%s%s%s$ có ít nhất $1$ góc vuông' % (pA, pB, pC, pD),
         'Sai. Không có góc nào trong bốn góc bằng $90^\\circ$.'),
    )
    p3 = (
        ('\\True Góc lớn nhất của tứ giác là $\\widehat{%s}$ và góc nhỏ nhất là $\\widehat{%s}$' % (pB, pA if a <= d else pD),
         'Đúng. Trong bốn số đo $%d^\\circ, %d^\\circ, %d^\\circ, %d^\\circ$, lớn nhất là $%d^\\circ$ ($\\widehat{%s}$) và nhỏ nhất là $%d^\\circ$ ($\\widehat{%s}$).' % (a, b, c, d, b, pB, min(a, d), pA if a <= d else pD)),
        ('Góc $\\widehat{%s}$ là góc lớn nhất trong bốn góc' % pC,
         'Sai. $\\widehat{%s} = %d^\\circ < %d^\\circ = \\widehat{%s}$.' % (pC, c, b, pB)),
    )
    if a == d:
        p4_t = ('Hai góc $\\widehat{%s}$ và $\\widehat{%s}$ có số đo bằng nhau' % (pA, pD),
                'Đúng. Cả hai góc đều bằng $%d^\\circ$.' % a)
        p4_f = ('Góc $\\widehat{%s}$ lớn hơn góc $\\widehat{%s}$' % (pA, pD),
                'Sai. Hai góc đều bằng $%d^\\circ$ nên bằng nhau.' % a)
    else:
        rel_str = ('nhỏ hơn' if a < d else 'lớn hơn')
        wrel_str = ('lớn hơn' if a < d else 'nhỏ hơn')
        p4_t = ('Góc $\\widehat{%s}$ %s góc $\\widehat{%s}$ là $%d^\\circ$' % (pA, rel_str, pD, abs(a - d)),
                'Đúng. Vì $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$.' % (pA, a, pD, d))
        p4_f = ('Góc $\\widehat{%s}$ %s góc $\\widehat{%s}$' % (pA, wrel_str, pD),
                'Sai. Vì $\\widehat{%s} = %d^\\circ$ còn $\\widehat{%s} = %d^\\circ$.' % (pA, a, pD, d))
    p4 = (('\\True ' + p4_t[0], p4_t[1]), p4_f)
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
