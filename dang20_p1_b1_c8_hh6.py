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

def bt_dang20_p1_b1_c8_hh6(self):
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q'], 4)
    la, lb, lc, ld = lines[0], lines[1], lines[2], lines[3]
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 5)
    pA, pB, pC, pD, pE = pts[0], pts[1], pts[2], pts[3], pts[4]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.2,2.2);\n'
        '\\coordinate (B) at (1.4,1.0);\n'
        '\\coordinate (C) at (4.0,2.2);\n'
        '\\coordinate (D) at (5.0,1.0);\n'
        '\\coordinate (E) at (3.0,3.4);\n'
        '\\draw[line width=1pt] (0.4,2.2)--(5.8,2.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.4,1.0)--(5.8,1.0) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (1.0,0.4)--(3.4,4.0) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (2.5,4.0)--(5.5,0.4) node[below right] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[right=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, ld, pA, pB, pC, pD, pE)
    mode = random.choice(['ask_true', 'ask_false'])
    if mode == 'ask_true':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết hai đường thẳng $%s$ và $%s$ song song với nhau. Khẳng định nào sau đây \\textbf{đúng}?\\\\\n%s' % (la, lb, tikz))
        da = 'Hai đường thẳng $%s$ và $%s$ cắt nhau tại giao điểm $%s$' % (lc, ld, pE)
        ds = [
            'Ba điểm $%s, %s, %s$ thẳng hàng' % (pE, pA, pC),
            'Hai đường thẳng $%s$ và $%s$ cắt nhau tại $%s$' % (la, lb, pA),
            'Điểm $%s$ thuộc đường thẳng $%s$' % (pD, la),
        ]
        loigiai = ('Quan sát hình vẽ:\\\\\n- Hai đường thẳng $%s$ và $%s$ cắt nhau tại giao điểm $%s$ (đúng).\\\\\n- Ba điểm $%s, %s, %s$ không cùng nằm trên một đường thẳng nên không thẳng hàng.\\\\\n- Hai đường thẳng $%s$ và $%s$ song song nên không có điểm chung.\\\\\n- Điểm $%s$ thuộc đường thẳng $%s$ và đường thẳng $%s$, không thuộc đường thẳng $%s$.' % (lc, ld, pE, pE, pA, pC, la, lb, pD, lb, ld, la))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết hai đường thẳng $%s$ và $%s$ song song với nhau. Khẳng định nào sau đây \\textbf{sai}?\\\\\n%s' % (la, lb, tikz))
        da = 'Ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pB, pC)
        ds = [
            '$%s // %s$' % (la, lb),
            'Ba điểm $%s, %s, %s$ thẳng hàng' % (pE, pA, pB),
            'Giao điểm của đường thẳng $%s$ và đường thẳng $%s$ là điểm $%s$' % (ld, lb, pD),
        ]
        loigiai = ('Quan sát hình vẽ:\\\\\n- $%s // %s$ là đúng (theo giả thiết).\\\\\n- Ba điểm $%s, %s, %s$ cùng thuộc đường thẳng $%s$ nên thẳng hàng (đúng).\\\\\n- Đường thẳng $%s$ cắt $%s$ tại $%s$ (đúng).\\\\\n- Điểm $%s$ và $%s$ thuộc $%s$, còn $%s$ thuộc $%s$ không thuộc $%s$, nên $%s, %s, %s$ không thẳng hàng.' % (la, lb, pE, pA, pB, lc, ld, lb, pD, pA, pC, la, pB, lc, la, pA, pB, pC))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
