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
def bt_dang4_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N'], 2)
    pA, pB = pts
    mode = random.choice(['ruler', 'zero_dist'])
    if mode == 'ruler':
        length_cm = random.choice([2, 3, 4, 5])
        if length_cm == 2:
            seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(2.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (2.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (2.5,1.2)--(2.5,0.8);\n' % (pA, pB)
        elif length_cm == 3:
            seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(3.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (3.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (3.5,1.2)--(3.5,0.8);\n' % (pA, pB)
        elif length_cm == 4:
            seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(4.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (4.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (4.5,1.2)--(4.5,0.8);\n' % (pA, pB)
        else:
            seg_cmd = '\\draw[line width=1.4pt] (0.5,1.2)--(5.5,1.2);\n\\fill (0.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\fill (5.5,1.2) circle (1.2pt) node[above] {$%s$};\n\\draw[line width=0.7pt, dashed] (0.5,1.2)--(0.5,0.8);\n\\draw[line width=0.7pt, dashed] (5.5,1.2)--(5.5,0.8);\n' % (pA, pB)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0)--(6.2,0)--(6.2,0.8)--(0,0.8)--cycle;\n'
            '\\foreach \\x in {0,1,2,3,4,5} {\n'
            '  \\draw[line width=0.8pt] (0.5+\\x,0.8)--(0.5+\\x,0.52);\n'
            '  \\node[below] at (0.5+\\x,0.52) {\\x};\n'
            '}\n'
            '\\node[below] at (5.85,0.52) {cm};\n'
            + seg_cmd +
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = ('Quan sát hình vẽ đo độ dài đoạn thẳng $%s%s$ bằng thước thẳng chia vạch xăng-ti-mét dưới đây. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?\\\\\n%s' % (pA, pB, pA, pB, tikz))
        da = '$%d\\text{ cm}$' % length_cm
        ds_vals = [v for v in [1, 2, 3, 4, 5, 6] if v != length_cm][:3]
        ds = ['$%d\\text{ cm}$' % v for v in ds_vals]
        loigiai = ('Điểm $%s$ đặt trùng với vạch $0\\text{ cm}$, điểm $%s$ trùng với vạch $%d\\text{ cm}$ trên thước nên đoạn thẳng $%s%s$ dài $%d\\text{ cm}$.' % (pA, pB, length_cm, pA, pB, length_cm))
    else:
        noidungcauhoi = ('Khoảng cách giữa hai điểm trùng nhau $%s$ và $%s$ (khi hai điểm $%s$ và $%s$ trùng nhau) theo quy ước bằng bao nhiêu?' % (pA, pB, pA, pB))
        da = '$0$ (đơn vị)'
        ds = ['$1$ (đơn vị)', '$2$ (đơn vị)', 'Không xác định được']
        loigiai = ('Theo quy ước trong bài học, khoảng cách giữa hai điểm trùng nhau bằng $0$ (đơn vị).')
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
