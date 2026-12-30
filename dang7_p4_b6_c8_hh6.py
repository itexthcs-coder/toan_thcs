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


def bt_dang7_p4_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'K')])
    pA, pB, pC, pD = pts
    ang_dbc = random.choice([15, 20, 25])
    ang_abd = 60 - ang_dbc
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (A) at (1.8,3.12);\n'
        '\\coordinate (D) at (1.8,0.65);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D)--(B);\n'
        '\\draw[line width=1pt] (D)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = (
        'Trong hình vẽ dưới đây, cho tam giác đều $%s%s%s$ (ba góc đều bằng $60^\\circ$), điểm $%s$ nằm hoàn toàn bên trong tam giác và góc $\\widehat{%s%s%s} = %d^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên $3$ góc có số đo bằng $60^\\circ$ trên hình vẽ. Điểm $%s$ có nằm trong góc $\\widehat{%s%s%s}$ không? Điểm $%s$ có nằm trong góc $\\widehat{%s%s%s}$ không? Giải thích.\n'
        '\\item Tính số đo góc $\\widehat{%s%s%s}$ và sắp xếp ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$ theo thứ tự tăng dần.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pD, pB, pC, ang_dbc, tikz, pD, pA, pB, pC, pC, pA, pD, pB, pA, pB, pD, pD, pB, pC, pA, pB, pD, pA, pB, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ba góc có số đo bằng $60^\\circ$ là ba góc của tam giác đều: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        '- Điểm $%s$ nằm bên trong tam giác $%s%s%s$ nên $%s$ nằm trong góc $\\widehat{%s%s%s}$.\\\\\n'
        '- Nếu kéo dài hai cạnh $%s%s$ và $%s%s$ của góc $\\widehat{%s%s%s}$, điểm $%s$ không nằm trong phần giới hạn bởi hai tia $%s%s$ và $%s%s$, nên điểm $%s$ không nằm trong góc $\\widehat{%s%s%s}$.\n'
        '\\item Vì tia $%s%s$ nằm trong góc $\\widehat{%s%s%s} = 60^\\circ$ nên số đo góc $\\widehat{%s%s%s}$ là: $60^\\circ - %d^\\circ = %d^\\circ$.\\\\\n'
        'Vì $%d^\\circ < %d^\\circ < 60^\\circ$, thứ tự tăng dần là: $\\widehat{%s%s%s} < \\widehat{%s%s%s} < \\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pB, pC, pA, pC, pA, pB, pD, pA, pB, pC, pD, pA, pB, pC, pD, pA, pD, pB, pA, pD, pB, pC, pD, pA, pD, pB, pC, pA, pD, pB, pB, pD, pA, pB, pC, pA, pB, pD, ang_dbc, ang_abd, ang_dbc, ang_abd, pD, pB, pC, pA, pB, pD, pA, pB, pC)
    return _p4_wrap(noidungcauhoi, loigiai)
