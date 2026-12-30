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
def bt_dang5_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    a = random.choice([3, 4, 5])
    b = a + random.choice([2, 3, 4])
    perim = 2 * (a + b)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,1.2);\n'
        '\\coordinate (B) at (2.0,2.3);\n'
        '\\coordinate (C) at (4.6,1.2);\n'
        '\\coordinate (D) at (2.0,0.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (1.13,1.84)--(1.27,1.66);\n'
        '\\draw[line width=0.9pt] (1.13,0.56)--(1.27,0.74);\n'
        '\\draw[line width=0.9pt] (3.22,1.86)--(3.32,1.68);\n'
        '\\draw[line width=0.9pt] (3.30,1.82)--(3.40,1.64);\n'
        '\\draw[line width=0.9pt] (3.22,0.54)--(3.32,0.72);\n'
        '\\draw[line width=0.9pt] (3.30,0.58)--(3.40,0.76);\n'
        '\\fill (A) circle (1pt) node[left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Quan sát tứ giác $%s%s%s%s$ với các kí hiệu đánh dấu độ dài bằng nhau như hình vẽ dưới đây. Biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$:\\\\\n%s' % (pA, pB, pC, pD, pA, pB, a, pB, pC, b, tikz))
    pair1 = (
        ('\\True $%s%s = %s%s = %d\\text{ cm}$' % (pA, pD, pA, pB, a),
         'Đúng. Trên hình vẽ, hai đoạn thẳng $%s%s$ và $%s%s$ có cùng một gạch đánh dấu nên $%s%s = %s%s = %d\\text{ cm}$.' % (pA, pD, pA, pB, pA, pD, pA, pB, a)),
        ('$%s%s = %s%s = %d\\text{ cm}$' % (pA, pD, pB, pC, b),
         'Sai. Đoạn thẳng $%s%s$ được đánh dấu một gạch (bằng $%s%s = %d\\text{ cm}$), còn $%s%s$ đánh dấu hai gạch (bằng $%d\\text{ cm}$).' % (pA, pD, pA, pB, a, pB, pC, b)),
    )
    pair2 = (
        ('\\True $%s%s = %d\\text{ cm}$ và $%s%s < %s%s$' % (pC, pD, b, pA, pD, pC, pD),
         'Đúng. Vì $%s%s$ và $%s%s$ đều được đánh dấu hai gạch nên $%s%s = %s%s = %d\\text{ cm}$, và $%d < %d$ nên $%s%s < %s%s$.' % (pC, pD, pB, pC, pC, pD, pB, pC, b, a, b, pA, pD, pC, pD)),
        ('$%s%s > %s%s$' % (pA, pB, pC, pD),
         'Sai. Ta có $%s%s = %d\\text{ cm}$ và $%s%s = %s%s = %d\\text{ cm}$, nên $%s%s < %s%s$.' % (pA, pB, a, pC, pD, pB, pC, b, pA, pB, pC, pD)),
    )
    pair3 = (
        ('\\True Tổng độ dài bốn cạnh của tứ giác $%s%s%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, pC, pD, perim),
         'Đúng. Tổng độ dài bốn cạnh là: $%s%s + %s%s + %s%s + %s%s = %d + %d + %d + %d = %d\\text{ (cm)}$.' % (pA, pB, pB, pC, pC, pD, pD, pA, a, b, b, a, perim)),
        ('Tổng độ dài bốn cạnh của tứ giác $%s%s%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, pC, pD, a + b),
         'Sai. $%d + %d = %d\\text{ cm}$ mới chỉ là tổng hai cạnh $%s%s + %s%s$; tổng cả bốn cạnh là $2 \\cdot (%d + %d) = %d\\text{ (cm)}$.' % (a, b, a + b, pA, pB, pB, pC, a, b, perim)),
    )
    pair4 = (
        ('\\True Hiệu độ dài $%s%s - %s%s$ bằng $%d\\text{ cm}$' % (pC, pD, pA, pD, b - a),
         'Đúng. Ta có $%s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pC, pD, pA, pD, b, a, b - a)),
        ('Nếu nối hai đỉnh $%s$ và $%s$ thì điểm $%s$ luôn thuộc đoạn thẳng $%s%s$' % (pA, pC, pB, pA, pC),
         'Sai. Bốn điểm $%s, %s, %s, %s$ là bốn đỉnh của tứ giác (ba điểm $%s, %s, %s$ không thẳng hàng) nên $%s$ không thuộc đoạn thẳng $%s%s$.' % (pA, pB, pC, pD, pA, pB, pC, pB, pA, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
