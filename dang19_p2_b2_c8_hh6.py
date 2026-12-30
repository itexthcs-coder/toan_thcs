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

def bt_dang19_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'K', 'M', 'N', 'P'], 5)
    pA, pB, pC, pM, pN = pts
    pH = 'H'
    d = random.choice(['d', 'a', 'm'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (3.0,2.8);\n'
        '\\coordinate (A) at (1.2,1.0);\n'
        '\\coordinate (B) at (3.0,1.0);\n'
        '\\coordinate (C) at (4.8,1.0);\n'
        '\\coordinate (M) at (0.6,0.4);\n'
        '\\coordinate (N) at (3.9,1.9);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.6,1.0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (H)--(0.3,0.1);\n'
        '\\draw[line width=1pt, dashed] (H)--(3.0,0.2);\n'
        '\\draw[line width=1pt, dashed] (H)--(5.5,0.3);\n'
        '\\fill (H) circle (1.4pt) node[above] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, pH, pA, pB, pC, pM, pN)
    noidungcauhoi = ('Một ngọn hải đăng đặt tại điểm $%s$ phát ra ba chùm tia sáng thẳng quét qua ba phao tiêu $%s, %s, %s$ nằm trên một đường thẳng $%s$. Trên chùm tia thứ nhất có thêm phao $%s$ sao cho $%s$ nằm giữa $%s$ và $%s$; trên chùm tia thứ ba có thêm phao $%s$ sao cho $%s$ nằm giữa $%s$ và $%s$ (như hình vẽ).\\\\\n%s' % (pH, pA, pB, pC, d, pM, pA, pH, pM, pN, pN, pH, pC, tikz))
    pair1 = (
        ('\\True Hai tia sáng $%s%s$ và $%s%s$ trùng nhau; hai tia sáng $%s%s$ và $%s%s$ trùng nhau' % (pH, pA, pH, pM, pH, pN, pH, pC),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s$ trùng $%s%s$; vì $%s$ nằm giữa $%s, %s$ nên $%s%s$ trùng $%s%s$.' % (pA, pH, pM, pH, pA, pH, pM, pN, pH, pC, pH, pN, pH, pC)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pM, pB, pN),
         'Sai. Quan sát hình vẽ, $%s$ thuộc tia $%s%s$, $%s$ thuộc đường thẳng $%s$, $%s$ thuộc tia $%s%s$, không có đường thẳng nào đi qua cả ba điểm này.' % (pM, pH, pA, pB, d, pN, pH, pC)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau trên đường thẳng $%s$' % (pB, pA, pB, pC, d),
         'Đúng. Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ trên đường thẳng $%s$, nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pB, pA, pC, d, pB, pA, pB, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pH, pA, pC),
         'Sai. Ba điểm $%s, %s, %s$ không thẳng hàng nên hai tia $%s%s$ và $%s%s$ không tạo thành đường thẳng, do đó không đối nhau.' % (pH, pA, pC, pA, pH, pA, pC)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau; hai tia $%s%s$ và $%s%s$ cũng đối nhau' % (pA, pH, pA, pM, pN, pH, pN, pC),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ và $%s$ nằm giữa $%s, %s$ nên các cặp tia trên là các cặp tia đối nhau.' % (pA, pH, pM, pN, pH, pC)),
        ('Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pH, pM, pA),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pA, pH, pM, pH, pM, pA)),
    )
    pair4 = (
        ('\\True Giao điểm của tia $%s%s$ với đường thẳng $%s$ là điểm $%s$' % (pH, pN, d, pC),
         'Đúng. Tia $%s%s$ trùng với tia $%s%s$, cắt đường thẳng $%s$ tại điểm chung duy nhất là $%s$.' % (pH, pN, pH, pC, d, pC)),
        ('Điểm $%s$ nằm trên đường thẳng $%s$' % (pN, d),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ trên tia $%s%s$, nằm phía trên đường thẳng $%s$ nên $%s \\notin %s$.' % (pN, pH, pC, pH, pC, d, pN, d)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
