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
def bt_dang20_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab = random.choice([2, 3])
    bc = random.choice([4, 5])
    cd = random.choice([7, 8, 9])
    ac = ab + bc
    ad = ab + bc + cd
    bd = bc + cd
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.6,0);\n'
        '\\coordinate (B) at (1.9,0);\n'
        '\\coordinate (C) at (3.5,0);\n'
        '\\coordinate (D) at (5.0,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.6,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự như hình vẽ dưới đây. Biết $%s%s = %d\\text{ cm}$, $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?\\\\\n%s' % (pA, pB, pC, pD, pA, pD, ad, pA, pC, ac, pB, pD, bd, pB, pC, tikz))
    da = '$%d\\text{ cm}$' % bc
    ds = [
        '$%d\\text{ cm}$' % ab,
        '$%d\\text{ cm}$' % cd,
        '$%d\\text{ cm}$' % (bc + 1),
    ]
    loigiai = ('Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\\\nVì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pC, pA, pD, pC, pD, pA, pD, pA, pC, ad, ac, cd, pC, pB, pD, pB, pC, pB, pD, pC, pD, bd, cd, bc))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
