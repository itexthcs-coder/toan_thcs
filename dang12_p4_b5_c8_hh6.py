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


def bt_dang12_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'P', 'Q', 'R'], 7)
    pA, pB, pC, pD, pP, pQ, pR = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (3.6,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (1.8,0.9) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (2.6,2.1) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (2.2,1.2) circle (1.2pt) node[above right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pP, pQ, pR)
    noidungcauhoi = (
        'Quan sát tứ giác $%s%s%s%s$ có đường chéo $%s%s$ và ba điểm $%s, %s, %s$ (với $%s$ nằm trong tam giác $%s%s%s$, $%s$ nằm trong tam giác $%s%s%s$ và $%s$ nằm giữa $%s, %s$ trên đường chéo $%s%s$) như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các góc có đỉnh $%s$ và các góc có đỉnh $%s$ trên hình vẽ.\n'
        '\\item Trong ba góc đỉnh $%s$ vừa kể ở câu a), mỗi điểm $%s, %s, %s$ nằm trong những góc nào và không nằm trong những góc nào? Giải thích.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pC, pP, pQ, pR, pP, pA, pB, pC, pQ, pA, pD, pC, pR, pA, pC, pA, pC, tikz, pA, pC, pA, pP, pQ, pR)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Các góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ($3$ góc).\\\\\n'
        '- Các góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ($3$ góc).\n'
        '\\item Xét ba góc đỉnh $%s$ là $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$:\\\\\n'
        '- Điểm $%s$ nằm trong tam giác $%s%s%s$ nên nằm trong hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, nhưng nằm ngoài $\\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm trong tam giác $%s%s%s$ nên nằm trong hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, nhưng nằm ngoài $\\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm giữa $%s$ và $%s$ trên đoạn thẳng $%s%s$ nên nằm trên cạnh chung $%s%s$ của $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ (không là điểm trong của hai góc này), nhưng nằm trong góc lớn $\\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pC, pC, pA, pD, pB, pA, pD, pC, pB, pC, pA, pA, pC, pD, pB, pC, pD, pA, pB, pA, pC, pC, pA, pD, pB, pA, pD, pP, pA, pB, pC, pB, pA, pC, pB, pA, pD, pC, pA, pD, pQ, pA, pD, pC, pC, pA, pD, pB, pA, pD, pB, pA, pC, pR, pB, pD, pA, pC, pA, pC, pB, pA, pC, pC, pA, pD, pB, pA, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
