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


def bt_dang3_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pC, pN, pB = pts
    am = random.choice([2, 3])
    ac = 2 * am
    cb = random.choice([4, 6, 8])
    nb = cb // 2
    ab = ac + cb
    mn = am + nb
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (1.1,0);\n'
        '\\coordinate (C) at (2.2,0);\n'
        '\\coordinate (N) at (4.0,0);\n'
        '\\coordinate (B) at (5.8,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pC, pN, pB)
    noidungcauhoi = (
        'Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Gọi $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$ (như hình vẽ).\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các cặp điểm nằm cùng phía đối với điểm $%s$ và tìm tia đối của tia $%s%s$.\n'
        '\\item Chứng tỏ rằng độ dài đoạn thẳng $%s%s$ luôn bằng $\\dfrac{%s%s}{2}$ với mọi vị trí của điểm $%s$ nằm giữa $%s$ và $%s$.\n'
        '\\item Cho biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Hãy tính độ dài các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pC, pA, pB, pM, pN, pA, pC, pC, pB, tikz, pM, pC, pN, pM, pN, pA, pB, pC, pA, pB, pA, pB, ab, pA, pM, am, pN, pB, pM, pN)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo thứ tự $%s, %s, %s, %s, %s$ trên đoạn thẳng $%s%s$:\\\n'
        '- Các cặp điểm nằm cùng phía đối với điểm $%s$ là: $%s$ và $%s$; $%s$ và $%s$; $%s$ và $%s$.\\\n'
        '- Vì $%s$ nằm giữa $%s$ và $%s$ (cũng nằm giữa $%s$ và $%s$) nên tia đối của tia $%s%s$ là tia $%s%s$ (hay tia $%s%s$).\n'
        '\\item Vì $%s, %s$ lần lượt là trung điểm của $%s%s$ và $%s%s$ nên $%s%s = \\dfrac{%s%s}{2}$ và $%s%s = \\dfrac{%s%s}{2}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra:\\\n'
        '$%s%s = %s%s + %s%s = \\dfrac{%s%s}{2} + \\dfrac{%s%s}{2} = \\dfrac{%s%s + %s%s}{2} = \\dfrac{%s%s}{2}$.\n'
        '\\item Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %d = %d\\text{ (cm)}$.\\\n'
        'Do đó $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$, suy ra $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Theo kết quả câu b), ta có $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pM, pC, pN, pB, pA, pB, pM, pC, pN, pC, pB, pN, pB, pC, pA, pB, pM, pN, pC, pN, pC, pM, pC, pA, pM, pN, pA, pC, pC, pB, pM, pC, pA, pC, pC, pN, pC, pB, pC, pA, pB, pC, pM, pN, pM, pN, pM, pC, pC, pN, pA, pC, pC, pB, pA, pC, pC, pB, pA, pB, pM, pA, pC, pA, pC, pA, pM, am, ac, pC, pB, pA, pB, pA, pC, ab, ac, cb, pN, pB, pC, pB, cb, nb, pM, pN, pA, pB, ab, mn)
    return _p4_wrap(noidungcauhoi, loigiai)
