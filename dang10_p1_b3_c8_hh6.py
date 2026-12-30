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
def bt_dang10_p1_b3_c8_hh6(self):
    pts = random.sample(['M', 'N', 'P', 'A', 'B', 'C'], 3)
    pM, pN, pP = pts
    r_val = random.choice([3, 4, 5, 6, 7])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.0,1.6);\n'
        '\\coordinate (M) at (0.7,2.09);\n'
        '\\coordinate (N) at (3.25,2.2);\n'
        '\\coordinate (P) at (3.9,0.7);\n'
        '\\draw[line width=1pt] (O) circle (1.39);\n'
        '\\draw[line width=1pt] (O)--(M);\n'
        '\\draw[line width=1pt] (O)--(N);\n'
        '\\draw[line width=1pt, dashed] (O)--(P);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (M) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (P) circle (1pt) node[right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP)
    noidungcauhoi = ('Cho đường tròn tâm $O$ bán kính $%d\\text{ cm}$. Lấy hai điểm $%s, %s$ nằm trên đường tròn và điểm $%s$ nằm ngoài đường tròn (như hình vẽ). Khẳng định nào sau đây đúng?\\\\\n%s' % (r_val, pM, pN, pP, tikz))
    da = '$O%s = O%s = %d\\text{ cm}$' % (pM, pN, r_val)
    ds = [
        '$O%s > O%s$' % (pM, pN),
        '$O%s < O%s$' % (pM, pN),
        '$O%s = O%s = %d\\text{ cm}$' % (pM, pP, r_val),
    ]
    loigiai = ('Vì hai điểm $%s$ và $%s$ đều nằm trên đường tròn tâm $O$ bán kính $%d\\text{ cm}$ nên độ dài hai bán kính bằng nhau: $O%s = O%s = %d\\text{ cm}$. Điểm $%s$ nằm ngoài đường tròn nên $O%s > O%s$.' % (pM, pN, r_val, pM, pN, r_val, pP, pP, pM))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
