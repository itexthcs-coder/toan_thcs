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

def bt_dang10_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 5)
    p1, p2, p3, q1, q2 = pts[0], pts[1], pts[2], pts[3], pts[4]
    d = random.choice(['a', 'b', 'd', 'm', 'n'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P1) at (1.2,1.2);\n'
        '\\coordinate (P2) at (2.8,1.2);\n'
        '\\coordinate (P3) at (4.4,1.2);\n'
        '\\coordinate (Q1) at (2.0,2.2);\n'
        '\\coordinate (Q2) at (3.8,0.2);\n'
        '\\draw[line width=1pt] (0,1.2)--(5.8,1.2) node[right] {$%s$};\n'
        '\\fill (P1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P3) circle (1pt) node[below] {$%s$};\n'
        '\\fill (Q1) circle (1pt) node[above] {$%s$};\n'
        '\\fill (Q2) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, p1, p2, p3, q1, q2)
    mode = random.choice(['ask_true', 'ask_false'])
    p_pick = random.choice([p1, p2, p3])
    q_pick = random.choice([q1, q2])
    if mode == 'ask_true':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Khẳng định nào sau đây \\textbf{đúng}?\\\\\n%s' % tikz)
        da = '$%s \\in %s$ và $%s \\notin %s$' % (p_pick, d, q_pick, d)
        ds = [
            '$%s \\notin %s$ và $%s \\in %s$' % (p_pick, d, q_pick, d),
            '$%s \\in %s$ và $%s \\in %s$' % (p_pick, d, q_pick, d),
            '$%s \\notin %s$ và $%s \\notin %s$' % (p_pick, d, q_pick, d),
        ]
        loigiai = ('Quan sát hình vẽ ta thấy điểm $%s$ nằm trên đường thẳng $%s$ nên $%s \\in %s$; điểm $%s$ không nằm trên đường thẳng $%s$ nên $%s \\notin %s$.' % (p_pick, d, p_pick, d, q_pick, d, q_pick, d))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Khẳng định nào sau đây \\textbf{sai}?\\\\\n%s' % tikz)
        q_other = q2 if q_pick == q1 else q1
        da = '$%s \\in %s$' % (q_pick, d)
        ds = [
            '$%s \\in %s$' % (p_pick, d),
            '$%s \\notin %s$' % (q_pick, d),
            '$%s \\notin %s$' % (q_other, d),
        ]
        loigiai = ('Quan sát hình vẽ ta thấy ba điểm $%s, %s, %s$ nằm trên đường thẳng $%s$ nên $%s \\in %s$; hai điểm $%s, %s$ không nằm trên đường thẳng $%s$ nên $%s \\notin %s$ và $%s \\notin %s$. Vậy khẳng định $%s \\in %s$ là sai.' % (p1, p2, p3, d, p_pick, d, q1, q2, d, q1, d, q2, d, q_pick, d))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
