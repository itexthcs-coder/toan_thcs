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
def bt_dang12_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 4)
    pA, pD, pC, pB = pts
    cd_10 = random.choice([15, 20, 25, 30, 35])
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    ac_d = Decimal('2') * cd_d
    ab_d = Decimal('4') * cd_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,0);\n'
        '\\coordinate (D) at (1.7,0);\n'
        '\\coordinate (C) at (3.0,0);\n'
        '\\coordinate (B) at (5.6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pD, pC, pB)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s%s = %s\\text{ cm}$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?\\\\\n%s' % (pC, pA, pB, pD, pA, pC, pC, pD, _fmt_dec(cd_d), pA, pB, tikz))
    da = '$%s\\text{ cm}$' % _fmt_dec(ab_d)
    ds = [
        '$%s\\text{ cm}$' % _fmt_dec(ac_d),
        '$%s\\text{ cm}$' % _fmt_dec(Decimal('3') * cd_d),
        '$%s\\text{ cm}$' % _fmt_dec(ab_d + Decimal('2')),
    ]
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ cm}$.\\\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.' % (pD, pA, pC, pA, pC, pC, pD, _fmt_dec(cd_d), _fmt_dec(ac_d), pC, pA, pB, pA, pB, pA, pC, _fmt_dec(ac_d), _fmt_dec(ab_d)))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
