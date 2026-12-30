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


def bt_dang4_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'P', 'Q'], 2)
    pA, pB = pts
    v = random.choice(['O', 'M', 'I'])
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (X) at (4.2,0);\n'
        '\\coordinate (Y) at (3.2,2.6);\n'
        '\\draw[line width=1pt, ->] (O)--(X);\n'
        '\\draw[line width=1pt, ->] (O)--(Y);\n'
        '\\draw[line width=1pt] (0.55,0) arc (0:39:0.55);\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (2.6,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (2.0,1.62) circle (1pt) node[above left] {$%s$};\n'
        '\\node[right] at (X) {$%s$};\n'
        '\\node[above right] at (Y) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v, pA, pB, r1, r2)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết điểm $%s$ thuộc tia $%s%s$ (khác $%s$) và điểm $%s$ thuộc tia $%s%s$ (khác $%s$). Cách kí hiệu nào sau đây \\textbf{không} phải là tên gọi của góc $%s%s%s$?\\\\\n%s' % (pA, v, r1, v, pB, v, r2, v, r1, v, r2, tikz))
    da = '$\\widehat{%s%s%s}$' % (v, pA, pB)
    ds = [
        '$\\widehat{%s%s%s}$' % (pA, v, pB),
        '$\\widehat{%s%s%s}$' % (pB, v, pA),
        '$\\widehat{%s%s%s}$' % (r2, v, r1),
    ]
    loigiai = ('Góc $%s%s%s$ có đỉnh $%s$ và hai cạnh là tia $%s%s$ (hay $%s%s$) và tia $%s%s$ (hay $%s%s$), nên có các cách viết $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$. Kí hiệu $\\widehat{%s%s%s}$ có đỉnh là $%s$, không phải góc đã cho.' % (r1, v, r2, v, v, r1, v, pA, v, r2, v, pB, r1, v, r2, r2, v, r1, pA, v, pB, pB, v, pA, v, pA, pB, pA))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
