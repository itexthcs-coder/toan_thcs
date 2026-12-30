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


def bt_dang9_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q', 'O'], 9)
    pA, pB, pC, pD, pM, pN, pP, pQ, pO = pts
    a = random.choice([2, 3, 4])
    b = random.choice([2, 3, 4])
    ab = 2 * a
    bc = 2 * b
    ans = 2 * (a + b)
    kq_str = str(ans)
    # Fixed 6x4 rectangle grid on TikZ with edge scale matching 1 unit per square
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, line width=0.5pt] (0,0) grid (6,4);\n'
        '\\draw[line width=1pt] (0,0)--(6,0)--(6,4)--(0,4)--cycle;\n'
        '\\draw[line width=1pt] (3,0)--(3,4);\n'
        '\\draw[line width=1pt] (0,2)--(6,2);\n'
        '\\fill (0,4) circle (1.3pt) node[above left] {$%s$};\n'
        '\\fill (6,4) circle (1.3pt) node[above right] {$%s$};\n'
        '\\fill (6,0) circle (1.3pt) node[below right] {$%s$};\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$%s$};\n'
        '\\fill (3,4) circle (1.3pt) node[above] {$%s$};\n'
        '\\fill (6,2) circle (1.3pt) node[right] {$%s$};\n'
        '\\fill (3,0) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (0,2) circle (1.3pt) node[left] {$%s$};\n'
        '\\fill (3,2) circle (1.3pt) node[above right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pM, pN, pP, pQ, pO)
    noidungcauhoi = ('Cho hình chữ nhật $%s%s%s%s$ có $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Gọi $%s, %s, %s, %s$ lần lượt là trung điểm của bốn cạnh $%s%s, %s%s, %s%s, %s%s$; và $%s$ là giao điểm của hai đoạn thẳng $%s%s$ và $%s%s$ (như hình vẽ minh họa).\\\n%sBiết $%s$ đồng thời là trung điểm của $%s%s$ và $%s%s$, hãy tính tổng độ dài $%s%s + %s%s + %s%s + %s%s$ (đơn vị: $\\text{cm}$).' % (pA, pB, pC, pD, pA, pB, ab, pB, pC, bc, pM, pN, pP, pQ, pA, pB, pB, pC, pC, pD, pD, pA, pO, pM, pP, pQ, pN, tikz, pO, pM, pP, pQ, pN, pO, pM, pO, pN, pO, pP, pO, pQ))
    loigiai = ('Trong hình chữ nhật $%s%s%s%s$, hai đoạn thẳng nối trung điểm các cạnh đối có độ dài bằng hai cạnh tương ứng: $%s%s = %s%s = %d\\text{ cm}$ và $%s%s = %s%s = %d\\text{ cm}$.\\\nVì $%s$ là trung điểm của cả $%s%s$ và $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ cm}$ và $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ cm}$.\\\nVậy $%s%s + %s%s + %s%s + %s%s = %d + %d + %d + %d = %d\\text{ (cm)}$.' % (pA, pB, pC, pD, pM, pP, pB, pC, bc, pQ, pN, pA, pB, ab, pO, pM, pP, pQ, pN, pO, pM, pO, pP, bc, b, pO, pQ, pO, pN, ab, a, pO, pM, pO, pN, pO, pP, pO, pQ, b, a, b, a, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
