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


def bt_dang3_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    rays = random.choice([('x', 'y', 'z'), ('m', 'n', 'p')])
    r1, r2, r3 = rays
    pts = random.sample(['A', 'B', 'K'], 3)
    pA, pB, pK = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.3,0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.4,2.2) node[above right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(0.9,3.2) node[above] {$%s$};\n'
        '\\coordinate (A) at (3.0,0);\n'
        '\\coordinate (B) at (0.67,2.4);\n'
        '\\coordinate (K) at (1.98,1.28);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (K) circle (1pt) node[above=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (r1, r2, r3, v, pA, pB, pK)
    noidungcauhoi = (
        'Quan sát hình vẽ gồm ba tia chung gốc $%s%s, %s%s, %s%s$, đoạn thẳng nối $%s \\in %s%s$ với $%s \\in %s%s$ cắt tia $%s%s$ tại điểm $%s$ (khác $%s$) như dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đọc tên tất cả các góc có đỉnh $%s$ trên hình vẽ và cho biết từng cặp góc nào có chung một cạnh.\n'
        '\\item Điểm $%s$ là điểm trong của góc nào và không phải là điểm trong của những góc nào trên hình vẽ? Vì sao?\n'
        '\\end{enumEX}'
    ) % (v, r1, v, r2, v, r3, pA, v, r1, pB, v, r3, v, r2, pK, v, tikz, v, pK)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ có $3$ góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        '- Cặp $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có cạnh chung là tia $%s%s$;\\\\\n'
        '- Cặp $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có cạnh chung là tia $%s%s$;\\\\\n'
        '- Cặp $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có cạnh chung là tia $%s%s$.\n'
        '\\item Vì $%s$ nằm giữa $%s \\in %s%s$ và $%s \\in %s%s$ nên $%s$ là điểm trong của góc $\\widehat{%s%s%s}$.\\\\\n'
        'Tuy nhiên, vì $%s$ nằm trên tia $%s%s$ (là cạnh chung của hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$) nên $%s$ không phải là điểm trong của $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (v, r1, v, r2, r2, v, r3, r1, v, r3, r1, v, r2, r2, v, r3, v, r2, r1, v, r2, r1, v, r3, v, r1, r2, v, r3, r1, v, r3, v, r3, pK, pA, v, r1, pB, v, r3, pK, r1, v, r3, pK, v, r2, r1, v, r2, r2, v, r3, pK, r1, v, r2, r2, v, r3)
    return _p4_wrap(noidungcauhoi, loigiai)
