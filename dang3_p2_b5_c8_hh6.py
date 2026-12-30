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


def bt_dang3_p2_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    rays = random.choice([('x', 'y', 'z'), ('a', 'b', 'c'), ('m', 'n', 'p')])
    r1, r2, r3 = rays
    pA, pB = random.sample(['A', 'B', 'K', 'Q'], 2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.3,0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.4,2.2) node[above right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(1.0,3.1) node[above] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (2.1,1.36) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (0.4,2.2) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (r1, r2, r3, v, pA, pB)
    noidungcauhoi = ('Quan sát hình vẽ gồm ba tia chung gốc $%s%s, %s%s, %s%s$ và hai điểm $%s, %s$ (với $%s$ thuộc tia $%s%s$ khác $%s$, $%s$ nằm ngoài cả ba góc trên hình) dưới đây:\\\\\n%s' % (v, r1, v, r2, v, r3, pA, pB, pA, v, r2, v, pB, tikz))
    pair1 = (
        ('\\True Trong hình vẽ có tất cả $3$ góc có đỉnh $%s$ là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (v, r1, v, r2, r2, v, r3, r1, v, r3),
         'Đúng. Ba tia chung gốc $%s$ ghép đôi tạo thành $3$ góc là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (v, r1, v, r2, r2, v, r3, r1, v, r3)),
        ('Trong hình vẽ chỉ có $2$ góc đỉnh $%s$ là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (v, r1, v, r2, r2, v, r3),
         'Sai. Còn thiếu góc lớn $\\widehat{%s%s%s}$ tạo bởi hai tia $%s%s$ và $%s%s$.' % (r1, v, r3, v, r1, v, r3)),
    )
    pair2 = (
        ('\\True Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có chung đỉnh $%s$ và chung một cạnh là tia $%s%s$' % (r1, v, r2, r2, v, r3, v, v, r2),
         'Đúng. Cả hai góc đều có đỉnh $%s$ và tia $%s%s$ là một cạnh của mỗi góc.' % (v, v, r2)),
        ('Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ không có cạnh nào chung' % (r1, v, r2, r1, v, r3),
         'Sai. Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có cạnh chung là tia $%s%s$.' % (r1, v, r2, r1, v, r3, v, r1)),
    )
    pair3 = (
        ('\\True Điểm $%s$ là điểm trong của góc $%s%s%s$, nhưng không phải là điểm trong của góc $%s%s%s$' % (pA, r1, v, r3, r1, v, r2),
         'Đúng. Điểm $%s$ nằm trên tia $%s%s$ nên nằm bên trong góc $\\widehat{%s%s%s}$, nhưng vì nằm trên cạnh $%s%s$ của góc $\\widehat{%s%s%s}$ nên không là điểm trong của $\\widehat{%s%s%s}$.' % (pA, v, r2, r1, v, r3, v, r2, r1, v, r2, r1, v, r2)),
        ('Điểm $%s$ vừa là điểm trong của góc $%s%s%s$, vừa là điểm trong của góc $%s%s%s$' % (pA, r1, v, r2, r2, v, r3),
         'Sai. Điểm $%s$ nằm trên cạnh chung $%s%s$ của cả hai góc đó nên không phải điểm trong của bất kì góc nào trong hai góc ấy.' % (pA, v, r2)),
    )
    pair4 = (
        ('\\True Điểm $%s$ không phải là điểm trong của bất kì góc nào có đỉnh $%s$ trên hình vẽ' % (pB, v),
         'Đúng. Điểm $%s$ nằm bên ngoài vùng giới hạn bởi hai tia $%s%s, %s%s$ nên nằm ngoài cả ba góc trên hình.' % (pB, v, r1, v, r3)),
        ('Hình vẽ có một góc bẹt là góc $\\widehat{%s%s%s}$' % (r1, v, r3),
         'Sai. Hai tia $%s%s$ và $%s%s$ không đối nhau nên $\\widehat{%s%s%s}$ không phải góc bẹt.' % (v, r1, v, r3, r1, v, r3)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
