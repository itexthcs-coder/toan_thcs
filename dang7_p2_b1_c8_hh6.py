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

def bt_dang7_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'H', 'K', 'M', 'N', 'P', 'Q'], 6)
    pA, pB, pC, pD, pE, pF = pts[0], pts[1], pts[2], pts[3], pts[4], pts[5]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (1.0,0.8);\n'
        '\\coordinate (E) at (3.0,0.8);\n'
        '\\coordinate (C) at (5.0,0.8);\n'
        '\\coordinate (A) at (3.0,3.0);\n'
        '\\coordinate (D) at (2.0,1.9);\n'
        '\\coordinate (F) at (4.0,1.9);\n'
        '\\draw[line width=1pt] (0.4,0.8)--(5.6,0.8);\n'
        '\\draw[line width=1pt] (0.6,0.36)--(3.4,3.44);\n'
        '\\draw[line width=1pt] (2.6,3.44)--(5.4,0.36);\n'
        '\\fill (A) circle (1pt) node[right=3pt] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below] {$%s$};\n'
        '\\fill (F) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE, pF)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm ba đường thẳng cắt nhau đôi một và sáu điểm $%s, %s, %s, %s, %s, %s$.\\\\\n%s' % (pA, pB, pC, pD, pE, pF, tikz))
    pair1 = (
        ('\\True Ba điểm $%s, %s, %s$ thẳng hàng và ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pD, pB, pB, pE, pC),
         'Đúng. Ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng và ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng.' % (pA, pD, pB, pB, pE, pC)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pD, pE, pF),
         'Sai. Quan sát hình vẽ, ba điểm $%s, %s, %s$ nằm trên ba cạnh khác nhau, không cùng thuộc một đường thẳng.' % (pD, pE, pF)),
    )
    pair2 = (
        ('\\True Trên hình vẽ có đúng $3$ bộ ba điểm thẳng hàng' % (),
         'Đúng. Trên mỗi đường thẳng có đúng $3$ điểm được đánh dấu nên có $3$ bộ ba điểm thẳng hàng là $(%s, %s, %s)$, $(%s, %s, %s)$ và $(%s, %s, %s)$.' % (pA, pD, pB, pA, pF, pC, pB, pE, pC)),
        ('Trên hình vẽ có tất cả $4$ bộ ba điểm thẳng hàng' % (),
         'Sai. Chỉ có $3$ đường thẳng và mỗi đường thẳng đi qua đúng $3$ điểm trên hình, nên chỉ có $3$ bộ ba điểm thẳng hàng.' % ()),
    )
    pair3 = (
        ('\\True Hai đường thẳng $%s%s$ và $%s%s$ trùng nhau' % (pA, pF, pF, pC),
         'Đúng. Vì ba điểm $%s, %s, %s$ thẳng hàng nên đường thẳng $%s%s$ và đường thẳng $%s%s$ là cùng một đường thẳng.' % (pA, pF, pC, pA, pF, pF, pC)),
        ('Hai đường thẳng $%s%s$ và $%s%s$ song song với nhau' % (pA, pD, pE, pC),
         'Sai. Đường thẳng $%s%s$ trùng với $%s%s$ và đường thẳng $%s%s$ trùng với $%s%s$, chúng cắt nhau tại $%s$.' % (pA, pD, pA, pB, pE, pC, pB, pC, pB)),
    )
    pair4 = (
        ('\\True Giao điểm của đường thẳng $%s%s$ và đường thẳng $%s%s$ là điểm $%s$' % (pA, pD, pE, pC, pB),
         'Đúng. Đường thẳng $%s%s$ đi qua $%s, %s, %s$ và đường thẳng $%s%s$ đi qua $%s, %s, %s$ nên chúng cắt nhau tại $%s$.' % (pA, pD, pA, pD, pB, pE, pC, pB, pE, pC, pB)),
        ('Đường thẳng $%s%s$ đi qua điểm $%s$' % (pD, pF, pE),
         'Sai. Điểm $%s$ nằm trên đường thẳng $%s%s$, không nằm trên đường thẳng $%s%s$.' % (pE, pB, pC, pD, pF)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
