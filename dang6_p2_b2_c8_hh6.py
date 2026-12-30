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

def bt_dang6_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 5)
    pA, pB, pC, pM, pN = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0.8,0.8);\n'
        '\\coordinate (C) at (5.0,0.8);\n'
        '\\coordinate (M) at (2.8,0.8);\n'
        '\\coordinate (A) at (2.3,2.6);\n'
        '\\coordinate (N) at (2.9,3.32);\n'
        '\\draw[line width=1pt] (0.1,0.8)--(5.7,0.8);\n'
        '\\draw[line width=1pt] (0.4,0.32)--(3.3,3.8);\n'
        '\\draw[line width=1pt] (1.9,3.05)--(5.5,0.23);\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (A) circle (1pt) node[left=3pt] {$%s$};\n'
        '\\fill (N) circle (1pt) node[left=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pB, pC, pM, pA, pN)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm ba đường thẳng cắt nhau tại $%s, %s, %s$, điểm $%s$ nằm giữa $%s$ và $%s$, điểm $%s$ nằm trên đường thẳng $%s%s$ sao cho $%s$ nằm giữa $%s$ và $%s$.\\\\\n%s' % (pA, pB, pC, pM, pB, pC, pN, pA, pB, pA, pB, pN, tikz))
    pair1 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pN, pA, pB),
         'Đúng. Vì điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pA, pB, pN, pA, pN, pA, pB)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pB, pB, pN),
         'Sai. Tia $%s%s$ có gốc $%s$, còn tia $%s%s$ có gốc $%s$; vì khác gốc nên chúng không đối nhau.' % (pA, pB, pA, pB, pN, pB)),
    )
    pair2 = (
        ('\\True Điểm $%s$ thuộc tia $%s%s$ và không thuộc tia $%s%s$' % (pN, pB, pA, pA, pB),
         'Đúng. Tia $%s%s$ đi từ $%s$ qua $%s$ kéo dài nên đi qua $%s$, còn $%s$ nằm trên tia đối của tia $%s%s$ nên không thuộc tia $%s%s$.' % (pB, pA, pB, pA, pN, pN, pA, pB, pA, pB)),
        ('Điểm $%s$ không thuộc tia $%s%s$' % (pN, pB, pA),
         'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ thuộc tia $%s%s$.' % (pA, pB, pN, pN, pB, pA)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pB, pM, pB, pC),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm cùng phía đối với $%s$, suy ra tia $%s%s$ và tia $%s%s$ trùng nhau.' % (pM, pB, pC, pM, pC, pB, pB, pM, pB, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pB, pM, pC, pM),
         'Sai. Hai tia $%s%s$ và $%s%s$ có hai gốc khác nhau ($%s \\ne %s$) nên không phải hai tia đối nhau.' % (pB, pM, pC, pM, pB, pC)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pM, pB, pM, pC),
         'Đúng. Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ đối nhau.' % (pM, pB, pC, pM, pB, pM, pC)),
        ('Hai tia $%s%s$ và $%s%s$ không có điểm chung nào' % (pB, pC, pC, pB),
         'Sai. Cả hai tia $%s%s$ và $%s%s$ đều chứa đoạn thẳng $%s%s$ (trong đó có điểm $%s, %s, %s$) nên chúng có vô số điểm chung.' % (pB, pC, pC, pB, pB, pC, pB, pM, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
