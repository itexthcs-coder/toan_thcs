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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang8_p3_b6_c8_hh6(self):
    pts = random.choice([('M', 'N', 'P', 'Q'), ('A', 'B', 'C', 'D')])
    pM, pN, pP, pQ = pts
    a1 = random.choice([14, 16, 18, 22])
    a2 = random.choice([25, 28, 32, 35])
    ans = 90 - a1 - a2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (0,0);\n'
        '\\coordinate (Q) at (2.8,0);\n'
        '\\coordinate (P) at (2.8,2.8);\n'
        '\\coordinate (N) at (0,2.8);\n'
        '\\coordinate (A) at (0.8,2.8);\n'
        '\\coordinate (C) at (2.8,1.3);\n'
        '\\draw[line width=1pt] (M)--(Q)--(P)--(N)--cycle;\n'
        '\\draw[line width=1pt] (M)--(A);\n'
        '\\draw[line width=1pt] (M)--(C);\n'
        '\\fill (M) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (Q) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    noidungcauhoi = ('Cho hình vuông $%s%s%s%s$ như hình vẽ dưới đây, với $A$ nằm trên cạnh $%s%s$ và $C$ nằm trên cạnh $%s%s$ sao cho $\\widehat{%s%sA} = %d^\\circ$ và $\\widehat{C%s%s} = %d^\\circ$. Tính số đo góc $\\widehat{A%sC}$ theo đơn vị độ.\\\\\n%s' % (pM, pN, pP, pQ, pN, pP, pP, pQ, pN, pM, a1, pM, pQ, a2, pM, tikz))
    kq_str = str(ans)
    loigiai = ('Vì $%s%s%s%s$ là hình vuông nên $\\widehat{%s%s%s} = 90^\\circ$.\\\\\nHai tia $%sA$ và $%sC$ chia góc vuông $\\widehat{%s%s%s}$ thành ba góc có tổng số đo bằng $90^\\circ$.\\\\\nVậy số đo góc $\\widehat{A%sC}$ là: $90^\\circ - %d^\\circ - %d^\\circ = %d^\\circ$.\\\\\nĐáp án: $%d$.' % (pM, pN, pP, pQ, pN, pM, pQ, pM, pM, pN, pM, pQ, pM, a1, a2, ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
