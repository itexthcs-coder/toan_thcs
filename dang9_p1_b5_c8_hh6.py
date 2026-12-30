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


def bt_dang9_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F'], 5)
    p1, p2, p3, p4, p5 = pts
    mode = random.choice([2, 3])
    if mode == 2:
        # 2 points inside (p2, p3), 1 outside (p1), 2 on sides (p4, p5)
        coords = (
            '\\fill (0.9,2.1) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (2.2,0.8) circle (1.2pt) node[above] {$%s$};\n'
            '\\fill (3.2,0.6) circle (1.2pt) node[right] {$%s$};\n'
            '\\fill (2.4,0) circle (1.2pt) node[below] {$%s$};\n'
            '\\fill (1.9,1.9) circle (1.2pt) node[above left] {$%s$};\n'
        ) % (p1, p2, p3, p4, p5)
        ans = 2
        inside_str = '$%s$ và $%s$' % (p2, p3)
    else:
        # 3 points inside (p2, p3, p5), 1 outside (p1), 1 on side (p4)
        coords = (
            '\\fill (0.9,2.1) circle (1.2pt) node[above left] {$%s$};\n'
            '\\fill (2.2,0.8) circle (1.2pt) node[above] {$%s$};\n'
            '\\fill (3.3,0.6) circle (1.2pt) node[right] {$%s$};\n'
            '\\fill (2.5,0) circle (1.2pt) node[below] {$%s$};\n'
            '\\fill (2.6,1.6) circle (1.2pt) node[above] {$%s$};\n'
        ) % (p1, p2, p3, p4, p5)
        ans = 3
        inside_str = '$%s, %s$ và $%s$' % (p2, p3, p5)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (M) at (3.2,3.2);\n'
        '\\coordinate (N) at (4.5,0);\n'
        '\\draw[line width=1pt, ->] (O)--(M);\n'
        '\\draw[line width=1pt, ->] (O)--(N);\n'
        '%s'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\node[above right] at (M) {$m$};\n'
        '\\node[right] at (N) {$n$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % coords
    noidungcauhoi = ('Quan sát hình vẽ góc $mOn$ dưới đây. Trong các điểm $%s, %s, %s, %s, %s$, có bao nhiêu điểm là điểm trong của góc $mOn$?\\\\\n%s' % (p1, p2, p3, p4, p5, tikz))
    da = '$%d$ điểm' % ans
    ds = [
        '$%d$ điểm' % v for v in [1, 2, 3, 4, 5] if v != ans
    ][:3]
    loigiai = ('Các điểm nằm bên trong góc $mOn$ (không kể các điểm nằm trên hai tia $Om, On$ và các điểm bên ngoài góc) gồm: %s. Vậy có tất cả $%d$ điểm.' % (inside_str, ans))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
