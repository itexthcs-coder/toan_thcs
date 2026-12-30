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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang9_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'P', 'Q'], 6)
    pA, pB, pC, pD, pE, pM = pts
    # Fixed 4x4 grid like Bai 8.15 SGK tr.56, with diagonals AC and BD meeting at E(2,2), and M(1,0) on BC (not midpoint)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, line width=0.5pt] (0,0) grid (4,4);\n'
        '\\draw[line width=1pt] (0,4)--(4,0);\n'
        '\\draw[line width=1pt] (0,0)--(4,4);\n'
        '\\draw[line width=1pt] (0,0)--(4,0)--(4,4)--(0,4)--cycle;\n'
        '\\fill (0,4) circle (1.4pt) node[above left] {$%s$};\n'
        '\\fill (0,0) circle (1.4pt) node[below left] {$%s$};\n'
        '\\fill (4,0) circle (1.4pt) node[below right] {$%s$};\n'
        '\\fill (4,4) circle (1.4pt) node[above right] {$%s$};\n'
        '\\fill (2,2) circle (1.4pt) node[right=2pt] {$%s$};\n'
        '\\fill (1,0) circle (1.4pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE, pM)
    noidungcauhoi = ('Quan sát hình vẽ trên lưới ô vuông (cạnh mỗi ô vuông nhỏ bằng $1$ đơn vị) dưới đây:\\\n%s' % tikz)
    pair1 = (
        ('\\True Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pE, pA, pC),
         'Đúng. Trên lưới ô vuông $4 \\times 4$, điểm $%s$ nằm trên đoạn thẳng $%s%s$ và chia đường chéo $%s%s$ thành hai phần đều bằng $2$ đường chéo ô vuông ($%s%s = %s%s$), nên $%s$ là trung điểm của $%s%s$.' % (pE, pA, pC, pA, pC, pE, pA, pE, pC, pE, pA, pC)),
        ('Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$' % (pE, pA, pC),
         'Sai. Trên lưới ô vuông, $%s%s$ và $%s%s$ đều bằng $2$ đường chéo ô vuông và $%s$ nằm giữa $%s, %s$ nên $%s$ là trung điểm của $%s%s$.' % (pE, pA, pE, pC, pE, pA, pC, pE, pA, pC)),
    )
    pair2 = (
        ('\\True Điểm $%s$ cũng là trung điểm của đoạn thẳng $%s%s$' % (pE, pB, pD),
         'Đúng. Trên lưới ô vuông $4 \\times 4$, điểm $%s$ nằm giữa $%s, %s$ và $%s%s = %s%s$ (đều bằng $2$ đường chéo ô vuông), nên $%s$ cũng là trung điểm của $%s%s$.' % (pE, pB, pD, pE, pB, pE, pD, pE, pB, pD)),
        ('Ngoài đoạn $%s%s$, điểm $%s$ không còn là trung điểm của đoạn thẳng nào khác nối hai đỉnh đã cho' % (pA, pC, pE),
         'Sai. Điểm $%s$ còn là trung điểm của đoạn thẳng $%s%s$.' % (pE, pB, pD)),
    )
    pair3 = (
        ('\\True Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, pC),
         'Đúng. Đếm số cạnh ô vuông ta thấy $%s%s = 1$ đơn vị còn $%s%s = 3$ đơn vị ($1 \\neq 3$) nên $%s$ không phải trung điểm của $%s%s$.' % (pM, pB, pM, pC, pM, pB, pC)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, pC),
         'Sai. Ta có $%s%s = 1$ đơn vị khác $%s%s = 3$ đơn vị nên $%s$ không là trung điểm của $%s%s$.' % (pM, pB, pM, pC, pM, pB, pC)),
    )
    pair4 = (
        ('\\True Hai đoạn thẳng $%s%s$ và $%s%s$ có độ dài bằng nhau và trung điểm của đoạn $%s%s$ cách $%s$ đúng $1$ đơn vị' % (pA, pB, pD, pC, pB, pC, pM),
         'Đúng. Cả $%s%s$ và $%s%s$ đều dài $4$ đơn vị; trung điểm $I$ của $%s%s$ cách $%s$ là $2$ đơn vị mà $%s%s = 1$ đơn vị nên $%sI = 2 - 1 = 1$ đơn vị.' % (pA, pB, pD, pC, pB, pC, pB, pM, pB, pM)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $3$ đơn vị' % (pA, pD),
         'Sai. Đếm trên lưới ô vuông ta có $%s%s = 4$ đơn vị.' % (pA, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
