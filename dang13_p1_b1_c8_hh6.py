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

def bt_dang13_p1_b1_c8_hh6(self):
    labels = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q', 'x', 'y'], 4)
    p1, p2, c1, c2 = labels[0], labels[1], labels[2], labels[3]
    layout = random.choice([1, 2])
    if layout == 1:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
            '\\draw[line width=1pt] (0,0.8)--(4.8,3.2) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0,0)--(4.8,2.4) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (1.6,3.2)--(4.8,0) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (0,3.2)--(2.4,0) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (p1, p2, c1, c2)
        explain_grid = ('Quan sát lưới ô vuông, đường thẳng $%s$ và đường thẳng $%s$ cùng đi ngang qua $2$ ô vuông rồi lên $1$ ô vuông, nên chúng không cắt nhau (luôn cách đều nhau) và song song với nhau. Hai đường thẳng $%s$ và $%s$ đều cắt các đường thẳng còn lại.' % (p1, p2, c1, c2))
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
            '\\draw[line width=1pt] (0,3.2)--(4.8,0.8) node[right] {$%s$};\n'
            '\\draw[line width=1pt] (0,2.4) node[left] {$%s$} --(4.8,0);\n'
            '\\draw[line width=1pt] (0.8,0)--(4.0,3.2) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (2.4,0) node[below] {$%s$} --(4.8,3.2);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (p1, p2, c1, c2)
        explain_grid = ('Quan sát lưới ô vuông, đường thẳng $%s$ và đường thẳng $%s$ cùng đi ngang qua $2$ ô vuông rồi xuống $1$ ô vuông, nên chúng không có điểm chung nào và song song với nhau. Hai đường thẳng $%s$ và $%s$ đều cắt các đường thẳng còn lại.' % (p1, p2, c1, c2))
    noidungcauhoi = ('Quan sát lưới ô vuông dưới đây. Cặp đường thẳng nào song song với nhau?\\\\\n%s' % tikz)
    da = '$%s$ và $%s$ ($%s // %s$)' % (p1, p2, p1, p2)
    ds = [
        '$%s$ và $%s$ ($%s // %s$)' % (p1, c1, p1, c1),
        '$%s$ và $%s$ ($%s // %s$)' % (p2, c2, p2, c2),
        '$%s$ và $%s$ ($%s // %s$)' % (c1, c2, c1, c2),
    ]
    loigiai = explain_grid
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
