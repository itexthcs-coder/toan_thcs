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


def bt_dang1_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    r1, r2 = random.choice([('x', 'y'), ('m', 'n'), ('a', 'b')])
    pts = random.sample(['A', 'B', 'C', 'D', 'P', 'Q'], 4)
    pA, pB, pP, pQ = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.4,0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.1,2.7) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (0.55,0) arc (0:41:0.55);\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (2.6,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.85,1.61) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (2.7,1.2) circle (1.2pt) node[right] {$%s$};\n'
        '\\fill (0.6,1.9) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (r1, r2, v, pA, pB, pP, pQ)
    noidungcauhoi = (
        'Cho góc $%s%s%s$ (không phải góc bẹt). Lấy điểm $%s$ thuộc tia $%s%s$ (khác $%s$) và điểm $%s$ thuộc tia $%s%s$ (khác $%s$); lấy điểm $%s$ nằm trong góc $%s%s%s$ và điểm $%s$ nằm ngoài góc $%s%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình minh họa theo đúng mô tả trên, chỉ rõ đỉnh và hai cạnh của góc $%s%s%s$.\n'
        '\\item Viết tất cả các cách gọi tên (kí hiệu) khác nhau của góc $%s%s%s$ thông qua các chữ cái đã cho và cho biết điểm nào trong các điểm $%s, %s, %s, %s, %s$ là điểm trong của góc $%s%s%s$.\n'
        '\\end{enumEX}'
    ) % (r1, v, r2, pA, v, r1, v, pB, v, r2, v, pP, r1, v, r2, pQ, r1, v, r2, r1, v, r2, r1, v, r2, v, pA, pB, pP, pQ, r1, v, r2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Góc $%s%s%s$ có đỉnh là $%s$ và hai cạnh là hai tia $%s%s, %s%s$.\n'
        '\\item Các cách kí hiệu của góc $%s%s%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s}$.\\\\\n'
        'Trong năm điểm $%s, %s, %s, %s, %s$, chỉ có điểm $%s$ là điểm trong của góc $%s%s%s$ (còn $%s, %s, %s$ nằm trên cạnh góc, $%s$ nằm ngoài góc).\n'
        '\\end{enumEX}'
    ) % (tikz, r1, v, r2, v, v, r1, v, r2, r1, v, r2, r1, v, r2, r2, v, r1, pA, v, pB, pB, v, pA, v, v, pA, pB, pP, pQ, pP, r1, v, r2, v, pA, pB, pQ)
    return _p4_wrap(noidungcauhoi, loigiai)
