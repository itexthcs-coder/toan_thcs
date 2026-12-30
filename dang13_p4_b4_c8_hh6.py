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


def bt_dang13_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 6)
    pA, pM, pC, pN, pB, pD = pts
    ac = random.choice([4, 6])
    cb = random.choice([6, 8, 10])
    ab = ac + cb
    mn = (ac + cb) // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (1.1,0);\n'
        '\\coordinate (C) at (2.2,0);\n'
        '\\coordinate (N) at (3.9,0);\n'
        '\\coordinate (B) at (5.6,0);\n'
        '\\coordinate (D) at (2.8,1.8);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (N) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pC, pN, pB, pD)
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s$ với $%s$ nằm giữa $%s$ và $%s$, $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s, %s%s$. Lấy điểm $%s$ nằm ngoài đường thẳng $%s%s$ (như hình vẽ).\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Có tất cả bao nhiêu đoạn thẳng có hai đầu mút là hai trong sáu điểm $%s, %s, %s, %s, %s, %s$? Trong đó có bao nhiêu đoạn thẳng nằm trên đường thẳng $%s%s$?\n'
        '\\item Biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$, hãy tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, pB, pM, pN, pA, pC, pC, pB, pD, pA, pB, tikz, pA, pM, pC, pN, pB, pD, pA, pB, pA, pC, ac, pC, pB, cb, pM, pN, pA, pN, pM, pB)
    an = ac + cb // 2
    mb = ac // 2 + cb
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đoạn thẳng có hai đầu mút là hai trong $6$ điểm phân biệt là: $\\dfrac{6 \\cdot 5}{2} = 15$ (đoạn thẳng).\\\n'
        'Trên đường thẳng $%s%s$ có $5$ điểm ($%s, %s, %s, %s, %s$), nên số đoạn thẳng nằm trên đường thẳng $%s%s$ là: $\\dfrac{5 \\cdot 4}{2} = 10$ (đoạn thẳng).\n'
        '\\item Ta có $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$ và $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pM, pC, pN, pB, pA, pB, pM, pC, ac, ac // 2, pC, pN, cb, cb // 2, pC, pM, pN, pM, pN, pM, pC, pC, pN, ac // 2, cb // 2, mn, pC, pA, pN, pA, pN, pA, pC, pC, pN, ac, cb // 2, an, pC, pM, pB, pM, pB, pM, pC, pC, pB, ac // 2, cb, mb)
    return _p4_wrap(noidungcauhoi, loigiai)
