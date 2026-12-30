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


def bt_dang6_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa = random.choice([3, 4, 5])
    ob = oa + random.choice([4, 6, 8])
    ab1 = ob - oa
    am1 = ab1 // 2
    om1 = oa + am1
    ab2 = oa + ob
    mb2 = ab2 // 2
    om2 = ob - mb2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.1)--(6.5,1.1);\n'
        '\\fill (1.0,1.1) circle (1pt) node[below] {$O$};\n'
        '\\fill (2.6,1.1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (4.1,1.1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (5.6,1.1) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,1.1) {TH1: $x$};\n'
        '\\node[right] at (6.5,1.1) {$y$};\n'
        '\\draw[line width=1pt] (0,0)--(6.5,0);\n'
        '\\fill (1.0,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (2.4,0) circle (1pt) node[below] {$O$};\n'
        '\\fill (3.9,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (5.4,0) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {TH2: $x$};\n'
        '\\node[right] at (6.5,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pB, pA, pM, pB)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Lấy hai điểm $%s$ và $%s$ thuộc đường thẳng $xy$ sao cho $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu hai trường hợp vị trí của $%s$ và $%s$ đối với điểm $O$ và vẽ hình minh họa cho mỗi trường hợp.\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$ và $O%s$ trong mỗi trường hợp.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, oa, pB, ob, pM, pA, pB, pA, pB, pA, pB, pM)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Có hai trường hợp vị trí của $%s$ và $%s$ đối với điểm $O$:\\\n'
        '- Trường hợp 1: $%s$ và $%s$ nằm cùng phía đối với điểm $O$ (cùng thuộc tia $Oy$).\\\n'
        '- Trường hợp 2: $%s$ và $%s$ nằm khác phía đối với điểm $O$ (thuộc hai tia đối nhau $Ox$ và $Oy$).\\\n'
        'Hình vẽ minh họa cho hai trường hợp:\n%s\n'
        '\\item Tính độ dài trong từng trường hợp:\\\n'
        '- Trường hợp 1 ($%s, %s$ cùng thuộc một tia gốc $O$): Vì $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$, và $%s$ nằm giữa $O, %s$ nên $O%s = O%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        '- Trường hợp 2 ($%s, %s$ nằm trên hai tia đối nhau gốc $O$): $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$. Trên tia $O%s$, vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, suy ra $O%s = O%s - %s%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pB, pA, pB, tikz, pA, pB, pA, pB, oa, ob, pA, pB, pA, pB, pB, pA, ob, oa, ab1, pM, pA, pB, pA, pM, ab1, am1, pA, pM, pM, pA, pA, pM, oa, am1, om1, pA, pB, pA, pB, pA, pB, pA, pB, oa, ob, ab2, pM, pA, pB, pM, pB, ab2, mb2, pB, pM, pB, mb2, ob, pB, pM, pB, pM, pB, pM, pB, ob, mb2, om2)
    return _p4_wrap(noidungcauhoi, loigiai)
