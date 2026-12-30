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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang16_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'I', 'K', 'M', 'N'], 4)
    pA, pB, pI, pK = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(-1.1,2.9) node[above left] {$y$};\n'
        '\\coordinate (A) at (3.2,0);\n'
        '\\coordinate (B) at (-0.65,1.72);\n'
        '\\coordinate (I) at (1.275,0.86);\n'
        '\\coordinate (K) at (-1.5,2.095);\n'
        '\\draw[line width=1pt] (4.3,-0.49)--(-2.1,2.36);\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (I) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (K) circle (1.2pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pI, pK)
    noidungcauhoi = ('Cho góc $xOy$ (không phải góc bẹt), điểm $%s$ thuộc tia $Ox$ (khác $O$) và điểm $%s$ thuộc tia $Oy$ (khác $O$). Lấy điểm $%s$ nằm giữa $%s, %s$ và điểm $%s$ thuộc đường thẳng $%s%s$ nhưng không thuộc đoạn thẳng $%s%s$ (như hình vẽ). Khẳng định nào sau đây đúng?\\\\\n%s' % (pA, pB, pI, pA, pB, pK, pA, pB, pA, pB, tikz))
    da = 'Điểm $%s$ nằm trong góc $xOy$, còn điểm $%s$ không nằm trong góc $xOy$' % (pI, pK)
    ds = [
        'Cả hai điểm $%s$ và $%s$ đều nằm trong góc $xOy$' % (pI, pK),
        'Điểm $%s$ nằm trong góc $xOy$, còn điểm $%s$ không nằm trong góc $xOy$' % (pK, pI),
        'Cả hai điểm $%s$ và $%s$ đều không nằm trong góc $xOy$' % (pI, pK),
    ]
    loigiai = ('Điểm $%s$ nằm trên đoạn thẳng $%s%s$ (và khác $%s, %s$) nên $%s$ nằm trong góc $xOy$. Điểm $%s$ nằm ngoài đoạn thẳng $%s%s$ trên đường thẳng $%s%s$ nên $%s$ nằm ngoài góc, không là điểm trong của góc $xOy$.' % (pI, pA, pB, pA, pB, pI, pK, pA, pB, pA, pB, pK))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
