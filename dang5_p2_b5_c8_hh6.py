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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang5_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F'], 6)
    pIn1, pIn2, pRayX, pRayY, pOut1, pOut2 = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.7,3.1) node[above right] {$y$};\n'
        '\\fill (O) circle (1pt) node[below left] {$O$};\n'
        '\\fill (2.2,1.0) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (3.3,1.6) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (2.8,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.6,1.84) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (0.6,2.1) circle (1.2pt) node[left] {$%s$};\n'
        '\\fill (3.0,-0.8) circle (1.2pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pIn1, pIn2, pRayX, pRayY, pOut1, pOut2)
    noidungcauhoi = ('Quan sát góc $xOy$ và sáu điểm $%s, %s, %s, %s, %s, %s$ (cùng đỉnh $O$) như hình vẽ dưới đây:\\\\\n%s' % (pIn1, pIn2, pRayX, pRayY, pOut1, pOut2, tikz))
    pair1 = (
        ('\\True Hai điểm $%s$ và $%s$ đều là điểm trong của góc $xOy$' % (pIn1, pIn2),
         'Đúng. Cả hai điểm $%s, %s$ đều nằm hẳn bên trong phần góc giới hạn bởi hai tia $Ox, Oy$.' % (pIn1, pIn2)),
        ('Chỉ có duy nhất điểm $%s$ là điểm trong của góc $xOy$' % pIn1,
         'Sai. Điểm $%s$ cũng nằm bên trong góc $xOy$.' % pIn2),
    )
    pair2 = (
        ('\\True Hai điểm $%s$ và $%s$ không phải là điểm trong của góc $xOy$' % (pRayX, pRayY),
         'Đúng. Điểm $%s$ nằm trên cạnh $Ox$, điểm $%s$ nằm trên cạnh $Oy$ nên chúng không phải điểm trong của góc $xOy$.' % (pRayX, pRayY)),
        ('Điểm $%s$ là điểm trong của góc $xOy$ vì khác đỉnh $O$' % pRayX,
         'Sai. Mọi điểm nằm trên cạnh $Ox$ hoặc $Oy$ đều không phải điểm trong của góc $xOy$.' % ()),
    )
    pair3 = (
        ('\\True Hai điểm $%s$ và $%s$ nằm ngoài góc $xOy$, và đỉnh $O$ cũng không phải điểm trong của góc $xOy$' % (pOut1, pOut2),
         'Đúng. Điểm $%s, %s$ nằm ngoài hai cạnh góc và điểm $O$ nằm trên hai cạnh nên không điểm nào là điểm trong.' % (pOut1, pOut2)),
        ('Điểm $%s$ nằm trong góc $xOy$ còn điểm $%s$ nằm ngoài góc $xOy$' % (pOut2, pOut1),
         'Sai. Cả hai điểm $%s$ và $%s$ đều nằm bên ngoài hai cạnh $Ox, Oy$ của góc $xOy$.' % (pOut2, pOut1)),
    )
    pair4 = (
        ('\\True Trong bảy điểm $O, %s, %s, %s, %s, %s, %s$, có đúng $2$ điểm trong của góc $xOy$' % (pIn1, pIn2, pRayX, pRayY, pOut1, pOut2),
         'Đúng. Chỉ có hai điểm $%s$ và $%s$ nằm trong góc $xOy$; năm điểm còn lại hoặc nằm trên cạnh hoặc nằm ngoài góc.' % (pIn1, pIn2)),
        ('Có tất cả $4$ điểm trong của góc $xOy$ trên hình vẽ' % (),
         'Sai. Không tính các điểm trên cạnh $Ox, Oy$ ($O, %s, %s$) và các điểm bên ngoài ($%s, %s$), chỉ có $2$ điểm trong là $%s, %s$.' % (pRayX, pRayY, pOut1, pOut2, pIn1, pIn2)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
