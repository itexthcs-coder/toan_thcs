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


def bt_dang3_p4_b6_c8_hh6(self):
    v = random.choice(['O', 'I'])
    pA, pB = random.sample(['A', 'B', 'M', 'N'], 2)
    a1 = random.choice([30, 35, 40])
    b1 = random.choice([25, 45, 50])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.8,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.8,0) node[right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,2.4) node[above] {$z$};\n'
        '\\draw[line width=1pt] (0.3,0)--(0.3,0.3)--(0,0.3);\n'
        '\\coordinate (A) at (-1.5,1.2);\n'
        '\\coordinate (B) at (1.3,1.5);\n'
        '\\draw[line width=1pt, dashed, ->] (O)--(-2.1,1.68);\n'
        '\\draw[line width=1pt, dashed, ->] (O)--(1.8,2.08);\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v, pA, pB)
    ang_xob = 180 - b1
    ang_yoa = 180 - a1
    ang_aob = 180 - a1 - b1
    noidungcauhoi = (
        'Cho hình vẽ dưới đây với hai tia đối nhau $%sx, %sy$, tia $%sz$ vuông góc với đường thẳng $xy$ ($\\widehat{x%sz} = \\widehat{y%sz} = 90^\\circ$). Lấy điểm $%s$ nằm trong góc $\\widehat{x%sz}$ sao cho $\\widehat{x%s%s} = %d^\\circ$ và điểm $%s$ nằm trong góc $\\widehat{y%sz}$ sao cho $\\widehat{y%s%s} = %d^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định xem hai góc $\\widehat{x%s%s}$ và $\\widehat{y%s%s}$ thuộc loại góc nào và giải thích vì sao.\n'
        '\\item Tính số đo các góc $\\widehat{%s%sz}$, $\\widehat{%s%sz}$, $\\widehat{%s%s%s}$ và $\\widehat{x%s%s}$, từ đó chỉ ra góc tù và góc nhọn trong các góc vừa tính.\n'
        '\\end{enumEX}'
    ) % (v, v, v, v, v, pA, v, v, pA, a1, pB, v, v, pB, b1, tikz, v, pB, v, pA, pA, v, pB, v, pA, v, pB, v, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trong góc $\\widehat{y%sz}$ nên tia $%s%s$ nằm về phía bên kia của tia $%sz$ so với tia $%sx$, suy ra góc $\\widehat{x%s%s}$ lớn hơn góc vuông $\\widehat{x%sz} = 90^\\circ$ và nhỏ hơn góc bẹt $\\widehat{x%sy} = 180^\\circ$, nên $\\widehat{x%s%s}$ là góc tù.\\\\\n'
        'Tương tự, vì $%s$ nằm trong góc $\\widehat{x%sz}$ nên $\\widehat{y%s%s}$ lớn hơn $\\widehat{y%sz} = 90^\\circ$ và nhỏ hơn $\\widehat{y%sx} = 180^\\circ$, nên $\\widehat{y%s%s}$ cũng là góc tù.\n'
        '\\item Ta có:\\\\\n'
        '- $\\widehat{%s%sz} = 90^\\circ - %d^\\circ = %d^\\circ$ (góc nhọn);\\\\\n'
        '- $\\widehat{%s%sz} = 90^\\circ - %d^\\circ = %d^\\circ$ (góc nhọn);\\\\\n'
        '- $\\widehat{%s%s%s} = %d^\\circ + %d^\\circ = %d^\\circ$ (%s);\\\\\n'
        '- $\\widehat{x%s%s} = 180^\\circ - %d^\\circ = %d^\\circ$ (góc tù).\n'
        '\\end{enumEX}'
    ) % (pB, v, v, pB, v, v, v, pB, v, v, v, pB, pA, v, v, pA, v, v, v, pA, pA, v, a1, 90 - a1, pB, v, b1, 90 - b1, pA, v, pB, 90 - a1, 90 - b1, ang_aob, ('góc nhọn' if ang_aob < 90 else ('góc vuông' if ang_aob == 90 else 'góc tù')), v, pB, b1, ang_xob)
    return _p4_wrap(noidungcauhoi, loigiai)
