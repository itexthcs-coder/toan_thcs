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


def bt_dang14_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'P', 'Q'], 6)
    pA, pB, pC, pD, pP, pQ = pts
    # Quadrilateral ABCD, P inside ABC and ADC (along diagonal AC / middle), Q inside BCD only? Wait:
    # Let A(0,2.4), B(0,0), C(4.2,0), D(3.4,2.8). Diagonals AC and BD.
    # Let P(2.0,1.2) inside both triangles ABC and ADC (and inside all 4 angles at A,B,C,D).
    # Let Q(2.9,2.1) inside triangle ADC (not in triangle ABC, on wrong side of AC).
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (3.6,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (1.9,1.0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (2.6,2.1) circle (1.2pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pP, pQ)
    noidungcauhoi = ('Quan sát tứ giác $%s%s%s%s$ với đường chéo $%s%s$ và hai điểm $%s, %s$ (trong đó $%s$ nằm hẳn bên trong tam giác $%s%s%s$, còn $%s$ nằm hẳn bên trong tam giác $%s%s%s$) như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pC, pD, pA, pC, pP, pQ, pP, pA, pB, pC, pQ, pA, pD, pC, tikz))
    pair1 = (
        ('\\True Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$ và cũng nằm trong góc $\\widehat{%s%s%s}$' % (pP, pA, pB, pC, pB, pA, pD),
         'Đúng. Vì $%s$ nằm bên trong tam giác $%s%s%s$ nên $%s$ nằm trong góc $\\widehat{%s%s%s}$; đồng thời $%s$ nằm trong tứ giác $%s%s%s%s$ nên cũng nằm trong góc $\\widehat{%s%s%s}$.' % (pP, pA, pB, pC, pP, pA, pB, pC, pP, pA, pB, pC, pD, pB, pA, pD)),
        ('Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$' % (pP, pA, pD, pC),
         'Sai. $%s$ nằm về phía tam giác $%s%s%s$ so với đường chéo $%s%s$ nên nằm trong góc $\\widehat{%s%s%s}$, nhưng kiểm tra kĩ $%s$ cũng nằm giữa hai tia $%s%s, %s%s$!' % (pP, pA, pB, pC, pA, pC, pA, pB, pC, pP, pD, pA, pD, pC)),
    )
    # Wait: P IS inside angle ADC too! Look at the geometry: D is top-right, DA and DC frame the whole convex quadrilateral!
    # So pick a genuinely FALSE distractor: "Điểm P nằm trong góc CAD"!
    pair1 = (
        ('\\True Điểm $%s$ là điểm trong của góc $\\widehat{%s%s%s}$ và góc $\\widehat{%s%s%s}$' % (pP, pA, pB, pC, pB, pA, pC),
         'Đúng. Vì $%s$ nằm bên trong tam giác $%s%s%s$ nên $%s$ nằm trong cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$.' % (pP, pA, pB, pC, pP, pB, pA, pC, pA, pB, pC, pB, pC, pA)),
        ('Điểm $%s$ là điểm trong của góc $\\widehat{%s%s%s}$' % (pP, pC, pA, pD),
         'Sai. Điểm $%s$ nằm về phía đối diện với $%s$ qua cạnh $%s%s$ nên nằm bên ngoài góc $\\widehat{%s%s%s}$.' % (pP, pD, pA, pC, pC, pA, pD)),
    )
    pair2 = (
        ('\\True Điểm $%s$ là điểm trong của cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pQ, pC, pA, pD, pA, pD, pC, pD, pC, pA),
         'Đúng. Vì $%s$ nằm hoàn toàn bên trong tam giác $%s%s%s$ nên là điểm trong của cả ba góc của tam giác đó.' % (pQ, pA, pD, pC)),
        ('Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$' % (pQ, pB, pA, pC),
         'Sai. Điểm $%s$ nằm khác phía với $%s$ đối với cạnh $%s%s$ nên nằm bên ngoài góc $\\widehat{%s%s%s}$.' % (pQ, pB, pA, pC, pB, pA, pC)),
    )
    pair3 = (
        ('\\True Hai điểm $%s$ và $%s$ đều nằm trong góc $\\widehat{%s%s%s}$' % (pP, pQ, pB, pA, pD),
         'Đúng. Cả $%s$ và $%s$ đều nằm trong phần giới hạn bởi hai tia $%s%s$ và $%s%s$ (nên đều nằm trong $\\widehat{%s%s%s}$).' % (pP, pQ, pA, pB, pA, pD, pB, pA, pD)),
        ('Cả hai điểm $%s$ và $%s$ đều nằm trong góc $\\widehat{%s%s%s}$' % (pP, pQ, pC, pA, pD),
         'Sai. Chỉ có điểm $%s$ nằm trong $\\widehat{%s%s%s}$, còn $%s$ nằm ngoài $\\widehat{%s%s%s}$.' % (pQ, pC, pA, pD, pP, pC, pA, pD)),
    )
    pair4 = (
        ('\\True Có tất cả $3$ góc có đỉnh $%s$ trên hình vẽ là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pA, pB, pA, pC, pC, pA, pD, pB, pA, pD),
         'Đúng. Từ đỉnh $%s$ có $3$ tia $%s%s, %s%s, %s%s$ tạo thành $3$ góc đỉnh $%s$.' % (pA, pA, pB, pA, pC, pA, pD, pA)),
        ('Chỉ có $2$ góc đỉnh $%s$ trên hình vẽ là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pC, pB, pC, pA, pA, pC, pD),
         'Sai. Tại đỉnh $%s$ có $3$ đoạn thẳng nên có $3$ góc là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pC, pB, pC, pA, pA, pC, pD, pB, pC, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
