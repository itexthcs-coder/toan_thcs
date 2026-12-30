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
def bt_dang10_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    r_10 = random.choice([25, 32, 35, 42])
    bc_10 = random.choice([12, 14, 15, 18]) if r_10 != 42 else random.choice([12, 14, 15])
    r_d = Decimal(str(r_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    ac_d = Decimal('2') * r_d + bc_d
    kq_str = _fmt_dec(ac_d)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.6,1.4);\n'
        '\\coordinate (O) at (2.0,1.4);\n'
        '\\coordinate (B) at (3.4,1.4);\n'
        '\\coordinate (C) at (4.8,1.4);\n'
        '\\draw[line width=1pt] (O) circle (1.4);\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\fill (A) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
        '\\fill (B) circle (1.2pt) node[below right] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC)
    noidungcauhoi = (
        'Cho đường tròn tâm $O$ bán kính $%s\\text{ cm}$. Một đường thẳng đi qua tâm $O$ cắt đường tròn tại hai điểm $%s$ và $%s$ (nên điểm $O$ nằm giữa $%s$ và $%s$). '
        'Trên tia $O%s$ lấy điểm $%s$ sao cho điểm $%s$ nằm giữa $O$ và $%s$, với $%s%s = %s\\text{ cm}$ (như hình vẽ). '
        'Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).\\\\\n%s'
    ) % (_fmt_dec(r_d), pA, pB, pA, pB, pB, pC, pB, pC, pB, pC, _fmt_dec(bc_d), pA, pC, tikz)
    loigiai = (
        'Vì $%s$ và $%s$ cùng nằm trên đường tròn tâm $O$ bán kính $%s\\text{ cm}$ nên $O%s = O%s = %s\\text{ cm}$.\\\\\n'
        'Do các điểm xếp theo thứ tự $%s, O, %s, %s$ nên độ dài đoạn thẳng $%s%s$ là:\\\\\n'
        '$%s%s = %sO + O%s + %s%s = %s + %s + %s = %s\\text{ (cm)}$.'
    ) % (pA, pB, _fmt_dec(r_d), pA, pB, _fmt_dec(r_d), pA, pB, pC, pA, pC, pA, pC, pA, pB, pB, pC, _fmt_dec(r_d), _fmt_dec(r_d), _fmt_dec(bc_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
