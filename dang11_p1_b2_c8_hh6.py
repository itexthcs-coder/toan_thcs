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

def bt_dang11_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.2,1.0);\n'
        '\\coordinate (B) at (2.8,1.0);\n'
        '\\coordinate (C) at (4.4,1.0);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.4,1.0);\n'
        '\\node[left] at (0.2,1.0) {$%s$};\n'
        '\\node[right] at (5.4,1.0) {$%s$};\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (lx, ly, pA, pB, pC)
    choice_true = random.choice([
        ('Tia $%s%s$ và tia $%s%s$' % (pA, pB, pA, pC), 'Cả hai tia $%s%s$ và $%s%s$ đều có gốc $%s$ và cùng hướng về phía $%s$ (đi qua $%s$ và $%s$) nên chúng trùng nhau.' % (pA, pB, pA, pC, pA, ly, pB, pC)),
        ('Tia $%s%s$ và tia $%s%s$' % (pC, pB, pC, pA), 'Cả hai tia $%s%s$ và $%s%s$ đều có gốc $%s$ và cùng hướng về phía $%s$ (đi qua $%s$ và $%s$) nên chúng trùng nhau.' % (pC, pB, pC, pA, pC, lx, pB, pA)),
    ])
    da, lg_ok = choice_true
    noidungcauhoi = ('Quan sát hình vẽ dưới đây. Cặp tia nào sau đây \\textbf{trùng nhau}?\\\\\n%s' % tikz)
    ds = [
        'Tia $%s%s$ và tia $%s%s$' % (pA, pB, pB, pA),
        'Tia $%s%s$ và tia $%s%s$' % (pB, pA, pB, pC),
        'Tia $%s%s$ và tia $%s%s$' % (pC, pA, pA, pC),
    ]
    loigiai = lg_ok + (' Các cặp tia còn lại hoặc khác gốc, hoặc chung gốc nhưng đối nhau nên không trùng nhau.' % ())
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
