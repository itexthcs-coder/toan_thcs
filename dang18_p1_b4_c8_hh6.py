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
def bt_dang18_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'M', 'C', 'N', 'B'], 5)
    pA, pM, pC, pN, pB = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,0);\n'
        '\\coordinate (M) at (1.5,0);\n'
        '\\coordinate (C) at (2.6,0);\n'
        '\\coordinate (N) at (4.0,0);\n'
        '\\coordinate (B) at (5.4,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pC, pN, pB)
    noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Gọi $%s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$ (như hình vẽ). Khẳng định nào sau đây \\textbf{sai}?\\\\\n%s' % (pC, pA, pB, pM, pN, pA, pC, pC, pB, tikz))
    da = 'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pN, pA, pC)
    ds = [
        'Tia đối của tia $%s%s$ là tia $%s%s$' % (pC, pN, pC, pM),
        'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pB, pC, pM),
        'Điểm $%s$ là mút chung của hai đoạn thẳng $%s%s$ và $%s%s$' % (pC, pM, pC, pC, pN),
    ]
    loigiai = ('Theo thứ tự $%s, %s, %s, %s, %s$ trên đoạn thẳng $%s%s$: tia đối của tia $%s%s$ là tia $%s%s$; $%s, %s$ nằm cùng phía đối với $%s$; và $%s$ là mút chung của $%s%s$ và $%s%s$. Điểm $%s$ không nằm giữa $%s$ và $%s$.' % (pA, pM, pC, pN, pB, pA, pB, pC, pN, pC, pM, pB, pC, pM, pC, pM, pC, pC, pN, pN, pA, pC))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
