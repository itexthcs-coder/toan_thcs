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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang2_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pO, pA, pB, pC = pts
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (C) at (1.1,1.0);\n'
        '\\coordinate (O) at (2.4,1.0);\n'
        '\\coordinate (A) at (3.6,1.0);\n'
        '\\coordinate (B) at (4.8,1.0);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.6,1.0);\n'
        '\\node[left] at (0.2,1.0) {$%s$};\n'
        '\\node[right] at (5.6,1.0) {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (ly, lx, pC, pO, pA, pB)
    noidungcauhoi = ('Quan sát bốn điểm $%s, %s, %s, %s$ trên đường thẳng $%s%s$ như hình vẽ dưới đây.\\\\\n%s' % (pC, pO, pA, pB, ly, lx, tikz))
    pair1 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pO, pA, pO, pB),
         'Đúng. Hai tia $%s%s$ và $%s%s$ đều có gốc $%s$ và cùng hướng về phía $%s$, nên chúng trùng nhau (cùng là tia $%s%s$).' % (pO, pA, pO, pB, pO, lx, pO, lx)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, pA, pO, pB),
         'Sai. Hai điểm $%s, %s$ nằm cùng phía đối với $%s$, nên hai tia $%s%s$ và $%s%s$ trùng nhau chứ không đối nhau.' % (pA, pB, pO, pO, pA, pO, pB)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, pC, pO, lx),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên tia $%s%s$ (tức $%s%s$) và tia $%s%s$ là hai tia đối nhau.' % (pO, pC, pA, pO, pC, pO, ly, pO, lx)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pC, pO, pO, pB),
         'Sai. Tia $%s%s$ có gốc $%s$, tia $%s%s$ có gốc $%s$; vì khác gốc nên chúng không phải hai tia đối nhau.' % (pC, pO, pC, pO, pB, pO)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pC, pA, pC, pB),
         'Đúng. Cả ba điểm $%s, %s, %s$ nằm về cùng một phía bên phải của $%s$, nên hai tia $%s%s$ và $%s%s$ đều trùng với tia $%s%s$.' % (pO, pA, pB, pC, pC, pA, pC, pB, pC, lx)),
        ('Điểm $%s$ thuộc tia $%s%s$' % (pC, pO, pA),
         'Sai. Điểm $%s$ nằm khác phía với $%s$ đối với điểm $%s$, nên $%s$ không thuộc tia $%s%s$.' % (pC, pA, pO, pC, pO, pA)),
    )
    pair4 = (
        ('\\True Điểm $%s$ thuộc tia $%s%s$' % (pB, pC, pO),
         'Đúng. Tia $%s%s$ đi từ $%s$ qua $%s$ kéo dài về phía $%s$, nên đi qua cả $%s$ và $%s$.' % (pC, pO, pC, pO, lx, pA, pB)),
        ('Điểm $%s$ không thuộc tia $%s%s$' % (pB, pC, pO),
         'Sai. Tia $%s%s$ trùng với tia $%s%s$ nên chứa cả $%s$ và $%s$.' % (pC, pO, pC, lx, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
