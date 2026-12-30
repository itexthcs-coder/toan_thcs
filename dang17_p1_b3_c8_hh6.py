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
def bt_dang17_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (B) at (2.1,0);\n'
        '\\coordinate (C) at (3.4,0);\n'
        '\\coordinate (D) at (4.7,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.5,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (5.5,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    mode = random.choice(['both_segments', 'contains_mid'])
    if mode == 'both_segments':
        noidungcauhoi = ('Quan sát bốn điểm $%s, %s, %s, %s$ cùng nằm trên đường thẳng $xy$ dưới đây. Điểm nào vừa nằm trên đoạn thẳng $%s%s$, vừa nằm trên đoạn thẳng $%s%s$?\\\\\n%s' % (pA, pB, pC, pD, pA, pC, pB, pD, tikz))
        da = 'Hai điểm $%s$ và $%s$' % (pB, pC)
        ds = ['Chỉ có điểm $%s$' % pB, 'Chỉ có điểm $%s$' % pC, 'Cả bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD)]
        loigiai = ('Đoạn thẳng $%s%s$ chứa ba điểm $%s, %s, %s$; đoạn thẳng $%s%s$ chứa ba điểm $%s, %s, %s$. Do đó các điểm đã cho vừa thuộc $%s%s$ vừa thuộc $%s%s$ là hai điểm $%s$ và $%s$.' % (pA, pC, pA, pB, pC, pB, pD, pB, pC, pD, pA, pC, pB, pD, pB, pC))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Hai điểm $%s$ và $%s$ nằm giữa hai đầu mút của đoạn thẳng nào trong các phương án sau?\\\\\n%s' % (pB, pC, tikz))
        da = 'Đoạn thẳng $%s%s$' % (pA, pD)
        ds = ['Đoạn thẳng $%s%s$' % (pA, pC), 'Đoạn thẳng $%s%s$' % (pB, pD), 'Đoạn thẳng $%s%s$' % (pB, pC)]
        loigiai = ('Theo thứ tự trên đường thẳng $xy$, cả hai điểm $%s$ và $%s$ đều nằm giữa hai đầu mút $%s$ và $%s$ của đoạn thẳng $%s%s$.' % (pB, pC, pA, pD, pA, pD))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
