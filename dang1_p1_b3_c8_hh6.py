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
def bt_dang1_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    pA, pC, pB, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,0);\n'
        '\\coordinate (C) at (2.3,0);\n'
        '\\coordinate (B) at (3.6,0);\n'
        '\\coordinate (D) at (5.0,0);\n'
        '\\draw[line width=1pt, dashed] (0,0)--(6.0,0);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pC, pB, pD)
    mode = random.choice(['belongs', 'endpoints', 'definition'])
    if mode == 'belongs':
        noidungcauhoi = ('Quan sát bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự như hình vẽ dưới đây. Điểm nào không thuộc đoạn thẳng $%s%s$?\\\\\n%s' % (pA, pC, pB, pD, pA, pB, tikz))
        da = 'Điểm $%s$' % pD
        ds = ['Điểm $%s$' % pA, 'Điểm $%s$' % pB, 'Điểm $%s$' % pC]
        loigiai = ('Đoạn thẳng $%s%s$ gồm hai đầu mút $%s, %s$ và tất cả các điểm nằm giữa $%s$ và $%s$ (trong đó có điểm $%s$). Điểm $%s$ không nằm giữa $%s$ và $%s$ (cũng không trùng $%s$ hay $%s$) nên điểm $%s$ không thuộc đoạn thẳng $%s%s$.' % (pA, pB, pA, pB, pA, pB, pC, pD, pA, pB, pA, pB, pD, pA, pB))
    elif mode == 'endpoints':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Hai đầu mút của đoạn thẳng $%s%s$ là hai điểm nào?\\\\\n%s' % (pA, pB, tikz))
        da = 'Điểm $%s$ và điểm $%s$' % (pA, pB)
        ds = [
            'Điểm $%s$ và điểm $%s$' % (pA, pC),
            'Điểm $%s$ và điểm $%s$' % (pC, pB),
            'Điểm $%s$ và điểm $%s$' % (pA, pD),
        ]
        loigiai = ('Hai đầu mút (mút) của đoạn thẳng $%s%s$ chính là hai điểm $%s$ và $%s$.' % (pA, pB, pA, pB))
    else:
        noidungcauhoi = ('Phát biểu nào sau đây đúng về đoạn thẳng $%s%s$?' % (pA, pB))
        da = 'Là hình gồm hai điểm $%s, %s$ và tất cả các điểm nằm giữa $%s$ và $%s$' % (pA, pB, pA, pB)
        ds = [
            'Là hình chỉ gồm đúng hai điểm $%s$ và $%s$' % (pA, pB),
            'Là hình gồm điểm $%s$ và một phần đường thẳng bị chia ra bởi $%s$' % (pA, pA),
            'Là hình gồm hai điểm $%s, %s$ và tất cả các điểm nằm khác phía với $%s$ đối với $%s$' % (pA, pB, pB, pA),
        ]
        loigiai = ('Theo định nghĩa, đoạn thẳng $%s%s$ (hay $%s%s$) là hình gồm hai điểm $%s, %s$ cùng với tất cả các điểm nằm giữa $%s$ và $%s$.' % (pA, pB, pB, pA, pA, pB, pA, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
