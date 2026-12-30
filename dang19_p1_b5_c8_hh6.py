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


def bt_dang19_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q'], 7)
    pA, pB, pC, pM, pN, pP, pQ = pts
    # Triangle ABC with M strictly inside (inside all 3 angles), N on side BC (not inside BAC/ACB/CBA),
    # P inside angle BAC beyond BC (not inside ABC/ACB), Q outside angle BAC
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.8,2.8);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (2.0,1.0) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (2.4,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (2.1,-0.8) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (-0.6,1.6) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pM, pN, pP, pQ)
    noidungcauhoi = ('Quan sát hình vẽ tam giác $%s%s%s$ và bốn điểm $%s, %s, %s, %s$ dưới đây. Điểm nào là điểm trong của cả ba góc $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$?\\\\\n%s' % (pA, pB, pC, pM, pN, pP, pQ, pB, pA, pC, pA, pC, pB, pC, pB, pA, tikz))
    da = 'Điểm $%s$' % pM
    ds = [
        'Điểm $%s$' % pN,
        'Điểm $%s$' % pP,
        'Điểm $%s$' % pQ,
    ]
    loigiai = ('Điểm $%s$ nằm trên cạnh $%s%s$ nên không phải điểm trong của $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$; điểm $%s$ nằm phía dưới cạnh $%s%s$ nên nằm ngoài $\\widehat{%s%s%s}$; điểm $%s$ nằm ngoài tam giác nên nằm ngoài $\\widehat{%s%s%s}$. Chỉ có điểm $%s$ nằm hoàn toàn bên trong tam giác $%s%s%s$, tức là điểm trong của cả ba góc.' % (pN, pB, pC, pA, pC, pB, pC, pB, pA, pP, pB, pC, pC, pB, pA, pQ, pB, pA, pC, pM, pA, pB, pC))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
