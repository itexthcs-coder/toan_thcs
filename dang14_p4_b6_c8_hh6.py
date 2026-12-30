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


def bt_dang14_p4_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D', 'E'), ('M', 'N', 'P', 'Q', 'K')])
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.8,0);\n'
        '\\coordinate (C) at (2.8,2.8);\n'
        '\\coordinate (D) at (0,2.8);\n'
        '\\coordinate (E) at (1.4,2.42);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(E)--(B);\n'
        '\\draw[line width=1pt] (D)--(E)--(C);\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below=6pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE)
    noidungcauhoi = (
        'Cho hình vuông $%s%s%s%s$ (các góc bằng $90^\\circ$) và tam giác đều $%s%s%s$ (các góc bằng $60^\\circ$) dựng bên trong hình vuông, rồi nối $%s%s, %s%s$ như hình vẽ dưới đây.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, cho biết chúng thuộc loại góc nào.\n'
        '\\item So sánh hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$, đồng thời chỉ ra điểm $%s$ nằm trong những góc nào trong bốn góc của hình vuông $%s%s%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pB, pE, pD, pE, pC, pE, tikz, pD, pA, pE, pC, pB, pE, pD, pA, pE, pE, pA, pB, pE, pA, pB, pC, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s%s%s%s$ là hình vuông nên $\\widehat{%s%s%s} = \\widehat{%s%s%s} = 90^\\circ$; tam giác $%s%s%s$ đều nên $\\widehat{%s%s%s} = \\widehat{%s%s%s} = 60^\\circ$.\\\\\n'
        'Suy ra: $\\widehat{%s%s%s} = 90^\\circ - 60^\\circ = 30^\\circ$ và $\\widehat{%s%s%s} = 90^\\circ - 60^\\circ = 30^\\circ$. Cả hai góc đều là góc nhọn.\n'
        '\\item Vì $30^\\circ < 60^\\circ$ nên $\\widehat{%s%s%s} < \\widehat{%s%s%s}$.\\\\\n'
        'Vì $%s$ nằm hoàn toàn bên trong hình vuông $%s%s%s%s$ nên $%s$ là điểm trong của cả bốn góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pD, pA, pB, pC, pB, pA, pA, pB, pE, pE, pA, pB, pE, pB, pA, pD, pA, pE, pC, pB, pE, pD, pA, pE, pE, pA, pB, pE, pA, pB, pC, pD, pE, pD, pA, pB, pA, pB, pC, pB, pC, pD, pC, pD, pA)
    return _p4_wrap(noidungcauhoi, loigiai)
