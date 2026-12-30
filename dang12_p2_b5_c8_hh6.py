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


def bt_dang12_p2_b5_c8_hh6(self):
    # Triangle ABC with 2 division points H, M on BC (Bai 8.29 SGK expanded)
    pts = random.sample(['A', 'B', 'C', 'H', 'M'], 5)
    pA, pB, pH, pM, pC = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,2.6);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (1.5,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (C) at (4.8,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(H);\n'
        '\\draw[line width=1pt] (A)--(M);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pH, pM, pC)
    noidungcauhoi = ('Quan sát tam giác $%s%s%s$ có hai điểm $%s, %s$ theo thứ tự nằm giữa $%s$ và $%s$ (như hình vẽ):\\\\\n%s' % (pA, pB, pC, pH, pM, pB, pC, tikz))
    pair1 = (
        ('\\True Có tất cả $6$ góc có đỉnh là điểm $%s$' % pA,
         'Đúng. Từ đỉnh $%s$ có $4$ tia $%s%s, %s%s, %s%s, %s%s$ nên có $\\dfrac{4 \\cdot 3}{2} = 6$ (góc).' % (pA, pA, pB, pA, pH, pA, pM, pA, pC)),
        ('Chỉ có $3$ góc có đỉnh là điểm $%s$' % pA,
         'Sai. $4$ tia xuất phát từ đỉnh $%s$ tạo thành $\\dfrac{4 \\cdot 3}{2} = 6$ góc.' % pA),
    )
    pair2 = (
        ('\\True Kể cả góc bẹt, số góc có đỉnh $%s$ bằng $3$ và số góc có đỉnh $%s$ cũng bằng $3$' % (pH, pM),
         'Đúng. Tại $%s$ có $3$ tia $%s%s, %s%s, %s%s$ tạo $3$ góc (trong đó $\\widehat{%s%s%s}$ là góc bẹt); tương tự tại $%s$ cũng có $3$ góc.' % (pH, pH, pB, pH, pA, pH, pC, pB, pH, pC, pM)),
        ('Tại điểm $%s$ chỉ có $2$ góc là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pH, pB, pH, pA, pA, pH, pC),
         'Sai. Tại $%s$ còn có góc bẹt $\\widehat{%s%s%s}$.' % (pH, pB, pH, pC)),
    )
    pair3 = (
        ('\\True Các điểm $%s$ và $%s$ đều là điểm trong của góc $\\widehat{%s%s%s}$' % (pH, pM, pB, pA, pC),
         'Đúng. Cả $%s$ và $%s$ đều nằm giữa hai điểm $%s, %s$ thuộc hai cạnh góc $\\widehat{%s%s%s}$ nên đều nằm trong góc $\\widehat{%s%s%s}$.' % (pH, pM, pB, pC, pB, pA, pC, pB, pA, pC)),
        ('Điểm $%s$ là điểm trong của góc $\\widehat{%s%s%s}$' % (pH, pH, pA, pC),
         'Sai. Điểm $%s$ nằm trên cạnh $%s%s$ của góc $\\widehat{%s%s%s}$ nên không phải điểm trong.' % (pH, pA, pH, pH, pA, pC)),
    )
    pair4 = (
        ('\\True Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là hai tên gọi của cùng một góc đỉnh $%s$' % (pA, pB, pH, pA, pB, pC, pB),
         'Đúng. Vì tia $%s%s$ trùng với tia $%s%s$ (và trùng $%s%s$) nên $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là cùng một góc.' % (pB, pH, pB, pC, pB, pM, pA, pB, pH, pA, pB, pC)),
        ('Kể cả góc bẹt, trên toàn hình vẽ có $1$ góc bẹt duy nhất tại $%s$ và $%s$' % (pH, pM),
         'Sai. Tại $%s$ có $1$ góc bẹt ($\\widehat{%s%s%s}$) và tại $%s$ cũng có $1$ góc bẹt ($\\widehat{%s%s%s}$), tổng cộng có $2$ góc bẹt.' % (pH, pB, pH, pC, pM, pB, pM, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
