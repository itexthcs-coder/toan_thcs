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


def bt_dang15_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'I'], 5)
    pA, pB, pI, pC, pD = pts
    ab = random.choice([3, 4, 5])
    bc = random.choice([4, 6, 8])
    ad = 2 * ab + bc
    bi = bc // 2
    ai = ab + bi
    ac = ab + bc
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (1.5,0);\n'
        '\\coordinate (I) at (3.0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (D) at (6.0,0);\n'
        '\\draw[line width=1pt] (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (I) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pI, pC, pD)
    noidungcauhoi = (
        'Cho bốn điểm $%s, %s, %s, %s$ theo thứ tự cùng nằm trên một đường thẳng (như hình vẽ) sao cho $%s%s = %s%s$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng tỏ rằng điểm $%s$ cũng là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\item Cho biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pB, pC, pD, pI, pB, pC, tikz, pI, pA, pD, pA, pD, ad, pB, pC, bc, pA, pB, pA, pC, pI, pA)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s, %s$ lần lượt nằm giữa $%s$ và $%s$ mà $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\n'
        'Vì $%s$ nằm giữa $%s, %s$ nên $%s%s = %s%s + %s%s$. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s = %s%s + %s%s$.\\\n'
        'Mà $%s%s = %s%s$ (giả thiết) và $%s%s = %s%s$ (vì $%s$ là trung điểm $%s%s$) nên $%s%s = %s%s$.\\\n'
        'Vậy $%s$ là trung điểm của đoạn thẳng $%s%s$.\n'
        '\\item Ta có $%s%s + %s%s + %s%s = %s%s$, mà $%s%s = %s%s$ nên $2 \\cdot %s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$, suy ra $%s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Suy ra $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pB, pC, pA, pD, pI, pB, pC, pI, pA, pD, pB, pA, pI, pI, pA, pA, pB, pB, pI, pC, pI, pD, pI, pD, pI, pC, pC, pD, pA, pB, pC, pD, pB, pI, pI, pC, pI, pB, pC, pI, pA, pI, pD, pI, pA, pD, pA, pB, pB, pC, pC, pD, pA, pD, pA, pB, pC, pD, pA, pB, pA, pD, pB, pC, ad, bc, 2 * ab, pA, pB, 2 * ab, ab, pA, pC, pA, pB, pB, pC, ab, bc, ac, pI, pA, pD, pI, pA, pA, pD, ad, ai)
    return _p4_wrap(noidungcauhoi, loigiai)
