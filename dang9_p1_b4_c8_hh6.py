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
def bt_dang9_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P', 'Q'], 5)
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.6cm, line width=0.5pt] (0,0) grid (3.6,3.6);\n'
        '\\coordinate (A) at (0.6,3.0);\n'
        '\\coordinate (D) at (3.0,3.0);\n'
        '\\coordinate (B) at (0.6,0.6);\n'
        '\\coordinate (C) at (3.0,0.6);\n'
        '\\coordinate (E) at (1.8,1.8);\n'
        '\\draw[line width=1.1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[below right] {$%s$};\n'
        '\\fill (E) circle (1.2pt) node[right=3pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pD, pB, pC, pE)
    noidungcauhoi = ('Quan sát hình vẽ trên lưới ô vuông dưới đây. Điểm $%s$ là trung điểm của những đoạn thẳng nào có hai đầu mút là các đỉnh đã cho?\\\\\n%s' % (pE, tikz))
    da = 'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$' % (pA, pC, pB, pD)
    ds = [
        'Chỉ có đoạn thẳng $%s%s$' % (pA, pC),
        'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$' % (pA, pB, pC, pD),
        'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$' % (pA, pD, pB, pC),
    ]
    loigiai = ('Trên lưới ô vuông $4 \\times 4$ (khung hình chữ nhật/vuông $%s%s%s%s$), giao điểm $%s$ chia mỗi đường chéo $%s%s$ và $%s%s$ thành hai phần bằng nhau ($%s%s = %s%s$ và $%s%s = %s%s$). Vậy $%s$ là trung điểm của cả hai đoạn thẳng $%s%s$ và $%s%s$.' % (pA, pB, pC, pD, pE, pA, pC, pB, pD, pE, pA, pE, pC, pE, pB, pE, pD, pE, pA, pC, pB, pD))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
