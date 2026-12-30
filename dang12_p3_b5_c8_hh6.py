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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang12_p3_b5_c8_hh6(self):
    # Polygon n vertices (n in 4, 5, 6) drawing all diagonals from vertex A
    n = random.choice([4, 5, 6])
    if n == 4:
        # Quadrilateral ABCD with diagonal AC
        ang_A = 3
        tot = 3 + 1 + 3 + 1
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.2);\n'
            '\\coordinate (B) at (0.6,0);\n'
            '\\coordinate (C) at (3.6,0.3);\n'
            '\\coordinate (D) at (3.0,2.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (A)--(C);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc = 'Cho tứ giác $ABCD$ có vẽ đường chéo $AC$ (như hình vẽ).'
        lg = 'Tại đỉnh $A$ có $3$ tia nên có $3$ góc; tại đỉnh $C$ có $3$ tia nên có $3$ góc; tại hai đỉnh $B, D$ mỗi đỉnh có $1$ góc. Tổng số góc là: $3 + 3 + 1 + 1 = 8$ (góc).'
    elif n == 5:
        tot = 6 + 1 + 3 + 3 + 1
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.8,2.6);\n'
            '\\coordinate (B) at (0,1.4);\n'
            '\\coordinate (C) at (0.7,0);\n'
            '\\coordinate (D) at (2.9,0);\n'
            '\\coordinate (E) at (3.6,1.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--cycle;\n'
            '\\draw[line width=1pt] (A)--(C);\n'
            '\\draw[line width=1pt] (A)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc = 'Cho ngũ giác $ABCDE$ với các đường chéo $AC, AD$ kẻ từ đỉnh $A$ (như hình vẽ).'
        lg = 'Tại đỉnh $A$ có $4$ tia nên có $\\dfrac{4 \\cdot 3}{2} = 6$ (góc). Tại $C$ và $D$ mỗi đỉnh có $3$ tia nên có $3$ góc; tại $B$ và $E$ mỗi đỉnh có $1$ góc. Tổng số góc là: $6 + 3 + 3 + 1 + 1 = 14$ (góc).'
    else:
        tot = 10 + 1 + 3 + 3 + 3 + 1
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1.8,2.8);\n'
            '\\coordinate (B) at (0.2,1.9);\n'
            '\\coordinate (C) at (0.2,0.7);\n'
            '\\coordinate (D) at (1.8,0);\n'
            '\\coordinate (E) at (3.4,0.7);\n'
            '\\coordinate (F) at (3.4,1.9);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
            '\\draw[line width=1pt] (A)--(C);\n'
            '\\draw[line width=1pt] (A)--(D);\n'
            '\\draw[line width=1pt] (A)--(E);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (F) circle (1pt) node[right] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc = 'Cho lục giác $ABCDEF$ với các đường chéo $AC, AD, AE$ kẻ từ đỉnh $A$ (như hình vẽ).'
        lg = 'Tại đỉnh $A$ có $5$ tia nên có $\\dfrac{5 \\cdot 4}{2} = 10$ (góc). Tại $C, D, E$ mỗi đỉnh có $3$ tia nên có $3$ góc; tại $B, F$ mỗi đỉnh có $1$ góc. Tổng số góc là: $10 + 3 \\cdot 3 + 2 \\cdot 1 = 21$ (góc).'
    kq_str = str(tot)
    noidungcauhoi = ('%s\\\\\n%sTính tổng số góc tạo bởi các đoạn thẳng có trong hình vẽ với đỉnh là một trong $%d$ đỉnh của hình đa giác đã cho.' % (desc, tikz, n))
    return _p3_wrap(noidungcauhoi, kq_str, lg)
