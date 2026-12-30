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


def bt_dang13_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    # Rectangle A(top-left), B(bottom-left), C(bottom-right), D(top-right) with diagonals AC and BD
    ask_idx = random.choice([0, 1, 2, 3])
    if ask_idx == 0:
        v, nbrs = pA, (pB, pC, pD)
    elif ask_idx == 1:
        v, nbrs = pB, (pA, pD, pC)
    elif ask_idx == 2:
        v, nbrs = pC, (pB, pA, pD)
    else:
        v, nbrs = pD, (pC, pB, pA)
    n1, n2, n3 = nbrs
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (D) at (4.0,2.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Quan sát hình chữ nhật $%s%s%s%s$ với hai đường chéo như hình vẽ dưới đây. Có tất cả những góc nào có đỉnh là điểm $%s$ (hai cạnh nằm trên các đoạn thẳng có trong hình vẽ)?\\\\\n%s' % (pA, pB, pC, pD, v, tikz))
    da = '$\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (n1, v, n2, n2, v, n3, n1, v, n3)
    ds = [
        '$\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (n1, v, n2, n2, v, n3),
        'Chỉ có một góc là $\\widehat{%s%s%s}$' % (n1, v, n3),
        '$\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (n1, v, n2, v, n2, n3, n1, v, n3),
    ]
    loigiai = ('Từ đỉnh $%s$ có $3$ tia chứa các đoạn thẳng $%s%s, %s%s, %s%s$. Kết hợp từng cặp hai tia ta được $3$ góc có đỉnh $%s$ là $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (v, v, n1, v, n2, v, n3, v, n1, v, n2, n2, v, n3, n1, v, n3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
