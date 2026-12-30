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


def bt_dang10_p1_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    rays = random.choice([('x', 'y', 'z'), ('a', 'b', 'c'), ('m', 'n', 'p')])
    r1, r2, r3 = rays
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.2,0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.4,2.4) node[above right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(0.9,3.2) node[above] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (r1, r2, r3, v)
    noidungcauhoi = ('Quan sát hình vẽ gồm ba tia chung gốc $%s%s, %s%s, %s%s$ dưới đây. Hình vẽ đã cho có tất cả những góc nào?\\\\\n%s' % (v, r1, v, r2, v, r3, tikz))
    da = '$\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (r1, v, r2, r2, v, r3, r1, v, r3)
    ds = [
        '$\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (r1, v, r2, r2, v, r3),
        '$\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (r1, v, r2, r2, v, r3, r1, r2, r3),
        '$\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (r1, v, r2, r1, v, r3),
    ]
    loigiai = ('Ba tia chung gốc $%s%s, %s%s, %s%s$ ghép đôi từng cặp hai tia tạo thành đúng $3$ góc có đỉnh $%s$ là $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (v, r1, v, r2, v, r3, v, r1, v, r2, r2, v, r3, r1, v, r3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
