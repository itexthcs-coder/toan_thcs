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

def bt_dang19_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (2.4,2.6);\n'
        '\\coordinate (B) at (0.8,0.6);\n'
        '\\coordinate (C) at (4.2,0.6);\n'
        '\\fill (A) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\draw[line width=1pt] (A)--(B) (B)--(C) (C)--(A);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC)
    mode = random.choice(['count_rays', 'common_pt'])
    if mode == 'count_rays':
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ không thẳng hàng. Hỏi có tất cả bao nhiêu tia phân biệt, mỗi tia có gốc là một điểm trong ba điểm đó và đi qua một điểm khác trong hai điểm còn lại?' % (pA, pB, pC))
        da = '$6$ tia'
        ds = ['$3$ tia', '$4$ tia', '$9$ tia']
        loigiai = ('Với ba điểm không thẳng hàng $%s, %s, %s$, có $6$ tia thỏa mãn đề bài là: tia $%s%s$, tia $%s%s$, tia $%s%s$, tia $%s%s$, tia $%s%s$ và tia $%s%s$.' % (pA, pB, pC, pA, pB, pA, pC, pB, pA, pB, pC, pC, pA, pC, pB))
    else:
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ không thẳng hàng như hình vẽ minh họa và xét sáu tia $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$. Cặp tia nào sau đây \\textbf{khác gốc} và có đúng một điểm chung?\\\\\n%s' % (pA, pB, pC, pA, pB, pA, pC, pB, pA, pB, pC, pC, pA, pC, pB, tikz))
        da = 'Tia $%s%s$ và tia $%s%s$' % (pA, pB, pC, pB)
        ds = [
            'Tia $%s%s$ và tia $%s%s$' % (pA, pB, pA, pC),
            'Tia $%s%s$ và tia $%s%s$' % (pA, pB, pB, pA),
            'Tia $%s%s$ và tia $%s%s$' % (pB, pC, pC, pB),
        ]
        loigiai = ('Tia $%s%s$ (gốc $%s$) và tia $%s%s$ (gốc $%s$) có hai gốc khác nhau và chỉ có đúng $1$ điểm chung duy nhất là điểm $%s$. Hai tia $%s%s$ và $%s%s$ có cùng gốc $%s$; cặp $%s%s$ và $%s%s$ có vô số điểm chung (mọi điểm giữa $%s$ và $%s$).' % (pA, pB, pA, pC, pB, pC, pB, pA, pB, pA, pC, pA, pA, pB, pB, pA, pA, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
