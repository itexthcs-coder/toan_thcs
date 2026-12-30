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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang14_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'H', 'M', 'K'], 5)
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
    ask_type = random.choice(['A', 'M'])
    if ask_type == 'A':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Có tất cả bao nhiêu góc có đỉnh là điểm $%s$ (với hai cạnh chứa các đoạn thẳng xuất phát từ $%s$)?\\\\\n%s' % (pA, pA, tikz))
        ans = 6
        ds = ['$3$ góc', '$4$ góc', '$5$ góc']
        da = '$6$ góc'
        loigiai = ('Từ đỉnh $%s$ có $4$ tia là $%s%s, %s%s, %s%s, %s%s$. Số góc có đỉnh $%s$ là $\\dfrac{4 \\cdot 3}{2} = 6$ (góc gồm $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$).' % (pA, pA, pB, pA, pH, pA, pM, pA, pC, pA, pB, pA, pH, pH, pA, pM, pM, pA, pC, pB, pA, pM, pH, pA, pC, pB, pA, pC))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây (biết $%s, %s, %s, %s$ thẳng hàng). Kể cả góc bẹt, có tất cả bao nhiêu góc có đỉnh là điểm $%s$?\\\\\n%s' % (pB, pH, pM, pC, pM, tikz))
        ans = 3
        da = '$3$ góc'
        ds = ['$2$ góc', '$4$ góc', '$1$ góc']
        loigiai = ('Từ đỉnh $%s$ có $3$ tia phân biệt là $%s%s$ (chứa $%s$), $%s%s$ và $%s%s$. Hai tia đối nhau $%s%s, %s%s$ tạo $1$ góc bẹt, cùng với $2$ góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, nên có tất cả $3$ góc có đỉnh $%s$.' % (pM, pM, pB, pH, pM, pA, pM, pC, pM, pB, pM, pC, pB, pM, pA, pA, pM, pC, pM))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
