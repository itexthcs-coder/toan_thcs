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

def bt_dang20_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (1.5,1.0);\n'
        '\\coordinate (C) at (4.5,1.0);\n'
        '\\coordinate (A) at (3.0,2.8);\n'
        '\\draw[line width=1pt] (0.3,1.0)--(5.7,1.0);\n'
        '\\draw[line width=1pt] (0.9,0.28)--(3.6,3.52);\n'
        '\\draw[line width=1pt] (2.4,3.52)--(5.1,0.28);\n'
        '\\fill (A) circle (1pt) node[right=3pt] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC)
    mode = random.choice(['count_12', 'which_true'])
    if mode == 'count_12':
        noidungcauhoi = ('Quan sát hình vẽ gồm ba đường thẳng cắt nhau tại ba điểm $%s, %s, %s$. Có tất cả bao nhiêu tia phân biệt nằm trên các đường thẳng đó và có gốc là một trong ba điểm $%s, %s, %s$?\\\\\n%s' % (pA, pB, pC, pA, pB, pC, tikz))
        da = '$12$ tia'
        ds = ['$6$ tia', '$9$ tia', '$3$ tia']
        loigiai = ('Trên mỗi đường thẳng trong $3$ đường thẳng có $2$ điểm được đánh dấu; mỗi điểm tạo thành $2$ tia đối nhau nằm trên đường thẳng đó, nên trên mỗi đường thẳng có $4$ tia. Tổng cộng có $3 \\cdot 4 = 12$ tia phân biệt.' % ())
    else:
        noidungcauhoi = ('Quan sát hình vẽ gồm ba đường thẳng cắt nhau tại $%s, %s, %s$. Khẳng định nào sau đây \\textbf{đúng}?\\\\\n%s' % (pA, pB, pC, tikz))
        da = 'Mọi điểm nằm trên tia đối của tia $%s%s$ đều thuộc tia $%s%s$' % (pA, pB, pB, pA)
        ds = [
            'Tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pA, pB, pB, pA),
            'Tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pA, pB, pA, pC),
            'Tia $%s%s$ và tia $%s%s$ là hai tia trùng nhau' % (pB, pC, pC, pB),
        ]
        loigiai = ('Trên đường thẳng $%s%s$, tia đối của tia $%s%s$ có gốc $%s$ và đi ngược phía với $%s$, còn tia $%s%s$ đi từ $%s$ qua $%s$ kéo dài mãi về phía đó nên mọi điểm thuộc tia đối của tia $%s%s$ đều thuộc tia $%s%s$.' % (pA, pB, pA, pB, pA, pB, pB, pA, pB, pA, pA, pB, pB, pA))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
