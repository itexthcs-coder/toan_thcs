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
def bt_dang13_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'O', 'M'], 5)
    pA, pB, pC, pD, pO = pts
    ab = random.choice([3, 4, 5])
    diff_bc = random.choice([2, 3, 4])
    bc = ab + diff_bc
    perim = 2 * (ab + bc)
    oa_10 = random.choice([18, 22, 24])
    oc_10 = random.choice([28, 32, 36])
    oa_d = Decimal(str(oa_10)) / Decimal('10')
    oc_d = Decimal(str(oc_10)) / Decimal('10')
    ac_d = oa_d + oc_d
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,1.2);\n'
        '\\coordinate (B) at (2.0,2.3);\n'
        '\\coordinate (C) at (4.8,1.2);\n'
        '\\coordinate (D) at (2.0,0.1);\n'
        '\\coordinate (O) at (2.0,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
        '\\draw[line width=0.9pt] (1.13,1.84)--(1.27,1.66);\n'
        '\\draw[line width=0.9pt] (1.13,0.56)--(1.27,0.74);\n'
        '\\draw[line width=0.9pt] (3.32,1.86)--(3.42,1.68);\n'
        '\\draw[line width=0.9pt] (3.40,1.82)--(3.50,1.64);\n'
        '\\draw[line width=0.9pt] (3.32,0.54)--(3.42,0.72);\n'
        '\\draw[line width=0.9pt] (3.40,0.58)--(3.50,0.76);\n'
        '\\fill (A) circle (1pt) node[left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pO)
    noidungcauhoi = (
        'Cho tứ giác $%s%s%s%s$ với các cặp cạnh bằng nhau được đánh dấu như hình vẽ dưới đây và điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra các cặp cạnh bằng nhau trên hình vẽ và cho biết hai tia $%s%s$, $%s%s$ có quan hệ gì.\n'
        '\\item Biết $%s%s = %d\\text{ cm}$, cạnh $%s%s$ dài hơn cạnh $%s%s$ là $%d\\text{ cm}$, đồng thời $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. Tính chu vi (tổng độ dài bốn cạnh) tứ giác $%s%s%s%s$ và độ dài đường chéo $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pO, pA, pC, tikz, pO, pA, pO, pC, pA, pB, ab, pB, pC, pA, pB, diff_bc, pO, pA, _fmt_dec(oa_d), pO, pC, _fmt_dec(oc_d), pA, pB, pC, pD, pA, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo kí hiệu gạch giống nhau trên hình vẽ ta có: $%s%s = %s%s$ và $%s%s = %s%s$.\\\\\n'
        'Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\item Tính các cạnh và đường chéo:\n'
        '\\begin{itemize}\n'
        '\\item Ta có $%s%s = %s%s = %d\\text{ cm}$; $%s%s = %s%s = %d + %d = %d\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài bốn cạnh tứ giác $%s%s%s%s$ là: $%d + %d + %d + %d = %d\\text{ (cm)}$.\n'
        '\\item Vì điểm $%s$ nằm giữa $%s$ và $%s$ nên: $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pD, pB, pC, pC, pD, pO, pA, pC, pO, pA, pO, pC, pA, pD, pA, pB, ab, pC, pD, pB, pC, ab, diff_bc, bc, pA, pB, pC, pD, ab, bc, bc, ab, perim, pO, pA, pC, pA, pC, pA, pO, pO, pC, _fmt_dec(oa_d), _fmt_dec(oc_d), _fmt_dec(ac_d))
    return _p4_wrap(noidungcauhoi, loigiai)
