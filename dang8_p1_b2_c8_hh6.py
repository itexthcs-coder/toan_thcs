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

def bt_dang8_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts[0], pts[1], pts[2]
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
    variant = random.choice(['in_Bx', 'in_By', 'not_AB'])
    if variant == 'in_Bx':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Điểm nào sau đây thuộc tia $%s%s$?\\\\\n%s' % (pB, lx, tikz))
        da = 'Điểm $%s$' % pA
        ds = [
            'Điểm $%s$' % pC,
            'Không có điểm nào trong các điểm $%s, %s$' % (pA, pC),
            'Cả hai điểm $%s$ và $%s$' % (pA, pC),
        ]
        loigiai = ('Tia $%s%s$ có gốc $%s$ và hướng về phía $%s$ (bên trái), nên điểm $%s$ thuộc tia $%s%s$, còn điểm $%s$ nằm về phía $%s$ nên không thuộc tia $%s%s$.' % (pB, lx, pB, lx, pA, pB, lx, pC, ly, pB, lx))
    elif variant == 'in_By':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Điểm nào sau đây thuộc tia $%s%s$?\\\\\n%s' % (pB, ly, tikz))
        da = 'Điểm $%s$' % pC
        ds = [
            'Điểm $%s$' % pA,
            'Cả hai điểm $%s$ và $%s$' % (pA, pC),
            'Không có điểm nào trong các điểm $%s, %s$' % (pA, pC),
        ]
        loigiai = ('Tia $%s%s$ có gốc $%s$ và hướng về phía $%s$ (bên phải), nên điểm $%s$ thuộc tia $%s%s$, còn điểm $%s$ không thuộc tia $%s%s$.' % (pB, ly, pB, ly, pC, pB, ly, pA, pB, ly))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Khẳng định nào sau đây \\textbf{sai}?\\\\\n%s' % tikz)
        da = 'Điểm $%s$ thuộc tia $%s%s$' % (pC, pB, lx)
        ds = [
            'Điểm $%s$ thuộc tia $%s%s$' % (pC, pA, pB),
            'Điểm $%s$ thuộc tia $%s%s$' % (pA, pC, pB),
            'Điểm $%s$ thuộc tia $%s%s$' % (pB, pA, ly),
        ]
        loigiai = ('Tia $%s%s$ có gốc $%s$ và đi về phía $%s$ (chứa điểm $%s$), không chứa điểm $%s$. Vậy khẳng định "Điểm $%s$ thuộc tia $%s%s$" là sai.' % (pB, lx, pB, lx, pA, pC, pC, pB, lx))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
