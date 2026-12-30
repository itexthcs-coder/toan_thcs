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
def bt_dang2_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    cfg = random.choice([1, 2])
    if cfg == 1:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.5,2.4);\n'
            '\\coordinate (B) at (0.6,0.4);\n'
            '\\coordinate (C) at (3.6,1.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\fill (C) circle (1pt) node[right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pC)
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Có tất cả bao nhiêu đoạn thẳng được vẽ trên hình?\\\\\n%s' % tikz)
        da = '$3$ đoạn thẳng ($%s%s, %s%s, %s%s$)' % (pA, pB, pB, pC, pC, pA)
        ds = [
            '$2$ đoạn thẳng ($%s%s, %s%s$)' % (pA, pB, pB, pC),
            '$4$ đoạn thẳng ($%s%s, %s%s, %s%s, %s%s$)' % (pA, pB, pB, pC, pC, pA, pA, pC),
            '$6$ đoạn thẳng ($%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$)' % (pA, pB, pB, pA, pB, pC, pC, pB, pC, pA, pA, pC),
        ]
        loigiai = ('Hình vẽ là tam giác $%s%s%s$ gồm $3$ đoạn thẳng phân biệt là $%s%s, %s%s, %s%s$ (chú ý $%s%s$ và $%s%s$ chỉ là một đoạn thẳng).' % (pA, pB, pC, pA, pB, pB, pC, pC, pA, pA, pB, pB, pA))
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.8,2.5);\n'
            '\\coordinate (B) at (0.5,0.5);\n'
            '\\coordinate (C) at (3.8,0.5);\n'
            '\\coordinate (D) at (2.1,0.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (D) circle (1pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pC, pD)
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, trong đó điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Có tất cả bao nhiêu đoạn thẳng có hai đầu mút là hai trong bốn điểm đã cho trên hình?\\\\\n%s' % (pD, pB, pC, tikz))
        da = '$6$ đoạn thẳng'
        ds = ['$4$ đoạn thẳng', '$5$ đoạn thẳng', '$3$ đoạn thẳng']
        loigiai = ('Các đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, %s, %s, %s$ gồm: $%s%s, %s%s, %s%s$ (trên cạnh dưới), $%s%s, %s%s, %s%s$. Tổng cộng có $6$ đoạn thẳng phân biệt.' % (pA, pB, pC, pD, pB, pD, pD, pC, pB, pC, pA, pB, pA, pD, pA, pC))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
