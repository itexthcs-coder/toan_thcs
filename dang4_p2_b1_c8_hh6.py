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

def bt_dang4_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 5)
    pA, pB, pC, pM, pP = pts[0], pts[1], pts[2], pts[3], pts[4]
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n'], 3)
    la, lb, lc = lines[0], lines[1], lines[2]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (1.5,1.0);\n'
        '\\coordinate (M) at (3.0,1.0);\n'
        '\\coordinate (C) at (4.5,1.0);\n'
        '\\coordinate (A) at (3.0,2.8);\n'
        '\\coordinate (P) at (5.2,2.5);\n'
        '\\draw[line width=1pt] (0.3,1.0)--(5.7,1.0) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.9,0.28)--(3.5,3.4) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (2.5,3.4)--(5.1,0.28) node[right] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (A) circle (1pt) node[right=2pt] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, pB, pC, pA, pM, pP)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm ba đường thẳng $%s, %s, %s$ và năm điểm $%s, %s, %s, %s, %s$.\\\\\n%s' % (la, lb, lc, pA, pB, pC, pM, pP, tikz))
    pair1 = (
        ('\\True Ba điểm $%s, %s, %s$ thẳng hàng và đều thuộc đường thẳng $%s$' % (pB, pM, pC, la),
         'Đúng. Quan sát hình vẽ, ba điểm $%s, %s, %s$ cùng nằm trên đường thẳng $%s$ nên chúng thẳng hàng.' % (pB, pM, pC, la)),
        ('Ba điểm $%s, %s, %s$ không thẳng hàng' % (pB, pM, pC),
         'Sai. Ba điểm $%s, %s, %s$ cùng thuộc đường thẳng $%s$ nên chúng thẳng hàng.' % (pB, pM, pC, la)),
    )
    pair2 = (
        ('\\True Giao điểm của hai đường thẳng $%s$ và $%s$ là điểm $%s$' % (lb, lc, pA),
         'Đúng. Hai đường thẳng $%s$ và $%s$ cắt nhau tại điểm chung duy nhất là $%s$.' % (lb, lc, pA)),
        ('Hai đường thẳng $%s$ và $%s$ cắt nhau tại giao điểm $%s$' % (la, lc, pM),
         'Sai. Giao điểm của $%s$ và $%s$ là điểm $%s$, còn điểm $%s$ chỉ thuộc đường thẳng $%s$ và không thuộc $%s$.' % (la, lc, pC, pM, la, lc)),
    )
    pair3 = (
        ('\\True Đường thẳng $%s%s$ và đường thẳng $%s$ trùng nhau' % (pB, pM, la),
         'Đúng. Vì hai điểm $%s$ và $%s$ cùng nằm trên đường thẳng $%s$ nên đường thẳng đi qua $%s$ và $%s$ chính là đường thẳng $%s$.' % (pB, pM, la, pB, pM, la)),
        ('Đường thẳng $%s%s$ cắt đường thẳng $%s$ tại điểm $%s$' % (pB, pM, la, pC),
         'Sai. Vì $%s, %s, %s$ thẳng hàng trên $%s$ nên đường thẳng $%s%s$ trùng với đường thẳng $%s$.' % (pB, pM, pC, la, pB, pM, la)),
    )
    pair4 = (
        ('\\True Điểm $%s$ không thuộc cả ba đường thẳng $%s, %s, %s$' % (pP, la, lb, lc),
         'Đúng. Quan sát hình vẽ ta thấy $%s \\notin %s$, $%s \\notin %s$ và $%s \\notin %s$.' % (pP, la, pP, lb, pP, lc)),
        ('Điểm $%s$ thuộc đường thẳng $%s$' % (pP, lc),
         'Sai. Trên hình vẽ điểm $%s$ nằm ngoài cả ba đường thẳng $%s, %s, %s$.' % (pP, la, lb, lc)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
