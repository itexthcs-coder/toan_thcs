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


def bt_dang18_p1_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'Q')])
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (0,2.4);\n'
        '\\coordinate (C) at (2.2,2.4);\n'
        '\\coordinate (D) at (4.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (0.28,0)--(0.28,0.28)--(0,0.28);\n'
        '\\draw[line width=1pt] (0.28,2.4)--(0.28,2.12)--(0,2.12);\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    ask = random.choice(['vuong', 'tu', 'nhon'])
    if ask == 'vuong':
        noidungcauhoi = ('Quan sát tứ giác $%s%s%s%s$ trong hình vẽ dưới đây. Có bao nhiêu góc của tứ giác là góc vuông?\\\\\n%s' % (pA, pB, pC, pD, tikz))
        da = '$2$ góc (tại đỉnh $%s$ và đỉnh $%s$)' % (pA, pB)
        ds = [
            '$1$ góc (chỉ tại đỉnh $%s$)' % pA,
            '$3$ góc (tại các đỉnh $%s, %s, %s$)' % (pA, pB, pC),
            '$4$ góc',
        ]
        loigiai = ('Quan sát kí hiệu góc vuông trên hình vẽ, tứ giác $%s%s%s%s$ có $2$ góc vuông tại đỉnh $%s$ và $%s$ (góc tại $%s$ là góc tù, góc tại $%s$ là góc nhọn).' % (pA, pB, pC, pD, pA, pB, pC, pD))
    elif ask == 'tu':
        noidungcauhoi = ('Quan sát tứ giác $%s%s%s%s$ có hai góc vuông tại $%s, %s$ như hình vẽ dưới đây. Góc nào của tứ giác là góc tù?\\\\\n%s' % (pA, pB, pC, pD, pA, pB, tikz))
        da = '$\\widehat{%s%s%s}$' % (pB, pC, pD)
        ds = [
            '$\\widehat{%s%s%s}$' % (pC, pD, pA),
            '$\\widehat{%s%s%s}$' % (pD, pA, pB),
            '$\\widehat{%s%s%s}$' % (pA, pB, pC),
        ]
        loigiai = ('Trên hình vẽ, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là góc vuông, $\\widehat{%s%s%s}$ nhỏ hơn góc vuông (góc nhọn), còn $\\widehat{%s%s%s}$ lớn hơn góc vuông và nhỏ hơn góc bẹt nên là góc tù.' % (pD, pA, pB, pA, pB, pC, pC, pD, pA, pB, pC, pD))
    else:
        noidungcauhoi = ('Quan sát tứ giác $%s%s%s%s$ có hai góc vuông tại $%s, %s$ như hình vẽ dưới đây. Góc nào của tứ giác là góc nhọn?\\\\\n%s' % (pA, pB, pC, pD, pA, pB, tikz))
        da = '$\\widehat{%s%s%s}$' % (pC, pD, pA)
        ds = [
            '$\\widehat{%s%s%s}$' % (pB, pC, pD),
            '$\\widehat{%s%s%s}$' % (pD, pA, pB),
            '$\\widehat{%s%s%s}$' % (pA, pB, pC),
        ]
        loigiai = ('Trên hình vẽ, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là góc vuông, $\\widehat{%s%s%s}$ là góc tù, còn $\\widehat{%s%s%s}$ nhỏ hơn góc vuông nên là góc nhọn.' % (pD, pA, pB, pA, pB, pC, pB, pC, pD, pC, pD, pA))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
