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


def bt_dang1_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 5)
    pA, pN, pM, pP, pB = pts
    # AB = 8*u, AM = MB = 4*u, AN = NM = 2*u => NB = 6*u => PB = 3*u
    u_10 = random.choice([5, 10, 15, 20, 25, 30])
    u = Decimal(str(u_10)) / Decimal('10')
    pb = 3 * u
    ab = 8 * u
    nb = 6 * u
    am = 4 * u
    s_pb = _fmt_dec(pb)
    s_nb = _fmt_dec(nb)
    s_am = _fmt_dec(am)
    s_ab = _fmt_dec(ab)
    kq_str = s_ab
    noidungcauhoi = ('Trên đoạn thẳng $%s%s$, gọi $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$. Biết $%s%s = %s\\text{ cm}$, độ dài đoạn thẳng $%s%s$ bằng bao nhiêu xăng-ti-mét?' % (pA, pB, pM, pA, pB, pN, pA, pM, pP, pN, pB, pP, pB, s_pb, pA, pB))
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nGọi độ dài $%s%s$ là $4$ phần bằng nhau thì $%s%s = %s%s = 2$ phần và $%s%s = %s%s = 1$ phần.\\\nDo $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = 1 + 2 = 3$ phần.\\\nSuy ra $1$ phần ứng với $\\dfrac{%s}{3} = %s\\text{ (cm)}$, tức là $%s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nVậy $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.' % (pP, pN, pB, pN, pB, pP, pB, s_pb, s_nb, pA, pB, pA, pM, pM, pB, pA, pN, pN, pM, pM, pN, pB, pN, pB, pN, pM, pM, pB, s_nb, _fmt_dec(2 * u), pA, pM, _fmt_dec(2 * u), s_am, pA, pB, pA, pM, s_am, s_ab))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
