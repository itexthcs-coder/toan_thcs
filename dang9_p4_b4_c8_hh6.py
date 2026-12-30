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


def bt_dang9_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pN, pM, pC, pB = pts
    k = random.choice([2, 3, 4])
    cb = random.choice([2, 4, 6])
    ac = k * cb
    ab = ac + cb
    am = Decimal(str(ab)) / Decimal('2')
    an = Decimal(str(ac)) / Decimal('2')
    mn = am - an
    nc = an
    mc = ac - am
    s_am = _fmt_dec(am)
    s_an = _fmt_dec(an)
    s_mn = _fmt_dec(mn)
    s_mc = _fmt_dec(mc)
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Trên đoạn thẳng $%s%s$ lấy điểm $%s$ sao cho $%s%s = %d \\cdot %s%s$. Gọi $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài hai đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\item Giải thích vì sao điểm $%s$ nằm giữa $%s$ và $%s$. Tính độ dài các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, ab, pA, pB, pC, pA, pC, k, pC, pB, pM, pN, pA, pB, pA, pC, pA, pC, pC, pB, pM, pN, pC, pM, pN, pM, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trên đoạn thẳng $%s%s$ nên $%s%s + %s%s = %s%s = %d\\text{ cm}$.\\\n'
        'Thay $%s%s = %d \\cdot %s%s$ vào ta được: $(%d + 1)%s%s = %d$, suy ra $%s%s = \\dfrac{%d}{%d} = %d\\text{ (cm)}$ và $%s%s = %d \\cdot %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ cm}$.\\\n'
        'Vì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ cm}$.\\\n'
        'Trên tia $%s%s$, ta có $%s%s < %s%s < %s%s$ ($%s < %s < %d$) nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\n'
        'Suy ra $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$ và $%s%s = %s%s - %s%s = %d - %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pC, pA, pB, pA, pC, pC, pB, pA, pB, ab, pA, pC, k, pC, pB, k, pC, pB, ab, pC, pB, ab, k + 1, cb, pA, pC, k, cb, ac, pM, pA, pB, pA, pM, ab, s_am, pN, pA, pC, pA, pN, ac, s_an, pA, pB, pA, pN, pA, pM, pA, pC, s_an, s_am, ac, pM, pN, pC, pM, pN, pA, pM, pA, pN, s_am, s_an, s_mn, pM, pC, pA, pC, pA, pM, ac, s_am, s_mc)
    return _p4_wrap(noidungcauhoi, loigiai)
