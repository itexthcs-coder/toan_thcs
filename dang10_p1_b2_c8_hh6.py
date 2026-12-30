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

def bt_dang10_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    p1, p2, p3, p4 = pts
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P1) at (1.0,1.0);\n'
        '\\coordinate (P2) at (2.2,1.0);\n'
        '\\coordinate (P3) at (3.4,1.0);\n'
        '\\coordinate (P4) at (4.6,1.0);\n'
        '\\draw[line width=1pt] (0.1,1.0)--(5.5,1.0);\n'
        '\\node[left] at (0.1,1.0) {$%s$};\n'
        '\\node[right] at (5.5,1.0) {$%s$};\n'
        '\\fill (P1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P3) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P4) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (lx, ly, p1, p2, p3, p4)
    variant = random.choice([1, 2])
    if variant == 1:
        noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ cùng thuộc đường thẳng $%s%s$ như hình vẽ dưới đây. Khẳng định nào sau đây \\textbf{đúng}?\\\\\n%s' % (p1, p2, p3, p4, lx, ly, tikz))
        da = 'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (p1, p3, p4)
        ds = [
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (p4, p1, p3),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p2, p3, p4),
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (p1, p4, p2),
        ]
        loigiai = ('Quan sát thứ tự bốn điểm $%s, %s, %s, %s$ trên đường thẳng $%s%s$, cả hai điểm $%s$ và $%s$ đều nằm về bên trái điểm $%s$ nên chúng nằm cùng phía đối với điểm $%s$.' % (p1, p2, p3, p4, lx, ly, p1, p3, p4, p4))
    else:
        noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ cùng thuộc đường thẳng $%s%s$ như hình vẽ dưới đây. Khẳng định nào sau đây \\textbf{đúng}?\\\\\n%s' % (p1, p2, p3, p4, lx, ly, tikz))
        da = 'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p1, p4, p3)
        ds = [
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (p1, p2, p4),
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (p1, p4, p2),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p3, p4, p1),
        ]
        loigiai = ('Quan sát hình vẽ, điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, nên hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$.' % (p3, p1, p4, p1, p4, p3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
