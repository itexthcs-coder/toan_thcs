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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p4_b6_c8_hh6(self):
    pts = random.choice([('M', 'N', 'P', 'Q'), ('A', 'B', 'C', 'D')])
    pM, pN, pP, pQ = pts
    a1 = random.choice([15, 18, 20])
    a2 = random.choice([25, 30, 32])
    mid = 90 - a1 - a2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (0,0);\n'
        '\\coordinate (Q) at (2.8,0);\n'
        '\\coordinate (P) at (2.8,2.8);\n'
        '\\coordinate (N) at (0,2.8);\n'
        '\\coordinate (A) at (0.8,2.8);\n'
        '\\coordinate (C) at (2.8,1.35);\n'
        '\\draw[line width=1pt] (M)--(Q)--(P)--(N)--cycle;\n'
        '\\draw[line width=1pt] (M)--(A);\n'
        '\\draw[line width=1pt] (M)--(C);\n'
        '\\fill (M) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (Q) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above] {$K$};\n'
        '\\fill (C) circle (1pt) node[right] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    ordered = sorted([(a1, '\\widehat{%s%sK}' % (pN, pM)), (mid, '\\widehat{K%sH}' % pM), (a2, '\\widehat{H%s%s}' % (pM, pQ))], key=lambda t: t[0])
    noidungcauhoi = (
        'Cho hình vuông $%s%s%s%s$ với $K$ nằm giữa $%s, %s$ và $H$ nằm giữa $%s, %s$ như hình vẽ dưới đây, biết $\\widehat{%s%sK} = %d^\\circ$ và $\\widehat{H%s%s} = %d^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên hai điểm (trong các điểm đã đặt tên trên hình) nằm trong góc $\\widehat{K%sH}$ và tính số đo góc $\\widehat{K%sH}$.\n'
        '\\item Sắp xếp các góc $\\widehat{%s%sK}$, $\\widehat{K%sH}$ và $\\widehat{H%s%s}$ theo thứ tự số đo tăng dần.\n'
        '\\end{enumEX}'
    ) % (pM, pN, pP, pQ, pN, pP, pP, pQ, pN, pM, a1, pM, pQ, a2, tikz, pM, pM, pN, pM, pM, pM, pQ)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tia $%s%s$ đi qua đoạn thẳng nối hai cạnh của góc $\\widehat{K%sH}$, còn hai điểm $K, H$ nằm trên hai cạnh của góc đó, nên điểm nằm trong góc $\\widehat{K%sH}$ trên hình vẽ là điểm $%s$ (nếu xét cả giao điểm $I$ của $%s%s$ với $KH$ thì $I$ cũng là điểm trong của góc $\\widehat{K%sH}$).\\\\\n'
        'Vì $%s%s%s%s$ là hình vuông nên $\\widehat{%s%s%s} = 90^\\circ$. Do đó:\\\\\n'
        '$\\widehat{K%sH} = 90^\\circ - %d^\\circ - %d^\\circ = %d^\\circ$.\n'
        '\\item Vì $%d^\\circ < %d^\\circ < %d^\\circ$, thứ tự số đo tăng dần là: $%s < %s < %s$.\n'
        '\\end{enumEX}'
    ) % (pM, pP, pM, pM, pP, pM, pP, pM, pM, pN, pP, pQ, pN, pM, pQ, pM, a1, a2, mid, ordered[0][0], ordered[1][0], ordered[2][0], ordered[0][1], ordered[1][1], ordered[2][1])
    return _p4_wrap(noidungcauhoi, loigiai)
