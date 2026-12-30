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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang7_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'I', 'J', 'K', 'P'], 10)
    pA, pB, pC, pD, pE, pF, pI, pJ, pK, pP = pts
    mode = random.choice([1, 2])
    if mode == 1:
        # I midpoint of AB (diagonal 2x2), J NOT midpoint of CD (1 vs 3), K NOT midpoint of EF (2 diag vs 1 diag)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=1, line width=0.5pt] (0,0) grid (7,3);\n'
            '\\draw[line width=1pt] (0,1)--(2,3);\n'
            '\\draw[line width=1pt] (2,0)--(6,0);\n'
            '\\draw[line width=1pt] (4,3)--(7,0);\n'
            '\\fill (0,1) circle (1.3pt) node[left] {$%s$};\n'
            '\\fill (2,3) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (1,2) circle (1.3pt) node[above left] {$%s$};\n'
            '\\fill (2,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (3,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (6,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (4,3) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (7,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (6,1) circle (1.3pt) node[above right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pI, pC, pJ, pD, pE, pF, pK)
        ans_a = (
            '- Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ vì nằm trên đoạn $%s%s$ và chia $%s%s$ thành hai phần đều bằng $1$ đường chéo ô vuông ($%s%s = %s%s$).\\\n'
            '- Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$ vì $%s%s = 1$ đơn vị $\\neq 3$ đơn vị $= %s%s$.\\\n'
            '- Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$ vì $%s%s = 2$ đường chéo ô vuông $\\neq 1$ đường chéo ô vuông $= %s%s$.'
        ) % (pI, pA, pB, pA, pB, pA, pB, pI, pA, pI, pB, pJ, pC, pD, pJ, pC, pJ, pD, pK, pE, pF, pK, pE, pK, pF)
        ans_b = 'Đoạn thẳng $%s%s$ có độ dài $4$ đơn vị nên trung điểm $%s$ của $%s%s$ phải nằm trên $%s%s$ và cách mỗi đầu $2$ đơn vị (cách $%s$ sang phải $2$ ô, tức cách $%s$ sang phải $1$ ô).' % (pC, pD, pP, pC, pD, pC, pD, pC, pJ)
        noidungcauhoi = (
            'Quan sát các điểm $%s, %s, %s$ trên lưới ô vuông (cạnh mỗi ô vuông nhỏ bằng $1$ đơn vị) dưới đây:\\\n%s'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Kiểm tra xem mỗi điểm $%s, %s, %s$ có phải là trung điểm của các đoạn thẳng $%s%s$, $%s%s$, $%s%s$ hay không và giải thích vì sao.\n'
            '\\item Muốn lấy điểm $%s$ là trung điểm của đoạn thẳng $%s%s$, điểm $%s$ phải nằm cách đầu mút $%s$ bao nhiêu đơn vị và cách điểm $%s$ bao nhiêu đơn vị?\n'
            '\\end{enumEX}'
        ) % (pI, pJ, pK, tikz, pI, pJ, pK, pA, pB, pC, pD, pE, pF, pP, pC, pD, pP, pC, pJ)
    else:
        # I midpoint of AB (horz 4), J midpoint of EF (3x3 diag -> no, 2 diag vs 2 diag -> 4x4), K NOT midpoint of CD
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=1, line width=0.5pt] (0,0) grid (7,3);\n'
            '\\draw[line width=1pt] (0,3)--(4,3);\n'
            '\\draw[line width=1pt] (0,0)--(5,0);\n'
            '\\draw[line width=1pt] (4,2)--(6,0);\n'
            '\\fill (0,3) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (2,3) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (4,3) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (0,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (2,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (5,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\fill (4,2) circle (1.3pt) node[above] {$%s$};\n'
            '\\fill (5,1) circle (1.3pt) node[above right] {$%s$};\n'
            '\\fill (6,0) circle (1.3pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pI, pB, pC, pK, pD, pE, pJ, pF)
        ans_a = (
            '- Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ vì nằm giữa $%s, %s$ và $%s%s = %s%s = 2$ đơn vị.\\\n'
            '- Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$ vì $%s%s = 2$ đơn vị $\\neq 3$ đơn vị $= %s%s$.\\\n'
            '- Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ vì nằm trên đoạn $%s%s$ và chia $%s%s$ thành hai phần đều bằng $1$ đường chéo ô vuông ($%s%s = %s%s$).'
        ) % (pI, pA, pB, pA, pB, pI, pA, pI, pB, pK, pC, pD, pK, pC, pK, pD, pJ, pE, pF, pE, pF, pE, pF, pJ, pE, pJ, pF)
        ans_b = 'Đoạn thẳng $%s%s$ có độ dài $5$ đơn vị nên trung điểm $%s$ của $%s%s$ phải nằm cách đầu $%s$ một khoảng $2,5$ đơn vị và cách điểm $%s$ sang phải $0,5$ đơn vị.' % (pC, pD, pP, pC, pD, pC, pK)
        noidungcauhoi = (
            'Quan sát các điểm $%s, %s, %s$ trên lưới ô vuông (cạnh mỗi ô vuông nhỏ bằng $1$ đơn vị) dưới đây:\\\n%s'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Kiểm tra xem mỗi điểm $%s, %s, %s$ có phải là trung điểm của các đoạn thẳng $%s%s$, $%s%s$, $%s%s$ hay không và giải thích vì sao.\n'
            '\\item Muốn lấy điểm $%s$ là trung điểm của đoạn thẳng $%s%s$, điểm $%s$ phải nằm cách đầu mút $%s$ bao nhiêu đơn vị và cách điểm $%s$ bao nhiêu đơn vị?\n'
            '\\end{enumEX}'
        ) % (pI, pJ, pK, tikz, pI, pJ, pK, pA, pB, pC, pD, pE, pF, pP, pC, pD, pP, pC, pK)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item %s\n'
        '\\item %s\n'
        '\\end{enumEX}'
    ) % (ans_a, ans_b)
    return _p4_wrap(noidungcauhoi, loigiai)
