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
def bt_dang8_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    mode = random.choice(['single', 'double'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,1.2);\n'
        '\\coordinate (B) at (2.2,2.4);\n'
        '\\coordinate (C) at (4.6,1.2);\n'
        '\\coordinate (D) at (2.2,0.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (1.23,1.89)--(1.37,1.71);\n'
        '\\draw[line width=0.9pt] (1.23,0.51)--(1.37,0.69);\n'
        '\\draw[line width=0.9pt] (3.32,1.91)--(3.42,1.73);\n'
        '\\draw[line width=0.9pt] (3.40,1.87)--(3.50,1.69);\n'
        '\\draw[line width=0.9pt] (3.32,0.49)--(3.42,0.67);\n'
        '\\draw[line width=0.9pt] (3.40,0.53)--(3.50,0.71);\n'
        '\\fill (A) circle (1pt) node[left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    if mode == 'single':
        noidungcauhoi = ('Quan sát các kí hiệu đánh dấu độ dài bằng nhau trên hình vẽ dưới đây. Đoạn thẳng nào bằng đoạn thẳng $%s%s$?\\\\\n%s' % (pA, pB, tikz))
        da = 'Đoạn thẳng $%s%s$' % (pA, pD)
        ds = ['Đoạn thẳng $%s%s$' % (pB, pC), 'Đoạn thẳng $%s%s$' % (pC, pD), 'Đoạn thẳng $%s%s$' % (pA, pC)]
        loigiai = ('Trên hình vẽ, hai đoạn thẳng $%s%s$ và $%s%s$ được đánh dấu giống nhau (cùng một gạch chéo), nên $%s%s = %s%s$.' % (pA, pB, pA, pD, pA, pB, pA, pD))
    else:
        noidungcauhoi = ('Quan sát các kí hiệu đánh dấu độ dài bằng nhau trên hình vẽ dưới đây. Đoạn thẳng nào bằng đoạn thẳng $%s%s$?\\\\\n%s' % (pB, pC, tikz))
        da = 'Đoạn thẳng $%s%s$' % (pC, pD)
        ds = ['Đoạn thẳng $%s%s$' % (pA, pB), 'Đoạn thẳng $%s%s$' % (pA, pD), 'Đoạn thẳng $%s%s$' % (pB, pD)]
        loigiai = ('Trên hình vẽ, hai đoạn thẳng $%s%s$ và $%s%s$ được đánh dấu giống nhau (cùng hai gạch chéo), nên $%s%s = %s%s$.' % (pB, pC, pC, pD, pB, pC, pC, pD))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
