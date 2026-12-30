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


def bt_dang12_p1_b6_c8_hh6(self):
    v = random.choice(['O', 'A', 'M', 'I'])
    r1, r2 = random.choice([('x', 'y'), ('m', 'n'), ('a', 'b')])
    kind = random.choice(['nhon', 'vuong', 'tu', 'bet'])
    if kind == 'vuong':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt, ->] (O)--(2.8,0) node[right] {$%s$};\n'
            '\\draw[line width=1pt, ->] (O)--(0,2.4) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (0.35,0)--(0.35,0.35)--(0,0.35);\n'
            '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (r2, r1, v)
        da = 'Góc vuông'
        reason = 'có hai cạnh vuông góc với nhau (có kí hiệu góc vuông tại đỉnh $%s$)' % v
    elif kind == 'nhon':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt, ->] (O)--(2.8,0) node[right] {$%s$};\n'
            '\\draw[line width=1pt, ->] (O)--(2.1,1.9) node[above right] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (O)--(0,2.3);\n'
            '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (r2, r1, v)
        da = 'Góc nhọn'
        reason = 'nhỏ hơn góc vuông (tia $%s%s$ nằm trong góc vuông tạo bởi $%s%s$ và tia nét đứt)' % (v, r1, v, r2)
    elif kind == 'tu':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt, ->] (O)--(2.8,0) node[right] {$%s$};\n'
            '\\draw[line width=1pt, ->] (O)--(-1.5,2.0) node[above left] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (O)--(0,2.3);\n'
            '\\fill (O) circle (1pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (r2, r1, v)
        da = 'Góc tù'
        reason = 'lớn hơn góc vuông và nhỏ hơn góc bẹt'
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt, ->] (O)--(-2.6,0) node[left] {$%s$};\n'
            '\\draw[line width=1pt, ->] (O)--(2.6,0) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0.4,0) arc (0:180:0.4);\n'
            '\\fill (O) circle (1pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (r1, r2, v)
        da = 'Góc bẹt'
        reason = 'có hai cạnh $%s%s$ và $%s%s$ là hai tia đối nhau' % (v, r1, v, r2)
    ds = [lb for lb in ['Góc nhọn', 'Góc vuông', 'Góc tù', 'Góc bẹt'] if lb != da]
    noidungcauhoi = ('Quan sát hình vẽ dưới đây, góc $\\widehat{%s%s%s}$ là loại góc nào?\\\\\n%s' % (r1, v, r2, tikz))
    loigiai = ('Quan sát hình vẽ, góc $\\widehat{%s%s%s}$ %s nên là %s.' % (r1, v, r2, reason, da.lower()))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
